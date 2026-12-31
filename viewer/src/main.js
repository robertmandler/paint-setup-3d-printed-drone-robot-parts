import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import PATH from '../shop.json';
import { STOPS, EXTRA } from './parts.js';

const $ = s => document.querySelector(s), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const box = $('#stage'), canvas = $('#view');
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' }); }
catch (e) { fail('This browser cannot show live 3D. The film below shows the same thing.'); throw e; }
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = .82;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.shadowMap.autoUpdate = false; // nothing in the shop moves, so shadows are drawn once
const scene = new THREE.Scene(); scene.background = new THREE.Color('#dcdad3');
const cam = new THREE.PerspectiveCamera(38, 1, .03, 260), ctl = new OrbitControls(cam, canvas);
ctl.enableDamping = true; ctl.dampingFactor = .09; ctl.minDistance = .35; ctl.maxDistance = 75; ctl.maxPolarAngle = Math.PI * .56; ctl.zoomToCursor = true;
const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .62;
scene.add(new THREE.HemisphereLight('#ffffff', '#8b8274', .45));
const sun = new THREE.DirectionalLight('#fff1dc', 2.5); sun.position.set(-16, 34, 30); sun.target.position.set(11, 2, 5); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03;
Object.assign(sun.shadow.camera, { left: -24, right: 24, top: 24, bottom: -24, near: 5, far: 90 }); scene.add(sun, sun.target);
const ground = new THREE.Mesh(new THREE.CircleGeometry(120, 48), new THREE.MeshStandardMaterial({ color: '#c9c5ba', roughness: 1 })); ground.rotation.x = -Math.PI / 2; ground.position.y = -.33; ground.receiveShadow = true; scene.add(ground);

function fail(m) { $('#wait').textContent = m; $('#wait').hidden = false; }
const part = {}, set = {}, pick = []; let now = STOPS[0], fly = null, flowOn = true, shopOn = false, ready = false;
const TEX = { lum: ['lum', 1.15], ply: ['ply_b', 1.05], foil: ['foil_b', 1], sid: ['siding', 1.05], conc: ['conc_b', .95] }, tl = new THREE.TextureLoader(), tx = {};
function texture(n) { if (!tx[n]) { const t = tl.load('tex/' + TEX[n][0] + '.jpg'); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = 8; tx[n] = t; } return tx[n]; }

const loader = new GLTFLoader(); loader.setMeshoptDecoder(MeshoptDecoder);
loader.load('viewer/shop.glb', g => {
  scene.add(g.scene); g.scene.updateMatrixWorld(true);
  g.scene.traverse(o => {
    if (!o.isMesh) return;
    let q = o; while (q && !q.name.includes('__')) q = q.parent; const [n, m] = q.name.split('__');
    const M = o.material = o.material.clone();
    if (TEX[m]) { M.map = texture(m); M.color.setScalar(TEX[m][1]); if (m === 'foil') { M.metalness = .3; M.roughness = .5; } }
    if (m === 'bead') M.color.setRGB(.05, .2, .75);
    if (M.transparent || M.opacity < 1) { M.transparent = true; M.depthWrite = false; } else { o.castShadow = n !== 's_roof'; o.receiveShadow = true; }
    if (n.startsWith('s_')) { (set[n] ||= []).push(o); M.side = THREE.DoubleSide; }
    else { (part[n] ||= { m: [], b: new THREE.Box3() }).m.push(o); part[n].b.expandByObject(o); pick.push(o); o.userData.p = n; }
  });
  part.overview = { m: [], b: new THREE.Box3(new THREE.Vector3(4, 1, -4), new THREE.Vector3(20, 8.6, 12)) };
  flow(); $('#wait').hidden = true; ready = true; shop(false);
  const h = STOPS.find(s => '#' + s.id === location.hash) || STOPS[0]; go(h, true); requestAnimationFrame(tick);
}, e => { if (e.total) $('#wait').textContent = 'Loading the shop… ' + Math.min(99, Math.round(e.loaded / e.total * 100)) + '%'; }, () => fail('The 3D shop did not load. Refresh the page, or watch the film below.'));

