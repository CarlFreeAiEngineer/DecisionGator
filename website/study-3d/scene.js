// The 3D drawing behind the page: a chip (the part) that drops into a board (your program)
// once the cable to someone else's server is gone. Decoration only: every word of the page
// is ordinary HTML, and the page reads the same if this file never loads.
import * as THREE from './three.module.min.js';

const canvas = document.getElementById('scene');
const calloutBox = document.getElementById('callouts');
const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = t => t * t * (3 - 2 * t);
const css = name => getComputedStyle(document.documentElement).getPropertyValue(name).trim();

// What each part of the page shows. The camera eases from one to the next as the visitor scrolls.
const SHOTS = {
  hero:   { pos: V(5.4, 17.2, 8.6), look: V(0, 12.7, 0),    lift: 1, gone: 1, pins: 0, pulse: 0, dim: 0,   rack: 0 },
  beg:    { pos: V(13, 8.5, 16),    look: V(-8, 1.5, -4.5), lift: 1, gone: 0, pins: 0, pulse: 0, dim: 0,   rack: 1 },
  now:    { pos: V(7.4, 5.6, 10),   look: V(0, 0.9, 0),     lift: 0, gone: 1, pins: 0, pulse: 0, dim: 0,   rack: 0 },
  pins:   { pos: V(0, 16.5, 3.4),   look: V(0, 0, 0),       lift: 0, gone: 1, pins: 1, pulse: 0, dim: 0,   rack: 0 },
  answer: { pos: V(9.6, 4.6, 8.2),  look: V(1.2, 0.6, 0),   lift: 0, gone: 1, pins: 0, pulse: 1, dim: 0,   rack: 0 },
  far:    { pos: V(12, 10, 15),     look: V(0, 0, 0),       lift: 0, gone: 1, pins: 0, pulse: 1, dim: .35, rack: 0 },
  far2:   { pos: V(-8, 11, 16),     look: V(0, 0, 0),       lift: 0, gone: 1, pins: 0, pulse: 1, dim: .35, rack: 0 },
  close:  { pos: V(7.4, 5.6, 10),   look: V(0, 1.0, 0),     lift: 0, gone: 1, pins: 0, pulse: 1, dim: .2,  rack: 0 },
};
const KEYS = ['lift', 'gone', 'pins', 'pulse', 'dim', 'rack'];

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
} catch (e) {
  canvas.remove();
}
if (renderer) start();

