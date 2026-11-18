#!/usr/bin/env node
/**
 * Record HTML diagram animations to MP4 videos using Puppeteer + FFmpeg.
 *
 * Usage:
 *   node record.mjs                     # Record all .html files in this directory
 *   node record.mjs scene-02-two-dashboards.html  # Record a specific file
 *
 * Requirements:
 *   - npx puppeteer (auto-installed)
 *   - ffmpeg in PATH
 *
 * Output:
 *   Creates .mp4 files next to the .html files.
 */

import { execSync } from 'child_process';
import { readdirSync, mkdirSync, rmSync, existsSync } from 'fs';
import { resolve, basename, dirname } from 'path';
import { fileURLToPath } from 'url';
import { setTimeout as sleep } from 'timers/promises';

const __dirname = dirname(fileURLToPath(import.meta.url));

// ── Config ──────────────────────────────────────────────────────────────
const WIDTH = 1920;
const HEIGHT = 1080;
const FPS = 30;
const DURATION_SECONDS = 12; // Total recording duration per diagram
const TOTAL_FRAMES = FPS * DURATION_SECONDS;

// ── Resolve files to record ─────────────────────────────────────────────
const targetFile = process.argv[2];
const htmlFiles = targetFile
  ? [resolve(__dirname, targetFile)]
  : readdirSync(__dirname)
      .filter(f => f.endsWith('.html'))
      .sort()
      .map(f => resolve(__dirname, f));

if (htmlFiles.length === 0) {
  console.error('No .html files found.');
  process.exit(1);
}

console.log(`\n🎬 Recording ${htmlFiles.length} diagram(s) at ${WIDTH}×${HEIGHT} @ ${FPS}fps, ${DURATION_SECONDS}s each\n`);

// ── Dynamic import puppeteer ────────────────────────────────────────────
let puppeteer;
try {
  puppeteer = await import('puppeteer');
} catch {
  console.log('📦 Installing puppeteer...');
  execSync('npm install --ignore-scripts puppeteer', { cwd: __dirname, stdio: 'inherit' });
  execSync('npx puppeteer browsers install chrome', { cwd: __dirname, stdio: 'inherit' });
  puppeteer = await import('puppeteer');
}

const browser = await puppeteer.default.launch({
  headless: 'new',
  args: [
    `--window-size=${WIDTH},${HEIGHT}`,
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--disable-gpu',
    '--force-device-scale-factor=1',
  ],
});

for (const htmlPath of htmlFiles) {
  const name = basename(htmlPath, '.html');
  const framesDir = resolve(__dirname, `.frames-${name}`);
  const outputMp4 = resolve(__dirname, `${name}.mp4`);

  console.log(`\n── ${name} ──`);

  // Clean up old frames
  if (existsSync(framesDir)) rmSync(framesDir, { recursive: true });
  mkdirSync(framesDir);

  // Open page
  const page = await browser.newPage();
  await page.setViewport({ width: WIDTH, height: HEIGHT, deviceScaleFactor: 1 });
  await page.goto(`file://${htmlPath}`, { waitUntil: 'domcontentloaded' });

  // Wait a moment for initial render
  await sleep(200);

  // Capture frames
  const frameInterval = 1000 / FPS;
  console.log(`  📸 Capturing ${TOTAL_FRAMES} frames...`);

  for (let i = 0; i < TOTAL_FRAMES; i++) {
    const frameNum = String(i).padStart(5, '0');
    await page.screenshot({
      path: resolve(framesDir, `frame_${frameNum}.png`),
      type: 'png',
    });

    // Wait for next frame
    if (i < TOTAL_FRAMES - 1) {
      await sleep(frameInterval);
    }

    // Progress
    if (i % (FPS * 2) === 0) {
      console.log(`  ⏳ ${Math.round((i / TOTAL_FRAMES) * 100)}%`);
    }
  }

  await page.close();
  console.log(`  ✅ ${TOTAL_FRAMES} frames captured`);

  // Encode to MP4 with FFmpeg
  console.log(`  🎞️  Encoding ${name}.mp4 ...`);
  const ffmpegCmd = [
    'ffmpeg -y',
    `-framerate ${FPS}`,
    `-i "${framesDir}/frame_%05d.png"`,
    '-c:v libx264',
    '-pix_fmt yuv420p',
    '-preset slow',
    '-crf 18',
    '-movflags +faststart',
    `"${outputMp4}"`,
  ].join(' ');

  try {
    execSync(ffmpegCmd, { stdio: 'pipe' });
    console.log(`  ✅ ${name}.mp4 created`);
  } catch (err) {
    console.error(`  ❌ FFmpeg error:`, err.stderr?.toString() || err.message);
  }

  // Clean up frames
  rmSync(framesDir, { recursive: true });
}

await browser.close();
console.log('\n🎉 All done!\n');
