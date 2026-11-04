#!/usr/bin/env python3
"""auto_edit.py — rough-cut pipeline for self-recorded screen recordings.

Stdlib only. Requires ffmpeg + ffprobe on PATH. Optional: tesseract for OCR
(secret scanning); without it, scan-sensitive falls back to contact sheets
for human / agent visual review.

Subcommands:
  merge           Concatenate several clips of one episode -> one master file
  silences        Detect silences (ffmpeg silencedetect) -> silences.json
  plan            Build a veto-able cut plan (plan.json + report.md)
  scan-sensitive  Extract frames, OCR-scan for secrets -> sensitive.json
  build           Render the final edit from an approved plan (+ blur.json)

Design rules (see SKILL.md):
  - NOTHING is rendered before the human approves plan.json / blur.json.
  - The source file is never modified.
  - Long silences are process waits by default: speed them up, don't cut.
"""
from __future__ import annotations

import argparse
import difflib
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

# ---------------------------------------------------------------- utilities

def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)

def probe(path):
    p = run(["ffprobe", "-v", "quiet", "-print_format", "json",
             "-show_format", "-show_streams", str(path)])
    if p.returncode != 0:
        sys.exit(f"ffprobe failed for {path}:\n{p.stderr}")
    info = json.loads(p.stdout)
    dur = float(info["format"]["duration"])
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    return {
        "duration": dur,
        "width": int(v["width"]) if v else 0,
        "height": int(v["height"]) if v else 0,
        "has_audio": a is not None,
        "fps": (eval(v["r_frame_rate"]) if v and "/" in str(v.get("r_frame_rate", "0/1")) else 30),
    }

def fmt_ts(sec):
    sec = max(0.0, float(sec))
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:05.2f}"

# ---------------------------------------------------------------- merge

def cmd_merge(args):
    inputs = [Path(p) for p in args.inputs]
    for p in inputs:
        if not p.exists():
            sys.exit(f"input not found: {p}")
    metas = [probe(p) for p in inputs]
    total = sum(m["duration"] for m in metas)
    out = Path(args.out)
    lst = out.with_suffix(".concat.txt")
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in inputs), encoding="utf-8")
    if args.reencode:
        W = max(m["width"] for m in metas); H = max(m["height"] for m in metas)
        if any(not m["has_audio"] for m in metas):
            sys.exit("merge --reencode needs an audio stream in every clip; "
                     "at least one clip has none. Re-record or add a silent track first.")
        fc = []
        for i, m in enumerate(metas):
            fc.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=decrease,"
                      f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1,format=yuv420p[v{i}]")
            fc.append(f"[{i}:a]aresample=48000,asetpts=PTS-STARTPTS[a{i}]")
        inter = "".join(f"[v{i}][a{i}]" for i in range(len(inputs)))
        fc.append(f"{inter}concat=n={len(inputs)}:v=1:a=1[vout][aout]")
        cmd = ["ffmpeg", "-hide_banner", "-y"]
        for p in inputs:
            cmd += ["-i", str(p)]
        cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
                "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(out)]
    else:
        cmd = ["ffmpeg", "-hide_banner", "-y", "-f", "concat", "-safe", "0",
               "-i", str(lst), "-c", "copy", str(out)]
    p = run(cmd)
    if p.returncode != 0:
        sys.exit(f"merge failed:\n{p.stderr[-2000:]}\n"
                 + ("" if args.reencode else "Tip: clips may differ in codec/settings — retry with --reencode."))
    got = probe(out)["duration"]
    drift = abs(got - total)
    print(f"merged {len(inputs)} clips -> {out}  duration {got:.1f}s "
          f"(sum of inputs {total:.1f}s, drift {drift:.2f}s)")
    if drift > 1.5:
        print("WARNING: duration drift > 1.5s — stream-copy merge may have dropped "
              "something; verify, or retry with --reencode.")

# ---------------------------------------------------------------- silences