// ---- moving dots: the air. Colour says what state it is in.
let dots, dotS = [], curve, L;
function flow() {
  const v = a => a.map(p => new THREE.Vector3(...p)), half = PATH.tank[1].map((x, i) => (x + PATH.tank[2][i]) / 2), seg = [['a', PATH.tank.slice(0, 2)], ['b', [half, PATH.tank[2], ...PATH.hose.slice(2), ...PATH.line, ...PATH.block]], ['b', PATH.filters.slice(0, 8)], ['c', [...PATH.filters.slice(8), ...PATH.yellow.filter((p, i) => i % 3 === 0 || i > PATH.yellow.length - 3), ...PATH.reel, ...PATH.out]]];
  const pts = [], col = [], C = { a: new THREE.Color('#ff4a1c'), b: new THREE.Color('#1f7bff'), c: new THREE.Color('#12b76a') };
  for (const [k, P] of seg) for (const p of v(P)) { if (pts.length && pts[pts.length - 1].distanceTo(p) < .02) continue; pts.push(p); col.push(C[k]); }
  const cum = [0]; for (let i = 1; i < pts.length; i++) cum.push(cum[i - 1] + pts[i].distanceTo(pts[i - 1])); L = cum.at(-1); curve = { pts, cum, col };
  const n = Math.floor(L / .8) * 4, g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('lod', new THREE.BufferAttribute(new Float32Array(n).map((_, i) => i % 4 === 0 ? 1e9 : i % 2 === 0 ? 11 : 4.5), 1)); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
  const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'); x.beginPath(); x.arc(16, 16, 12, 0, 7); x.fillStyle = '#fff'; x.fill(); x.lineWidth = 3; x.strokeStyle = 'rgba(255,255,255,.95)'; x.stroke();
  dots = new THREE.Points(g, new THREE.PointsMaterial({ size: renderer.getPixelRatio() > 1.4 ? 3.7 * renderer.getPixelRatio() : 5.6, sizeAttenuation: false, vertexColors: true, map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false, toneMapped: false }));
  dots.material.onBeforeCompile = q => { q.vertexShader = 'attribute float lod;\n' + q.vertexShader.replace('gl_PointSize = size;', '').replace('#include <project_vertex>', '#include <project_vertex>\n vec3 e = mvPosition.xyz; float far_ = length(e); gl_PointSize = far_ > lod ? 0. : size * clamp(26. / far_, 1., 2.1); gl_Position = projectionMatrix * vec4(e * (1. - min(.32, far_ * .5) / far_), 1.);'); }; /* lift each dot to the skin of the pipe it is in */ dots.frustumCulled = false; dots.renderOrder = 9; scene.add(dots); move(0);
}
function move(t) {
  const { pts, cum, col } = curve, P = dots.geometry.attributes.position, K = dots.geometry.attributes.color, n = P.count, st = L / n; let j = 1, was = 0;
  const base = (t * 1.5) % L;
  for (let i = 0; i < n; i++) { const s = (base + i * st) % L; if (s < was) j = 1; was = s; while (j < cum.length - 1 && cum[j] < s) j++; const k = (s - cum[j - 1]) / Math.max(1e-6, cum[j] - cum[j - 1]), a = pts[j - 1], b = pts[j]; P.setXYZ(i, a.x + (b.x - a.x) * k, a.y + (b.y - a.y) * k, a.z + (b.z - a.z) * k); const c = col[j - 1]; K.setXYZ(i, c.r, c.g, c.b); }
  P.needsUpdate = K.needsUpdate = true;
}
// ---- camera
const eye = new THREE.PerspectiveCamera(), v3 = () => new THREE.Vector3();
function where(s) { // stand where the whole part fits in the picture, and centre it
  const b = part[s.id].b.clone(), c = b.getCenter(v3()), d = new THREE.Vector3(s.dir[0], s.dir[2], -s.dir[1]).normalize(), P = []; let f = .3;
  if (s.id === 'overview') { P.push(...curve.pts.filter(p => p.z > 0)); const t = part.compressor.b; P.push(t.min.clone(), t.max.clone()); }
  else { if (s.min) b.expandByVector(b.getSize(v3()).multiplyScalar(-.5).addScalar(s.min * .55).max(v3())); for (let i = 0; i < 8; i++) P.push(new THREE.Vector3(i & 1 ? b.max.x : b.min.x, i & 2 ? b.max.y : b.min.y, i & 4 ? b.max.z : b.min.z)); }
  eye.fov = cam.fov; eye.aspect = cam.aspect; eye.near = .01; eye.updateProjectionMatrix();
  for (let k = 0; k < 90; k++) {
    eye.position.copy(c).addScaledVector(d, f); eye.lookAt(c); eye.updateMatrixWorld(true); let a = [9, -9, 9, -9], behind = false;
    for (const p of P) { const q = p.clone().applyMatrix4(eye.matrixWorldInverse); if (q.z > -.05) { behind = true; break; } q.applyMatrix4(eye.projectionMatrix); a = [Math.min(a[0], q.x), Math.max(a[1], q.x), Math.min(a[2], q.y), Math.max(a[3], q.y)]; }
    if (!behind) { const h = Math.tan(THREE.MathUtils.degToRad(eye.fov / 2)) * f, e = eye.matrixWorld.elements; c.x += (e[0] * (a[0] + a[1]) * eye.aspect + e[4] * (a[2] + a[3])) * h * .4; c.y += (e[1] * (a[0] + a[1]) * eye.aspect + e[5] * (a[2] + a[3])) * h * .4; c.z += (e[2] * (a[0] + a[1]) * eye.aspect + e[6] * (a[2] + a[3])) * h * .4; if ((a[1] - a[0]) < 1.72 && (a[3] - a[2]) < 1.5) break; }
    f *= 1.07;
  }
  c.y += Math.tan(THREE.MathUtils.degToRad(eye.fov / 2)) * f * .07; return { c, p: c.clone().addScaledVector(d, f) };
}
function go(s, jump) {
  now = s; const w = where(s), i = STOPS.indexOf(s);
  $('#name').textContent = s.name; $('#what').textContent = s.what; $('#spec').textContent = s.spec; $('#note').textContent = s.note || ''; $('#note').hidden = !s.note;
  $('#count').textContent = i ? i + ' of ' + (STOPS.length - 1) : 'Start here'; $('#jump').value = s.id; $('#prev').disabled = !i; $('#next').textContent = i === STOPS.length - 1 ? 'Back to start' : i ? 'Next' : 'Follow the air';
  history.replaceState(null, '', i ? '#' + s.id : location.pathname + location.search);
  for (const n in part) for (const o of part[n].m) { o.material.emissive.set('#000'); }
  if (jump || still) { cam.position.copy(w.p); ctl.target.copy(w.c); fly = null; } else fly = { s: performance.now(), p0: cam.position.clone(), c0: ctl.target.clone(), ...w, d: Math.min(1.9, .8 + cam.position.distanceTo(w.p) * .03) };
  t0 = performance.now();
}
let t0 = 0, last = 0, seen = true; const sm = x => x * x * (3 - 2 * x);
function shop(on) { shopOn = on; for (const n of ['s_roof', 's_clutter', 's_carport']) for (const o of set[n] || []) o.visible = on; }
function walls() { // a wall you are behind gets out of the way
  const p = cam.position, H = { s_side: p.x < .2, s_far: p.x > 19.8, s_back: p.z > 29.8, s_gable: p.z < -.1 && now.id !== 'hosedoor' }; for (const n in H) for (const o of set[n] || []) o.visible = !H[n];
  if (shopOn) for (const o of set.s_roof) o.visible = p.y < 8.2;
  const k = [shopOn, shopOn && p.y < 8.2, ...Object.values(H)].join(); if (k !== shade) { shade = k; renderer.shadowMap.needsUpdate = true; }
}
let slow = 0, frames = 0, low = 0; // a slow machine gets a lighter picture
function pace(ms) { if (ms > 400) return; frames++; slow += ms; if (frames < 25) return; const a = slow / frames; frames = slow = 0; if (a > 34 && low < 2) { low++; renderer.setPixelRatio(low === 1 ? Math.min(1, devicePixelRatio) : .7); dots.material.size = low === 1 ? 5.6 : 4.2; size(true); } }
let shade = '';
function tick(t) {
  requestAnimationFrame(tick); if (!seen || document.hidden) { last = t; return; } pace(t - last); last = t;
  if (fly) { const u = Math.min(1, (performance.now() - fly.s) / 1000 / fly.d), k = sm(u); cam.position.lerpVectors(fly.p0, fly.p, k); ctl.target.lerpVectors(fly.c0, fly.c, k); if (u >= 1) fly = null; }
  ctl.update(); walls();
  if (now.id !== 'overview') { const q = (t - t0) / 1000, k = still ? .06 : .03 + .5 * Math.exp(-q / 1.1) * (.5 + .5 * Math.cos(q * 7)); for (const o of part[now.id].m) o.material.emissive.setRGB(1 * k, .62 * k, .04 * k); }
  dots.visible = flowOn; if (flowOn && !still) move(t / 1000);
  renderer.render(scene, cam);
}
function size(keep) { const r = box.getBoundingClientRect(); renderer.setSize(r.width, r.height, false); cam.aspect = r.width / r.height; cam.updateProjectionMatrix(); if (ready && !fly && !keep) { const w = where(now); cam.position.copy(w.p); ctl.target.copy(w.c); } }
let lw = 0; new ResizeObserver(() => { const w = box.clientWidth + box.clientHeight * 1e-4; if (Math.abs(w - lw) > .001) { lw = w; size(); } }).observe(box); size();
new IntersectionObserver(e => seen = e[0].isIntersecting).observe(box);
// ---- tap
const ray = new THREE.Raycaster(), m2 = new THREE.Vector2(); let dn = null;
canvas.addEventListener('pointerdown', e => { dn = [e.clientX, e.clientY, performance.now()]; fly = null; });
canvas.addEventListener('pointerup', e => {
  if (!dn || !ready || Math.hypot(e.clientX - dn[0], e.clientY - dn[1]) > 7 || performance.now() - dn[2] > 600) return;
  const r = canvas.getBoundingClientRect(); let best = null;
  const walls_ = Object.values(set).flat().filter(o => o.visible && !o.material.transparent);
  for (const [dx, dy] of [[0, 0], [7, 0], [-7, 0], [0, 7], [0, -7], [13, 13], [-13, 13], [13, -13], [-13, -13]]) { // a fingertip is wide
    m2.set((e.clientX + dx - r.left) / r.width * 2 - 1, -(e.clientY + dy - r.top) / r.height * 2 + 1); ray.setFromCamera(m2, cam); const h = ray.intersectObjects([...pick, ...walls_], false).find(h => !(h.object.material.transparent)); if (h?.object.userData.p) { best = h.object.userData.p; if (best !== 'compressor' && best !== 'booth') break; }
  }
  const s = best && STOPS.find(s => s.id === (EXTRA[best] || best)); if (s) go(s);
});
canvas.addEventListener('wheel', () => fly = null, { passive: true });
const step = d => { const i = STOPS.indexOf(now) + d; go(STOPS[i >= STOPS.length ? 0 : Math.max(0, i)]); };
$('#jump').append(...STOPS.map(s => new Option(s.name, s.id))); $('#jump').onchange = e => ready && go(STOPS.find(s => s.id === e.target.value));
$('#next').onclick = () => ready && step(1); $('#prev').onclick = () => ready && step(-1); $('#home').onclick = () => ready && go(STOPS[0]);
$('#flow').onclick = e => { flowOn = !flowOn; e.currentTarget.setAttribute('aria-pressed', flowOn); }; $('#roof').onclick = e => { shop(!shopOn); e.currentTarget.setAttribute('aria-pressed', shopOn); };
addEventListener('keydown', e => { if (!ready || /SELECT|INPUT|VIDEO|TEXTAREA/.test(e.target.tagName)) return; if (e.key === 'ArrowRight') step(1); if (e.key === 'ArrowLeft') step(-1); });
window.__shop = { get low() { return low; }, get flying() { return !!fly; }, get dots() { return dots; }, scene, cam, go: id => go(STOPS.find(s => s.id === id), true), STOPS, get ready() { return ready; }, part, renderer };
// ---- film chapters
const film = $('#film'); document.querySelectorAll('[data-t]').forEach(b => b.onclick = () => { const f = () => { film.currentTime = +b.dataset.t; film.play().catch(() => {}); }; film.readyState ? f() : (film.addEventListener('loadedmetadata', f, { once: true }), film.load()); film.scrollIntoView({ block: 'center', behavior: still ? 'auto' : 'smooth' }); });
