# Diagrams — EP04

Graphic animations HTML dùng làm video inserts.

## Files

- `scene-004-spark-vs-code.html` — So sánh Muse Spark vs Muse Code (animation ~8s)
- `record.mjs` — Script Puppeteer + FFmpeg record HTML → MP4

## Cách record

```bash
cd assets/diagrams
node record.mjs scene-004-spark-vs-code.html
```

Output: `scene-004-spark-vs-code.mp4` (1920×1080, 30fps, 12s).
