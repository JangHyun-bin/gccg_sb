import sharp from 'sharp';
import { readFile, writeFile } from 'node:fs/promises';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const PUBLIC = join(__dirname, '..', 'public');
const svg = await readFile(join(PUBLIC, 'favicon.svg'));

for (const size of [192, 512]) {
  const out = await sharp(svg).resize(size, size).png().toBuffer();
  await writeFile(join(PUBLIC, `icon-${size}.png`), out);
  console.log(`icon-${size}.png generated`);
}

// Maskable: 여백 포함 + 어두운 배경
const maskableInner = await sharp(svg).resize(384, 384).png().toBuffer();
const maskable = await sharp({
  create: { width: 512, height: 512, channels: 4, background: '#1e293b' },
})
  .composite([{ input: maskableInner, gravity: 'center' }])
  .png()
  .toBuffer();
await writeFile(join(PUBLIC, 'maskable-512.png'), maskable);
console.log('maskable-512.png generated');
