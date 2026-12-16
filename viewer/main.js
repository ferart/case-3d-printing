import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { STLLoader } from 'three/examples/jsm/loaders/STLLoader.js';

// Injected by build.mjs from output/<model>/viewer.json (STLs as base64).
const MODEL = window.__MODEL__;
const PARTS = MODEL.parts;

const dark = matchMedia('(prefers-color-scheme: dark)');
const canvas = document.getElementById('view');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(35, 1, 1, 5000);
const controls = new OrbitControls(camera, canvas);
controls.enableDamping = true;

scene.add(new THREE.HemisphereLight(0xffffff, 0x8a8f98, 1.6));
const key = new THREE.DirectionalLight(0xffffff, 1.8);
key.position.set(80, 160, 120);
scene.add(key);

// CAD models are Z-up; three.js is Y-up.
const world = new THREE.Group();
world.rotation.x = -Math.PI / 2;
scene.add(world);

const grid = new THREE.GridHelper(260, 26);
scene.add(grid);

const loader = new STLLoader();
const parts = PARTS.map((p) => {
  const bytes = Uint8Array.from(atob(p.stl), (c) => c.charCodeAt(0));
  const geo = loader.parse(bytes.buffer);
  const mesh = new THREE.Mesh(
    geo,
    new THREE.MeshStandardMaterial({ color: p.color, roughness: 0.65, metalness: 0 })
  );
  const edges = new THREE.LineSegments(
    new THREE.EdgesGeometry(geo, 25),
    new THREE.LineBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.35 })
  );
  const group = new THREE.Group();
  group.add(mesh, edges);
  world.add(group);
  return { ...p, group, mesh, edges };
});

function layout(mode) {
  for (const p of parts) {
    const a = mode === 'assembled' ? p.assembled : p.apart;
    p.group.rotation.set(a.rotX || 0, a.rotY || 0, 0);
    p.group.position.set(a.x || 0, a.y || 0, a.z || 0);
  }
  frame();
}

function frame() {
  const box = new THREE.Box3().setFromObject(world);
  const size = box.getSize(new THREE.Vector3());
  const center = box.getCenter(new THREE.Vector3());
  const r = size.length() / 2;
  const dist = (r / Math.sin((camera.fov * Math.PI) / 360)) * 1.1;
  controls.target.copy(center);
  camera.position.copy(center).add(new THREE.Vector3(0.8, 0.65, 1).normalize().multiplyScalar(dist));
  controls.update();
}

function theme() {
  const d = dark.matches;
  scene.background = new THREE.Color(d ? 0x16181c : 0xf3f4f6);
  grid.material.color.set(d ? 0x3a3f47 : 0xc9cdd4);
  for (const p of parts) p.edges.material.color.set(d ? 0xffffff : 0x000000);
}
dark.addEventListener('change', theme);

function resize() {
  const w = canvas.clientWidth, h = canvas.clientHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
new ResizeObserver(resize).observe(canvas);

const buttons = {
  apart: document.getElementById('apart'),
  assembled: document.getElementById('assembled'),
  xray: document.getElementById('xray'),
  edges: document.getElementById('edges'),
};
function setMode(mode) {
  buttons.apart.setAttribute('aria-pressed', mode === 'apart');
  buttons.assembled.setAttribute('aria-pressed', mode === 'assembled');
  layout(mode);
}
buttons.apart.onclick = () => setMode('apart');
buttons.assembled.onclick = () => setMode('assembled');
function toggle(btn, fn) {
  btn.onclick = () => {
    const on = btn.getAttribute('aria-pressed') !== 'true';
    btn.setAttribute('aria-pressed', on);
    fn(on);
  };
}
toggle(buttons.xray, (on) => {
  for (const p of parts) {
    p.mesh.material.transparent = on;
    p.mesh.material.opacity = on ? 0.35 : 1;
    p.mesh.material.depthWrite = !on;
    p.mesh.material.needsUpdate = true;
  }
});
toggle(buttons.edges, (on) => parts.forEach((p) => (p.edges.visible = on)));

// Legend: one button per part, which shows or hides it.
const legend = document.getElementById('legend');
parts.forEach((p) => {
  const item = document.createElement('button');
  item.className = 'part';
  item.setAttribute('aria-pressed', 'true');
  item.title = `Show or hide ${p.name}`;
  const key = document.createElement('span');
  key.className = 'key';
  key.style.background = p.color;
  item.append(key, `${p.name}${p.size ? ' ' + p.size : ''}`);
  item.onclick = () => {
    p.group.visible = !p.group.visible;
    item.setAttribute('aria-pressed', p.group.visible);
  };
  legend.append(item);
});
// Only offer "Assembled" when some part actually moves.
const moves = PARTS.some((p) => JSON.stringify(p.apart) !== JSON.stringify(p.assembled));
document.getElementById('modes').hidden = !moves;
if (MODEL.modes) {
  buttons.apart.textContent = MODEL.modes[0];
  buttons.assembled.textContent = MODEL.modes[1];
}

theme();
resize();
setMode('apart');
renderer.setAnimationLoop(() => {
  controls.update();
  renderer.render(scene, camera);
});
