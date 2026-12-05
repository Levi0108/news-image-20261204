// World news image for Friday 4 December 2026.
//
// The entry image is the front page in entry.png, drawn by draw.py in
// this repository. This program only moves those exact bytes to the
// output path, so both grader runs produce identical output.
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outPath = join(outDir, "entry.png");

const bytes = readFileSync(sourcePath);
checkPng(bytes);
mkdirSync(outDir, { recursive: true });
writeFileSync(outPath, bytes);

// Validate the picture the gate will see: a real PNG, within the
// byte and pixel caps. Anything wrong is reported on stderr and
// stops the run instead of submitting a bad file silently.
function checkPng(data: Buffer): void {
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (data.length < 33 || !pngMagic.every((b, i) => data[i] === b)) {
    throw new Error("entry.png is not a PNG file");
  }
  if (data.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk");
  }
  const width = data.readUInt32BE(16);
  const height = data.readUInt32BE(20);
  // A whole PNG ends with its IEND chunk; a truncated file is refused.
  if (data.toString("ascii", data.length - 8, data.length - 4) !== "IEND") {
    throw new Error("entry.png is truncated: no IEND chunk at the end");
  }
  const problems: string[] = [];
  if (data.length > MAX_BYTES) problems.push(`size ${data.length} bytes exceeds ${MAX_BYTES}`);
  if (width > MAX_SIDE || height > MAX_SIDE) problems.push(`dimensions ${width}x${height} exceed ${MAX_SIDE}x${MAX_SIDE}`);
  if (width < 1 || height < 1) problems.push(`dimensions ${width}x${height} are invalid`);
  if (problems.length > 0) {
    throw new Error(`entry.png fails the gate: ${problems.join("; ")}`);
  }
  console.error(`entry.png OK: ${width}x${height}, ${data.length} bytes`);
}