def cmd_silences(args):
    cmd = ["ffmpeg", "-hide_banner", "-i", str(args.input),
           "-af", f"silencedetect=noise={args.noise}:d={args.min_silence}",
           "-f", "null", "-"]
    p = run(cmd)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", p.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", p.stderr)]
    meta = probe(args.input)
    sil = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else meta["duration"]
        sil.append({"start": round(s, 3), "end": round(e, 3),
                    "duration": round(e - s, 3)})
    out = {"input": str(args.input), "noise": args.noise,
           "min_silence": args.min_silence, "duration": meta["duration"],
           "silences": sil}
    Path(args.out).write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"{len(sil)} silences >= {args.min_silence}s -> {args.out}")

# ---------------------------------------------------------------- plan

FILLER_RE = re.compile(r"^[\s\.\,\!\?]*(um+|uh+|erm+|ừ+|ờ+|à+|ừm+|okay|ok|so|rồi|thì)[\s\.\,\!\?]*$", re.I)

def load_transcript(path):
    cues = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        parts = line.rstrip("\n").split("\t")
        if len(parts) >= 3:
            try:
                cues.append({"start": float(parts[0]), "end": float(parts[1]),
                             "text": parts[2].strip()})
            except ValueError:
                continue
    return cues

def transcript_flags(cues):
    flags = []
    for c in cues:
        if FILLER_RE.match(c["text"] or ""):
            flags.append({**c, "kind": "filler-only"})
    norm = lambda t: re.sub(r"[^a-z0-9à-ỹ ]", "", (t or "").lower()).strip()
    for prev, cur in zip(cues, cues[1:]):
        a, b = norm(prev["text"]), norm(cur["text"])
        if a and b and difflib.SequenceMatcher(None, a, b).ratio() > 0.8:
            flags.append({**prev, "kind": "possible-retake (repeated right after)"})
    return flags

def cmd_plan(args):
    data = json.loads(Path(args.silences).read_text(encoding="utf-8"))
    meta = probe(args.input)
    dur = meta["duration"]
    handle = args.handle
    cuts, speedups, protected = [], [], []
    for s in data["silences"]:
        d = s["duration"]
        if d >= args.long_threshold:
            if args.long_mode == "speedup":
                speedups.append({"start": s["start"], "end": s["end"],
                                 "factor": args.speed_factor, "silence": d})
            elif args.long_mode == "protect":
                protected.append(s)
            else:
                cuts.append({"start": s["start"] + handle, "end": s["end"] - handle,
                             "silence": d})
        elif d >= args.min_silence:
            c = {"start": s["start"] + handle, "end": s["end"] - handle, "silence": d}
            if c["end"] > c["start"]:
                cuts.append(c)
    cuts.sort(key=lambda x: x["start"]); speedups.sort(key=lambda x: x["start"])

    # Build contiguous keep/speedup segments over [0, dur]
    events = [(c["start"], c["end"], "cut", 1) for c in cuts] + \
             [(s["start"], s["end"], "speedup", s["factor"]) for s in speedups]
    events.sort()
    segments, cur = [], 0.0
    for st, en, kind, f in events:
        st, en = max(st, cur), min(en, dur)
        if en <= st:
            continue
        if st > cur:
            segments.append({"start": round(cur, 3), "end": round(st, 3), "action": "keep"})
        if kind == "speedup":
            segments.append({"start": round(st, 3), "end": round(en, 3),
                             "action": "speedup", "factor": f})
        cur = en
    if cur < dur:
        segments.append({"start": round(cur, 3), "end": round(dur, 3), "action": "keep"})

    removed = sum(c["end"] - c["start"] for c in cuts)
    saved_speed = sum((s["end"] - s["start"]) * (1 - 1 / s["factor"]) for s in speedups)
    est_final = dur - removed - saved_speed

    flags = []
    if args.transcript:
        flags = transcript_flags(load_transcript(args.transcript))

    plan = {"input": str(args.input), "duration": dur,
            "params": {"min_silence": args.min_silence, "noise": data.get("noise"),
                       "handle": handle, "long_threshold": args.long_threshold,
                       "long_mode": args.long_mode, "speed_factor": args.speed_factor},
            "cuts": cuts, "speedups": speedups, "protected_long_silences": protected,
            "transcript_flags": flags, "segments": segments,
            "estimated_final_duration": round(est_final, 2)}
    Path(args.out).write_text(json.dumps(plan, indent=2), encoding="utf-8")

    L = [f"# Cut plan for {Path(args.input).name}", "",
         f"- Source duration: **{fmt_ts(dur)}** ({dur:.1f}s)",
         f"- Estimated final: **{fmt_ts(est_final)}** ({est_final:.1f}s)",
         f"- Cut (dead air): {len(cuts)} ranges, -{removed:.1f}s",
         f"- Sped up (process waits x{args.speed_factor}): {len(speedups)} ranges, -{saved_speed:.1f}s",
         f"- Protected long silences (kept as-is): {len(protected)}", "",
         "## Long silences / process waits", ""]
    for s in speedups:
        L.append(f"- SPEEDUP {fmt_ts(s['start'])} -> {fmt_ts(s['end'])} ({s['silence']:.1f}s)")
    for s in protected:
        L.append(f"- PROTECTED {fmt_ts(s['start'])} -> {fmt_ts(s['end'])} ({s['duration']:.1f}s)")
    L += ["", "## Cuts (silence, longest first)", ""]
    for c in sorted(cuts, key=lambda x: -(x["end"] - x["start"]))[:50]:
        L.append(f"- CUT {fmt_ts(c['start'])} -> {fmt_ts(c['end'])} ({c['end']-c['start']:.1f}s)")
    if flags:
        L += ["", "## Transcript flags — REVIEW ONLY, not auto-cut", ""]
        for f in flags:
            L.append(f"- [{f['kind']}] {fmt_ts(f['start'])} \"{f['text']}\"")
    L += ["", "Veto: edit plan.json (change a segment's action, delete a cut) before build."]
    Path(args.report).write_text("\n".join(L), encoding="utf-8")
    print(f"plan -> {args.out}\nreport -> {args.report}\n"
          f"est final {est_final:.1f}s (was {dur:.1f}s)")

