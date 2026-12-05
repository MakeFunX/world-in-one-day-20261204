// The World in One Day — Friday 4 December 2026.
// Entry program for make.fun's news-image-20261204 bounty (Node 22, standard library only).
// The image is entry.png beside this file (1024x1024, drawn by draw_rebuild.py from reported facts);
// this program copies it to /output/entry.png and verifies the copy byte-for-byte.
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const dest = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');

// The gate takes a whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels.
// Refuse to copy anything else, so a broken image fails loudly here, not silently there.
const bytes = readFileSync(source);
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = bytes.length >= 24 && PNG_SIGNATURE.every((v, i) => bytes[i] === v);
if (!isPng) throw new Error('entry.png is not a PNG');
// A whole PNG ends with the IEND chunk; a truncated file would be refused by the gate.
const IEND = [0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82];
const tail = bytes.subarray(bytes.length - IEND.length);
if (!IEND.every((v, i) => tail[i] === v)) throw new Error('entry.png is truncated: no IEND chunk');
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
if (bytes.length > 1048576) throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);

copyFileSync(source, dest);

// Both grader runs must write the same bytes: a plain copy of a fixed file does.
const copied = readFileSync(dest);
if (!copied.equals(bytes)) throw new Error('copy differs from entry.png');
console.log(`entry.png: ${width}x${height}, ${statSync(dest).size} bytes -> ${dest}`);
