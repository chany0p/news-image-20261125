// news-image-20261125 entry (Node 22, standard library only).
//
// The entry image lives in this repository as entry.png (a binary asset).
// It was composed by compose.py (PIL) from four AI-generated panel
// illustrations plus PIL-rendered captions — see compose.py for the build.
// At run time this program copies those exact bytes to /output/entry.png
// (or $MAKEFUN_OUTPUT_DIR when set, for local testing). No network, no
// randomness: every run writes byte-identical output.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const outPath = join(outDir, 'entry.png');

// The sha256 of the entry image as verified at build time. If the asset in
// the repository ever differs, fail loudly instead of submitting a wrong
// or corrupted image.
const EXPECTED_SHA256 = 'a4edaa5f11f6ce8462696966977dedeea69e3bb5af025dbd7479e023af8c26b1';

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, 'entry.png'), outPath);

// Verify what actually landed on disk: read it back and re-check the PNG
// magic, the IHDR dimensions (must be 1024x1024) and the byte count, so a
// truncated or corrupted write fails loudly instead of passing the gate.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const written = readFileSync(outPath);
if (!written.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error('written entry.png failed the PNG magic check on read-back');
}
if (written.length > 1048576) {
  throw new Error(`entry.png is ${written.length} bytes, over the 1 MiB gate`);
}
const width = written.readUInt32BE(16);
const height = written.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}
const sha256 = createHash('sha256').update(written).digest('hex');
if (sha256 !== EXPECTED_SHA256) {
  throw new Error(`entry.png sha256 ${sha256} != expected ${EXPECTED_SHA256}`);
}
console.log(`wrote ${outPath}: ${written.length} bytes, ${width}x${height}, sha256 ${sha256}`);
