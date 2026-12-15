// Bundles three.js + the generated STL files into one self-contained HTML file.
// Usage: npm install && npm run build   ->  output/viewer.html
import { build } from 'esbuild';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, '..', 'output');
const stl = (name) => readFileSync(join(out, name)).toString('base64');

// Positions in mm, in the model's Z-up coordinates.
const parts = [
  {
    name: 'Body',
    color: '#3b82c4',
    stl: stl('test_box_body.stl'),
    apart: {},
    assembled: {},
  },
  {
    name: 'Lid',
    color: '#e0803a',
    stl: stl('test_box_lid.stl'),
    apart: { y: 50 },
    // Lid is modelled upside down (print orientation): flip it onto the 25 mm body.
    assembled: { rotX: Math.PI, z: 27 },
  },
];

const js = (
  await build({
    entryPoints: [join(here, 'main.js')],
    bundle: true,
    minify: true,
    format: 'iife',
    write: false,
  })
).outputFiles[0].text;

const html = readFileSync(join(here, 'template.html'), 'utf8')
  .replace('/*PARTS*/', () => `window.__PARTS__=${JSON.stringify(parts)};`)
  .replace('/*BUNDLE*/', () => js.replaceAll('</script', '<\\/script'));

writeFileSync(join(out, 'viewer.html'), html);
console.log(`Wrote output/viewer.html (${(html.length / 1024).toFixed(0)} KB)`);
