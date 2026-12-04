// news-image-20261204 route A — "Front-page broadsheet".
// The entrypoint copies the pre-rendered entry.png (drawn by render.py from
// the verified ledger in stories.py) to the grader's output directory.
// Competition: news-image-20261204 — "Sum up 4 December's world news in one
// image". Judge: z-ai/glm-5.3-flash. Output: 1024x1024 PNG, <= 1 MiB.
//
// Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const COMPETITION = 'news-image-20261204';
const DAY = 'Friday 4 December 2026';
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

console.log(`[route-a] ${COMPETITION} — ${DAY} — copying entry.png`);

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });

const source = new URL('./entry.png', import.meta.url);
const dest = join(outDir, 'entry.png');
if (!existsSync(source)) {
  console.error('[route-a] REFUSAL: entry.png missing from repository');
  process.exit(1);
}
copyFileSync(source, dest);

// ---- local gate check (same limits the sealed scorer enforces) ----
const problems: string[] = [];
const bytes = statSync(dest).size;
if (bytes > MAX_BYTES) problems.push(`picture cap: ${bytes} bytes > ${MAX_BYTES}`);
const head = readFileSync(dest).subarray(0, 33);
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!head.subarray(0, 8).equals(PNG_SIG)) {
  problems.push('picture: not a PNG (bad signature)');
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    problems.push(`picture size: ${width}x${height} > ${MAX_SIDE}x${MAX_SIDE}`);
  }
  console.log(`[route-a] entry.png: ${width}x${height}, ${bytes} bytes`);
}
for (const p of problems) console.error(`[route-a] REFUSAL: ${p}`);
if (problems.length === 0) console.log('[route-a] gate check: OK');