function start() {
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 200);
  const hemi = new THREE.HemisphereLight(0xffffff, 0x8a8576, 1.5);
  const sun = new THREE.DirectionalLight(0xffffff, 2.2);
  sun.position.set(5, 10, 6);
  scene.add(hemi, sun);

  const solids = [], edgeMats = [];
  const inkMat = new THREE.LineBasicMaterial({ color: 0x1c1b18 });
  const paperMat = new THREE.MeshBasicMaterial({ color: 0xfbfaf7 });
  edgeMats.push(inkMat);
  function solid(geo, mat, parent, x = 0, y = 0, z = 0) {
    const m = new THREE.Mesh(geo, mat);
    m.position.set(x, y, z);
    const e = new THREE.LineSegments(new THREE.EdgesGeometry(geo, 30), inkMat);
    m.add(e);
    m.userData = { mat, edges: e };
    parent.add(m);
    solids.push(m);
    return m;
  }

  // ---- the board: your program ----
  const board = new THREE.Group();
  scene.add(board);
  const boardTex = new THREE.CanvasTexture(drawBoard());
  boardTex.colorSpace = THREE.SRGBColorSpace;
  boardTex.anisotropy = 8;
  const green = new THREE.MeshStandardMaterial({ color: 0x1d5a38, roughness: .8 });
  const boardTop = new THREE.MeshStandardMaterial({ map: boardTex, roughness: .7 });
  solid(new THREE.BoxGeometry(12, .25, 8), [green, green, boardTop, green, green, green], board, 0, -.125, 0);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(22, 16),
    new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(drawShadow()), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = -.27;
  scene.add(shadow);

  const ledMat = new THREE.MeshStandardMaterial({ color: 0x35513e, emissive: 0x2fd465, emissiveIntensity: 0, roughness: .3 });
  const led = new THREE.Mesh(new THREE.SphereGeometry(.3, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), ledMat);
  led.position.set(4.4, 0, -1.5);
  board.add(led);
  const ledGlow = new THREE.PointLight(0x2fd465, 0, 6);
  ledGlow.position.set(4.4, .6, -1.5);
  board.add(ledGlow);

  // ---- the chip: the part ----
  const chip = new THREE.Group();
  scene.add(chip);
  const epoxy = new THREE.MeshStandardMaterial({ color: 0x24221f, roughness: .75 });
  const topTex = new THREE.CanvasTexture(drawChipTop());
  topTex.colorSpace = THREE.SRGBColorSpace; topTex.anisotropy = 8;
  const chipTop = new THREE.MeshStandardMaterial({ map: topTex, roughness: .7, emissive: 0x2fd465, emissiveIntensity: 0 });
  solid(new THREE.BoxGeometry(2.2, 1.1, 4), [epoxy, epoxy, chipTop, epoxy, epoxy, epoxy], chip, 0, .8, 0);
  const tin = new THREE.MeshStandardMaterial({ color: 0xc9c6bd, roughness: .35, metalness: .2 });
  const PIN_Z = [-1.5, -.5, .5, 1.5];
  const pinTips = [];
  for (const sx of [-1, 1]) for (const z of PIN_Z) {
    solid(new THREE.BoxGeometry(.5, .08, .42), tin, chip, sx * 1.3, .72, z);
    solid(new THREE.BoxGeometry(.08, .86, .3), tin, chip, sx * 1.52, .33, z);
    pinTips.push({ sx, p: V(sx * 1.6, .7, z) });
  }

  // ---- the partner: someone else's server, and the cable to it ----
  const away = new THREE.Group();
  scene.add(away);
  const grey = new THREE.MeshStandardMaterial({ color: 0x55524b, roughness: .8 });
  solid(new THREE.BoxGeometry(1.7, .5, 3.3), grey, away, 0, .25, 0);                       // the plug in your socket
  const rackTex = new THREE.CanvasTexture(drawRack());
  rackTex.colorSpace = THREE.SRGBColorSpace;
  const rackFace = new THREE.MeshStandardMaterial({ map: rackTex, roughness: .8 });
  const RACK = V(-22, 0, -12);
  solid(new THREE.BoxGeometry(5, 11, 4.5), [rackFace, grey, grey, grey, rackFace, grey], away, RACK.x, 5.5, RACK.z);
  const curve = new THREE.CatmullRomCurve3([V(0, .5, 0), V(-.6, 1.7, -.4), V(-3.2, 1.1, -1.8), V(-6.6, .12, -3.6),
    V(-12, .12, -6.4), V(-17, .12, -9.2), V(-19.6, .9, -10.6)]);
  const cable = new THREE.Mesh(new THREE.TubeGeometry(curve, 120, .16, 10), new THREE.MeshStandardMaterial({ color: 0x2b2925, roughness: .6 }));
  away.add(cable);
  const packets = [];
  const packetMat = new THREE.MeshBasicMaterial({ color: 0xb3361c });
  for (let i = 0; i < 7; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(.2, 12, 8), packetMat); away.add(s); packets.push(s); }

  // ---- signals on the board ----
  const sparkMat = new THREE.MeshBasicMaterial({ color: 0xffe9a8 });
  const sparks = PIN_Z.map(z => { const s = new THREE.Mesh(new THREE.SphereGeometry(.13, 10, 8), sparkMat); s.position.set(-6, .06, z); board.add(s); return s; });
  const outSpark = new THREE.Mesh(new THREE.SphereGeometry(.15, 10, 8), sparkMat);
  outSpark.position.set(1.6, .06, -1.5); board.add(outSpark);

  // ---- labels that follow points in the drawing ----
  const PIN_NAMES = [['text', 'in'], ['question', 'in'], ['criteria', 'in, optional'], ['threshold', 'in, optional'],
    ['bool', 'is_yes'], ['float', 'is_yes_p'], ['index', 'choose'], ['ranked list', 'choose_p']];
  const callouts = pinTips.map((t, i) => {
    const el = document.createElement('div');
    el.className = 'callout ' + (t.sx < 0 ? 'l' : 'r');
    el.innerHTML = t.sx < 0 ? `<i>${PIN_NAMES[i][1]}</i> <b>${PIN_NAMES[i][0]}</b>` : `<b>${PIN_NAMES[i][0]}</b> <i>${PIN_NAMES[i][1]}</i>`;
    calloutBox.appendChild(el);
    return { el, p: t.p, on: s => s.pins, side: t.sx, parent: chip };
  });
  const rackTag = document.createElement('div');
  rackTag.className = 'callout tag'; rackTag.textContent = "Someone else's server";
  calloutBox.appendChild(rackTag);
  callouts.push({ el: rackTag, p: V(RACK.x, 12.2, RACK.z), on: s => s.rack * (1 - s.gone), side: 0, parent: away });

  // ---- look: colours and drawing style, changed from the study panel ----
  let style = 'solid', spin = true, answerYes = true;
  function applyLook() {
    const ink = new THREE.Color(css('--ink')), bg = new THREE.Color(css('--bg'));
    const dark = bg.getHSL({}).l < .3;
    inkMat.color.copy(ink); paperMat.color.copy(bg);
    packetMat.color.set(css('--accent'));
    hemi.intensity = dark ? 1.0 : 1.5; sun.intensity = dark ? 1.6 : 2.2;
    for (const m of solids) {
      m.material = style === 'ink' ? paperMat : m.userData.mat;
      m.userData.edges.visible = style !== 'plain';
    }
    cable.material.color.set(style === 'ink' ? ink : 0x2b2925);
    shadow.visible = style !== 'ink';
    shadow.material.opacity = dark ? .5 : 1;
  }
  applyLook();
  addEventListener('dg-theme', applyLook);
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', applyLook);
  addEventListener('dg-answer', e => { answerYes = e.detail; });
  const pick = id => document.getElementById(id);
  if (pick('o-style')) pick('o-style').addEventListener('change', e => { style = e.target.value; applyLook(); });
  if (pick('o-spin')) pick('o-spin').addEventListener('change', e => { spin = e.target.value === '1'; });

  // ---- where the visitor is on the page ----
  const sections = [...document.querySelectorAll('section[data-shot]')];
  function pageState() {
    const mid = innerHeight / 2;
    const cs = sections.map(s => { const r = s.getBoundingClientRect(); return r.top + Math.min(r.height, innerHeight * 1.2) / 2; });
    let i = 0;
    while (i < cs.length - 2 && cs[i + 1] < mid) i++;
    const t = smooth(clamp(((mid - cs[i]) / Math.max(1, cs[i + 1] - cs[i]) - .2) / .6));
    const a = SHOTS[sections[i].dataset.shot], b = SHOTS[sections[i + 1].dataset.shot];
    const s = { pos: a.pos.clone().lerp(b.pos, t), look: a.look.clone().lerp(b.look, t) };
    for (const k of KEYS) s[k] = a[k] + (b[k] - a[k]) * t;
    return s;
  }

  let W = 0, H = 0, phone = false;
  function resize() {
    W = innerWidth; H = innerHeight; phone = W < 760;
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    renderer.setSize(W, H, false);
    camera.aspect = W / H;
    // Push the drawing to the right of the words on a wide screen, above them on a phone.
    if (phone) camera.setViewOffset(W, H, 0, H * .2, W, H); else camera.setViewOffset(W, H, -W * .23, 0, W, H);
    camera.updateProjectionMatrix();
  }
  addEventListener('resize', resize);
  resize();

  const cam = { pos: SHOTS.hero.pos.clone(), look: SHOTS.hero.look.clone() };
  const cur = Object.fromEntries(KEYS.map(k => [k, SHOTS.hero[k]]));
  const tmp = new THREE.Vector3();
  let last = performance.now(), first = true, shown = true;
  document.addEventListener('visibilitychange', () => { shown = !document.hidden; if (shown) { last = performance.now(); requestAnimationFrame(frame); } });

  function frame(now) {
    if (!shown) return;
    const dt = Math.min(.1, (now - last) / 1000); last = now;
    const time = REDUCE ? 0 : now / 1000;
    const want = pageState();
    const k = first || REDUCE ? 1 : 1 - Math.exp(-dt * 5); first = false;
    cam.pos.lerp(want.pos, k); cam.look.lerp(want.look, k);
    for (const key of KEYS) cur[key] += (want[key] - cur[key]) * k;

    const far = phone ? 1.9 : 1;
    camera.position.copy(cam.look).add(tmp.copy(cam.pos).sub(cam.look).multiplyScalar(far));
    camera.lookAt(cam.look);

    // The chip hovers, then drops into its socket. It falls faster at the end, like a thing with weight.
    const lift = cur.lift * cur.lift;
    chip.position.y = lift * 12 + (REDUCE ? 0 : Math.sin(time * 1.3) * .07 * cur.lift);
    chip.rotation.y = cur.lift * (-.95 + (spin && !REDUCE ? Math.sin(time * .45) * .22 : 0));
    chip.rotation.z = cur.lift * .3;
    chip.rotation.x = cur.lift * .62;

    // The plug, the cable and the far server slide away together.
    const g = smooth(clamp(cur.gone));
    away.position.set(-40 * g, 3 * g, -22 * g);
    away.visible = g < .98;
    packets.forEach((s, i) => {
      const u = (time * .16 + i / packets.length) % 1;
      curve.getPointAt(REDUCE ? (i + .5) / packets.length : u, s.position);
      s.position.y += .22;
    });

    // Text goes in on the left, the chip thinks, a boolean comes out on the right.
    const on = cur.pulse > .5 && cur.lift < .05;
    const c = REDUCE ? .95 : (time % 2.8) / 2.8;
    sparks.forEach((s, i) => {
      const u = clamp((c - i * .03) / .4);
      s.visible = on && u > 0 && u < 1;
      s.position.x = -6 + u * 4.4;
    });
    const think = on ? Math.max(0, 1 - Math.abs(c - .5) / .1) : 0;
    chipTop.emissiveIntensity = think * .35;
    const out = clamp((c - .58) / .22);
    outSpark.visible = on && answerYes && out > 0 && out < 1;
    outSpark.position.x = 1.6 + out * 2.6;
    const lit = on && answerYes && c > .8 ? 1 : 0;
    ledMat.emissiveIntensity += (lit * 2.4 - ledMat.emissiveIntensity) * (REDUCE ? 1 : .2);
    ledGlow.intensity = ledMat.emissiveIntensity * 6;

    canvas.style.opacity = (1 - cur.dim).toFixed(3);
    renderer.render(scene, camera);

    for (const co of callouts) {
      const a = clamp(co.on(cur) * 1.6 - .5);
      co.el.style.opacity = a.toFixed(2);
      if (a <= 0) continue;
      tmp.copy(co.p); co.parent.localToWorld(tmp); tmp.project(camera);
      const x = (tmp.x + 1) / 2 * W, y = (1 - tmp.y) / 2 * H;
      const shift = co.side < 0 ? 'translate(-100%,-50%)' : co.side > 0 ? 'translate(0,-50%)' : 'translate(-50%,-100%)';
      co.el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) ${shift}`;
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
}

// ---------- pictures drawn in code: they cost no download ----------
function drawBoard() {
  const S = 128, c = document.createElement('canvas'); c.width = 12 * S; c.height = 8 * S;
  const g = c.getContext('2d'), X = x => (x + 6) * S, Z = z => (z + 4) * S;
  g.fillStyle = '#1d5a38'; g.fillRect(0, 0, c.width, c.height);
  // a faint weave, so the board is not one flat colour
  g.globalAlpha = .06; g.strokeStyle = '#fff'; g.lineWidth = 1;
  for (let i = 0; i < c.width; i += 7) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, c.height); g.stroke(); }
  for (let i = 0; i < c.height; i += 7) { g.beginPath(); g.moveTo(0, i); g.lineTo(c.width, i); g.stroke(); }
  g.globalAlpha = 1;
  const copper = '#d9a441', line = (pts, w = 12) => { g.strokeStyle = copper; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round';
    g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(X(p[0]), Z(p[1])) : g.moveTo(X(p[0]), Z(p[1]))); g.stroke(); };
  const pad = (x, z, r = 20) => { g.fillStyle = copper; g.beginPath(); g.arc(X(x), Z(z), r, 0, 7); g.fill(); g.fillStyle = '#123a24'; g.beginPath(); g.arc(X(x), Z(z), r * .42, 0, 7); g.fill(); };
  for (const z of [-1.5, -.5, .5, 1.5]) { line([[-6, z], [-1.52, z]]); pad(-1.52, z); pad(1.52, z); }
  line([[1.52, -1.5], [4.4, -1.5]]); pad(4.4, -1.5, 46);
  line([[1.52, -.5], [3.2, -.5], [4.1, .4], [6, .4]]);
  line([[1.52, .5], [2.8, .5], [3.7, 1.4], [6, 1.4]]);
  line([[1.52, 1.5], [2.4, 1.5], [3.3, 2.4], [6, 2.4]]);
  // decoration: a few traces and parts that go nowhere important
  line([[-5, -3.2], [-2, -3.2], [-1.2, -2.6], [3, -2.6]], 7); line([[-5, 3.1], [1, 3.1], [1.8, 3.5], [5, 3.5]], 7);
  for (const [x, z] of [[-5, -3.2], [3, -2.6], [-5, 3.1], [5, 3.5]]) pad(x, z, 14);
  // the socket outline and the white printing
  g.strokeStyle = '#e9efe6'; g.lineWidth = 5; g.strokeRect(X(-1.25), Z(-2.15), 2.5 * S, 4.3 * S);
  g.fillStyle = '#e9efe6'; g.font = 'bold 54px ui-monospace, Menlo, monospace'; g.textBaseline = 'middle';
  g.fillText('YOUR PROGRAM', X(-5.6), Z(-3.72)); g.font = '34px ui-monospace, Menlo, monospace';
  g.fillText('U1', X(-1.25), Z(-2.4)); g.fillText('YES', X(4.0), Z(-2.2));
  ['text', 'question', 'criteria', 'threshold'].forEach((t, i) => g.fillText(t, X(-5.7), Z(-1.5 + i - .28)));
  return c;
}

function drawChipTop() {
  const c = document.createElement('canvas'); c.width = 550; c.height = 1000;
  const g = c.getContext('2d');
  g.fillStyle = '#24221f'; g.fillRect(0, 0, 550, 1000);
  for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(255,255,255,${Math.random() * .05})`; g.fillRect(Math.random() * 550, Math.random() * 1000, 2, 2); }
  g.fillStyle = '#15140f'; g.beginPath(); g.arc(275, 0, 62, 0, Math.PI); g.fill();      // the notch at the pin-1 end
  g.beginPath(); g.arc(78, 96, 26, 0, 7); g.fill();                                     // the pin-1 dot
  g.translate(275, 500); g.rotate(-Math.PI / 2);
  g.fillStyle = '#cfcbbf'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = 'bold 104px Georgia, serif'; g.fillText('DecisionGator', 0, -56);
  g.font = '46px ui-monospace, Menlo, monospace'; g.fillText('DG-0.4.1   YES/NO   OFFLINE', 0, 62);
  g.font = '34px ui-monospace, Menlo, monospace'; g.fillStyle = '#8f8b80'; g.fillText('APACHE-2.0   A PART, NOT A PARTNER', 0, 132);
  return c;
}

function drawRack() {
  const c = document.createElement('canvas'); c.width = 256; c.height = 512;
  const g = c.getContext('2d'); g.fillStyle = '#4b4842'; g.fillRect(0, 0, 256, 512);
  for (let r = 0; r < 14; r++) {
    g.fillStyle = '#35332e'; g.fillRect(18, 18 + r * 35, 220, 26);
    for (let i = 0; i < 9; i++) { g.fillStyle = Math.random() < .55 ? '#e0b24c' : '#5a574f'; g.fillRect(30 + i * 13, 27 + r * 35, 7, 7); }
  }
  return c;
}

function drawShadow() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d'), r = g.createRadialGradient(128, 128, 30, 128, 128, 128);
  r.addColorStop(0, 'rgba(0,0,0,.34)'); r.addColorStop(.55, 'rgba(0,0,0,.16)'); r.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = r; g.fillRect(0, 0, 256, 256);
  return c;
}
