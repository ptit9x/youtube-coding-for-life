---
name: auto-edit-screen-recording
description: "Auto rough-cut a self-recorded screen recording for the 'Lập trình là cuộc sống' channel: detect dead air with ffmpeg, speed up long process waits instead of cutting them, flag sensitive on-screen content (API keys, tokens, emails) for reviewed blurring, then assemble one finished file with loudness normalisation. Use when the user has a raw screen recording (.mov/.mp4) and asks to remove excess, cut silences/waits, blur sensitive parts, or produce the final assembled edit — 'cắt phần thừa', 'bỏ đoạn chờ', 'làm mờ key/token', 'ghép thành bản hoàn chỉnh', 'rough cut', 'auto edit video quay màn hình'."
tools: ["codex", "claude", "cursor", "gemini"]
---

# Auto-edit screen recording (ffmpeg, no Resolve dependency)

Turns an episode's raw screen recordings into ONE finished file. Runs anywhere ffmpeg +
python3 exist (the user's Mac included); it does **not** need DaVinci Resolve
Free or Studio. The companion script is `scripts/auto_edit.py` (stdlib only).

## The pipeline (follow in order, never skip the gates)

Work in a per-episode folder, e.g. `<episode>/auto-edit/`. Never modify the
source recording. Every step writes its artefact next to the others so the
user can audit exactly what will happen before anything is rendered.

### 0. Merge the episode's clips (when there is more than one)
Episodes are usually recorded as several clips (e.g. `..._facebook_1.mov`,
`..._facebook_2.mov`, `..._youtube_1.mov`). Merge them **in story order**
(script order, usually filename order) into one master first:
```
python3 scripts/auto_edit.py merge CLIP1.mov CLIP2.mov ... --out merged.mp4
```
Default is a lossless stream-copy concat; the command verifies the merged
duration against the sum of the clips. If it fails or drifts > 1.5s, rerun
with `--reencode`. All later steps run on `merged.mp4`.

### 1. Detect silences
```
python3 scripts/auto_edit.py silences RAW.mov --noise -30dB --min-silence 0.7
```
Produces `silences.json` from the audio waveform (not caption gaps, so music /
humming is not treated as silence).

### 2. Build the cut plan — and STOP for review
```
python3 scripts/auto_edit.py plan RAW.mov \
  --long-threshold 12 --long-mode speedup --speed-factor 8 --handle 0.25
```
Optionally pass `--transcript transcript.tsv` (start/end/text per line, e.g.
from a Whisper run) to get filler-only cues and likely retakes flagged.

Rules the plan encodes — do not change them silently:
- Silence 0.7s–12s = dead air → **cut**, keeping a 0.25s handle on each side so
  speech is never clipped.
- Silence ≥ 12s on a screencast is almost always a **process wait** (AI
  generating, build/install running) → **speed up ×8**, never cut by default:
  this channel's format narrates over the fast-forward. Use `--long-mode
  protect` only when the user says the wait must stay real-time.
- Transcript flags (fillers, retakes) are **review-only**. Phrase-level data
  cannot excise a mid-sentence "um"; never auto-cut from flags alone.

Present `report.md` to the user: durations before/after, the long-wait list,
the biggest cuts, the flags. **Wait for approval or vetoes.** To veto, edit
`plan.json` (change a segment's `action`, or delete a cut) — the build obeys
the plan file, not the report.

### 3. Scan for sensitive on-screen content — and STOP for review
```
python3 scripts/auto_edit.py scan-sensitive RAW.mov --interval 2
```
Extracts frames every 2s. With `tesseract` installed it OCR-scans for GitHub /
OpenAI / AWS / Google keys, JWTs, emails and `key/token/password =` labels and
writes candidate hits (masked previews + rough boxes) to
`sensitive.json`. Without tesseract it still builds contact sheets.

**Hard rules for this step:**
- Hits are *candidates*, and **no hit does not mean clean**. The reviewing
  agent must also visually inspect the contact sheets (`contact_*.jpg`) for
  things patterns miss: keys in images, names, chat notifications, browser
  tabs, `.env` files shown in the IDE.
- Produce `blur.json` — a list of `{start, end, x, y, w, h}` regions
  (coordinates relative 0–1, or `x_px/y_px/w_px/h_px`) — **only from reviewed
  frames**, and show the user the list with the matching frame timestamps
  before building. Blurring the wrong place is cosmetic; missing a real key
  is a credential leak. When in doubt, flag more, blur after approval.
- Prevention beats blurring: remind the user to record with dummy keys /
  `.env` off-screen whenever a hit cluster shows the same secret repeatedly.

### 4. Build the final file (only after both approvals)
```
python3 scripts/auto_edit.py build RAW.mov --plan plan.json \
  --blur blur.json --out final.mp4
```
Applies approved blur regions (boxblur, time-ranged), cuts dead air, speeds up
waits (video + audio in sync), concatenates everything in order, normalises
loudness (loudnorm −16 LUFS), and writes a faststart MP4. It prints the final
duration — compare it against the plan estimate and report any drift > 2s.

### 5. Verify before declaring done
- `ffprobe final.mp4`: duration ≈ plan estimate; video + audio streams exist.
- Re-run `scan-sensitive` on `final.mp4` and eyeball the contact sheet around
  every formerly flagged moment: the secret must be unreadable in the output.
  (The build applies blur to the *source* first, in source time, and only then
  cuts — so approved windows cannot drift; still verify, because a secret can
  also appear at moments the 2s sampling skipped. For high-risk recordings,
  re-scan the final file at `--interval 1`.)
- Spot-check 3 cut points by ear: no clipped sentence starts/ends.

## Parameters that matter
| Param | Default | Meaning |
|---|---|---|
| `--noise` | `-30dB` | Silence threshold; raise to `-35dB` for quiet mics |
| `--min-silence` | `0.7s` | Shorter pauses are natural rhythm — kept |
| `--handle` | `0.25s` | Breathing room kept at each cut edge |
| `--long-threshold` | `12s` | At/above this, a silence is treated as a process wait |
| `--long-mode` | `speedup` | `speedup` \| `cut` \| `protect` for process waits |
| `--speed-factor` | `8` | Fast-forward factor for waits (matches narrate-over-FF style) |
| `--interval` | `2s` | Frame sampling for the sensitive scan; use `1` for short clips |

## Limitations (state them, don't hide them)
- Retakes are only *flagged* (needs a transcript), never auto-removed in v1.
- OCR needs tesseract (`brew install tesseract`); without it the scan is
  contact-sheet review only.
- Blur windows are fixed rectangles in source time; a secret that scrolls
  across the screen needs one region per position, or a full-width band.
- This produces the finished file directly. If the user wants to keep editing
  in Resolve afterwards, deliver `final.mp4` as the pre-cut master and keep
  `plan.json` as the edit decision list.
