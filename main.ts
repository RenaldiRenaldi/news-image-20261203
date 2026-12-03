// Offline entry: preserve the authored image exactly in the output directory.
import { readFileSync, mkdirSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

const artwork = readFileSync(new URL('./entry.png', import.meta.url));
const pngMagic = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
const problems: string[] = [];
if (artwork.length > 1_048_576) problems.push('PNG exceeds the 1 MiB gate limit');
if (artwork.length < 33 || !artwork.subarray(0, 8).equals(pngMagic)) {
  problems.push('The entry must be a complete PNG');
} else {
  if (artwork.toString('ascii', 12, 16) !== 'IHDR') problems.push('Missing PNG dimensions header');
  if (artwork.subarray(-8, -4).toString('ascii') !== 'IEND') problems.push('Missing PNG end marker');
  const width = artwork.readUInt32BE(16);
  const height = artwork.readUInt32BE(20);
  if (width < 1 || height < 1 || width > 1024 || height > 1024) {
    problems.push(`Image dimensions ${width}x${height} exceed the gate`);
  }
}
if (problems.length) throw new Error(problems.join('; '));
const destination = resolve(process.env.MAKEFUN_OUTPUT_DIR || '/output');
mkdirSync(destination, { recursive: true });
writeFileSync(resolve(destination, 'entry.png'), artwork);