# ---------------------------------------------------------------- sensitive scan

SECRET_PATTERNS = [
    ("github-token", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}")),
    ("github-pat", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("openai-key", re.compile(r"sk-[A-Za-z0-9_\-]{16,}")),
    ("aws-key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("google-api-key", re.compile(r"AIza[0-9A-Za-z_\-]{20,}")),
    ("slack-token", re.compile(r"xox[baprs]-[A-Za-z0-9\-]{10,}")),
    ("jwt", re.compile(r"eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.")),
    ("email", re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")),
    ("secret-label", re.compile(r"(?i)(api[_ ]?key|secret|password|passwd|token)\s*[:=]\s*\S{6,}")),
]

def mask(txt):
    return (txt[:4] + "***") if len(txt) > 4 else "***"

def cmd_scan(args):
    out_dir = Path(args.out_dir); frames_dir = out_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    meta = probe(args.input)
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(args.input),
         "-vf", f"fps=1/{args.interval}", "-q:v", "3",
         str(frames_dir / "frame_%05d.jpg")])
    frames = sorted(frames_dir.glob("frame_*.jpg"))
    hits, ocr_available = [], shutil.which("tesseract") is not None
    if ocr_available:
        for i, fr in enumerate(frames):
            t = run(["tesseract", str(fr), "stdout", "tsv"])
            if t.returncode != 0:
                continue
            rows = t.stdout.splitlines()
            if not rows:
                continue
            header = rows[0].split("\t")
            try:
                ix = {name: header.index(name) for name in
                      ("text", "left", "top", "width", "height", "conf")}
            except ValueError:
                continue
            words = []
            for row in rows[1:]:
                c = row.split("\t")
                if len(c) == len(header) and c[ix["text"]].strip():
                    words.append(c)
            joined = " ".join(c[ix["text"]] for c in words)
            for kind, pat in SECRET_PATTERNS:
                for m in pat.finditer(joined):
                    # locate first word of the match for a rough box
                    box = None
                    first = m.group(0).split()[0][:12]
                    for c in words:
                        if first and first in c[ix["text"]]:
                            box = {"x": int(c[ix["left"]]), "y": int(c[ix["top"]]),
                                   "w": max(60, int(c[ix["width"]]) * 4),
                                   "h": max(24, int(c[ix["height"]]) + 8)}
                            break
                    hits.append({"time": round(i * args.interval, 2), "kind": kind,
                                 "preview": mask(m.group(0)), "frame": fr.name, "box": box})
    # contact sheets for review (flagged neighbourhood + every 10th frame)
    sheets = []
    sample = frames[::10] or frames
    for chunk_i in range(math.ceil(len(sample) / 25)):
        chunk = sample[chunk_i * 25:(chunk_i + 1) * 25]
        sheet = out_dir / f"contact_{chunk_i+1:02d}.jpg"
        lst = out_dir / "sheet_list.txt"
        lst.write_text("".join(f"file '{f.resolve()}'\n" for f in chunk), encoding="utf-8")
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0",
             "-i", str(lst), "-vf", "tile=5x5:padding=4:margin=4,scale=1600:-1",
             "-frames:v", "1", str(sheet)])
        if sheet.exists():
            sheets.append(sheet.name)
    result = {"input": str(args.input), "interval": args.interval,
              "ocr_available": ocr_available, "hits": hits,
              "contact_sheets": sheets,
              "note": ("OCR hits are CANDIDATES. A human/agent must review the frames "
                       "and approve blur.json before build. No hit != guaranteed clean."
                       if ocr_available else
                       "tesseract NOT found: no OCR performed. Review contact sheets "
                       "visually, then hand-write blur.json for build.")}
    (out_dir / "sensitive.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"frames: {len(frames)}  ocr: {ocr_available}  hits: {len(hits)}  sheets: {sheets}")
    print(f"-> {out_dir / 'sensitive.json'}")

# ---------------------------------------------------------------- build

def atempo_chain(factor):
    # atempo accepts 0.5..100 per instance in modern ffmpeg; chain anyway for safety
    parts, f = [], float(factor)
    while f > 100:
        parts.append(100.0); f /= 100.0
    while f < 0.5:
        parts.append(0.5); f /= 0.5
    parts.append(round(f, 4))
    return ",".join(f"atempo={p}" for p in parts)

def cmd_build(args):
    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
    meta = probe(args.input)
    W, H = meta["width"], meta["height"]
    blurs = []
    if args.blur:
        blurs = json.loads(Path(args.blur).read_text(encoding="utf-8"))
        if isinstance(blurs, dict):
            blurs = blurs.get("regions", [])
    fc, labels = [], []
    # --- blur stage on the full input video
    cur = "[0:v]"
    for i, b in enumerate(blurs):
        x = int(b.get("x_px", b.get("x", 0) * W if b.get("x", 0) <= 1 else b.get("x", 0)))
        y = int(b.get("y_px", b.get("y", 0) * H if b.get("y", 0) <= 1 else b.get("y", 0)))
        w = int(b.get("w_px", b.get("w", 0) * W if b.get("w", 0) <= 1 else b.get("w", 0)))
        h = int(b.get("h_px", b.get("h", 0) * H if b.get("h", 0) <= 1 else b.get("h", 0)))
        w, h = max(8, min(w, W - x)), max(8, min(h, H - y))
        en = f":enable='between(t,{b['start']},{b['end']})'" if "start" in b and "end" in b else ""
        fc.append(f"{cur}split=2[bm{i}][bb{i}]")
        fc.append(f"[bb{i}]crop={w}:{h}:{x}:{y},boxblur=10:2[blur{i}]")
        fc.append(f"[bm{i}][blur{i}]overlay={x}:{y}{en}[bv{i}]")
        cur = f"[bv{i}]"
    fc.append(f"{cur}null[vbase]")
    # --- segment trims
    segs = plan["segments"]
    concat_in = []
    for i, s in enumerate(segs):
        fc.append(f"[vbase]trim=start={s['start']}:end={s['end']},setpts=PTS-STARTPTS[v{i}]")
        if meta["has_audio"]:
            fc.append(f"[0:a]atrim=start={s['start']}:end={s['end']},asetpts=PTS-STARTPTS[a{i}]")
        if s.get("action") == "speedup":
            f = float(s.get("factor", 8))
            fc.append(f"[v{i}]setpts=PTS/{f}[vs{i}]")
            if meta["has_audio"]:
                fc.append(f"[a{i}]{atempo_chain(f)}[as{i}]")
            else:
                fc[-1] = fc[-1]
            concat_in.append((f"[vs{i}]", f"[as{i}]" if meta["has_audio"] else None))
        else:
            concat_in.append((f"[v{i}]", f"[a{i}]" if meta["has_audio"] else None))
    inter = "".join(v + (a or "") for v, a in concat_in)
    if meta["has_audio"]:
        fc.append(f"{inter}concat=n={len(segs)}:v=1:a=1[vout][araw]")
        fc.append("[araw]loudnorm=I=-16:TP=-1.5:LRA=11[aout]" if args.loudnorm else "[araw]anull[aout]")
        maps = ["-map", "[vout]", "-map", "[aout]"]
    else:
        fc.append(f"{inter}concat=n={len(segs)}:v=1:a=0[vout]")
        maps = ["-map", "[vout]"]
    cmd = ["ffmpeg", "-hide_banner", "-y", "-i", str(args.input),
           "-filter_complex", ";".join(fc), *maps,
           "-c:v", "libx264", "-crf", str(args.crf), "-preset", args.preset,
           "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    if meta["has_audio"]:
        cmd += ["-c:a", "aac", "-b:a", "192k"]
    cmd.append(str(args.out))
    print(" ".join(cmd[:6]), "...")
    p = run(cmd)
    if p.returncode != 0:
        sys.exit(f"ffmpeg build failed:\n{p.stderr[-3000:]}")
    out_meta = probe(args.out)
    print(f"built {args.out}  duration {out_meta['duration']:.1f}s "
          f"(source {meta['duration']:.1f}s, plan est {plan.get('estimated_final_duration')}s)")

# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("merge"); p.add_argument("inputs", nargs="+")
    p.add_argument("--out", default="merged.mp4")
    p.add_argument("--reencode", action="store_true",
                   help="normalise + re-encode (use when stream-copy merge fails)")
    p.set_defaults(fn=cmd_merge)

    p = sub.add_parser("silences"); p.add_argument("input")
    p.add_argument("--out", default="silences.json")
    p.add_argument("--noise", default="-30dB")
    p.add_argument("--min-silence", type=float, default=0.7)
    p.set_defaults(fn=cmd_silences)

    p = sub.add_parser("plan"); p.add_argument("input")
    p.add_argument("--silences", default="silences.json")
    p.add_argument("--out", default="plan.json"); p.add_argument("--report", default="report.md")
    p.add_argument("--transcript", help="optional TSV: start<TAB>end<TAB>text")
    p.add_argument("--min-silence", type=float, default=0.7)
    p.add_argument("--handle", type=float, default=0.25)
    p.add_argument("--long-threshold", type=float, default=12.0)
    p.add_argument("--long-mode", choices=["speedup", "cut", "protect"], default="speedup")
    p.add_argument("--speed-factor", type=float, default=8.0)
    p.set_defaults(fn=cmd_plan)

    p = sub.add_parser("scan-sensitive"); p.add_argument("input")
    p.add_argument("--out-dir", default="sensitive-scan")
    p.add_argument("--interval", type=float, default=2.0)
    p.set_defaults(fn=cmd_scan)

    p = sub.add_parser("build"); p.add_argument("input")
    p.add_argument("--plan", default="plan.json"); p.add_argument("--out", default="final.mp4")
    p.add_argument("--blur", help="blur.json: list of {start,end,x,y,w,h} (0-1 relative or *_px)")
    p.add_argument("--crf", type=int, default=18); p.add_argument("--preset", default="medium")
    p.add_argument("--no-loudnorm", dest="loudnorm", action="store_false")
    p.set_defaults(fn=cmd_build)

    args = ap.parse_args()
    args.fn(args)

if __name__ == "__main__":
    main()
