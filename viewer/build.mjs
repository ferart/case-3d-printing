// Bundles three.js + a model's STL files into one self-contained HTML file.
// Usage: node build.mjs <phone>/<variant>   (normally run for you by build.py)
// Reads  output/<phone>/<variant>/viewer.json  (written by the model script)
// Writes output/<phone>/<variant>/viewer.html
//
// viewer.json:
// {
//   "title": "Phone case",
//   "modes": ["As printed", "Assembled"],  // optional labels for the two layouts
//   "parts": [
//     { "name": "Case", "color": "#3b82c4", "stl": "case.stl", "size": "160 × 78 × 12 mm",
//       "apart": {},                       // optional {x, y, z, rotX, rotY} in mm / radians, Z-up
//       "assembled": {} }
//   ]
// }
import { build } from 'esbuild';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const name = process.argv[2];
if (!name) {
  console.error('Usage: node build.mjs <phone>/<variant>   (normally run for you by build.py)');
  process.exit(1);
}
const here = dirname(fileURLToPath(import.meta.url));
const dir = join(here, '..', 'output', name);
const manifest = JSON.parse(readFileSync(join(dir, 'viewer.json'), 'utf8'));
manifest.parts = manifest.parts.map((p) => ({
  apart: {},
  assembled: {},
  ...p,
  stl: readFileSync(join(dir, p.stl)).toString('base64'),
}));

const js = (
  await build({
    entryPoints: [join(here, 'main.js')],
    bundle: true,
    minify: true,
    format: 'iife',
    write: false,
  })
).outputFiles[0].text;

const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const html = readFileSync(join(here, 'template.html'), 'utf8')
  .replaceAll('__TITLE__', () => esc(manifest.title))
  .replace('/*MODEL*/', () => `window.__MODEL__=${JSON.stringify(manifest).replaceAll('<', '\\u003c')};`)
  .replace('/*BUNDLE*/', () => js.replaceAll('</script', '<\\/script'));

writeFileSync(join(dir, 'viewer.html'), html);
console.log(`Wrote output/${name}/viewer.html (${(html.length / 1024).toFixed(0)} KB)`);
