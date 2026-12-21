## RECIPES — interaction

Start from a still that already reads correctly, then add one interaction at a time. Keep one state object, one `render()` function, and one place where the state changes.

### 1. Direct manipulation (drag to rotate or move)

Use pointer events, not mouse-only handlers: they cover mouse, touch and pen.

```html
<svg id="scene" viewBox="0 0 720 520" style="touch-action:none;cursor:grab">
  <g id="rotor">…</g>
</svg>
<script>
const svg = document.getElementById('scene');
const rotor = document.getElementById('rotor');
const cx = 360, cy = 260;
const state = { angle: -60 };
let drag = null;

function toSvg(e) {
  const p = svg.createSVGPoint();
  p.x = e.clientX; p.y = e.clientY;
  return p.matrixTransform(svg.getScreenCTM().inverse());
}
function render() {
  rotor.setAttribute('transform', `rotate(${state.angle} ${cx} ${cy})`);
}

svg.addEventListener('pointerdown', (e) => {
  const p = toSvg(e);
  drag = { start: Math.atan2(p.y - cy, p.x - cx), base: state.angle };
  svg.setPointerCapture(e.pointerId);
  svg.style.cursor = 'grabbing';
});
svg.addEventListener('pointermove', (e) => {
  if (!drag) return;
  const p = toSvg(e);
  const now = Math.atan2(p.y - cy, p.x - cx);
  state.angle = drag.base + (now - drag.start) * 180 / Math.PI;
  render();
});
for (const type of ['pointerup', 'pointercancel']) {
  svg.addEventListener(type, (e) => {
    drag = null;
    if (svg.hasPointerCapture(e.pointerId)) svg.releasePointerCapture(e.pointerId);
    svg.style.cursor = 'grab';
  });
}
render();
</script>
```

Add a keyboard path on the same state: `ArrowLeft`/`ArrowRight` change `state.angle` by 5°, `Home` resets. A pointer-only figure is not finished.

### 2. Linked views (drag one thing, update another)

The Butane pattern: the molecule, the potential-energy curve and the readout all read the same state.

```js
const state = { phi: 180 };            // degrees

function energy(phi) {                 // your model, not invented data
  const r = phi * Math.PI / 180;
  return 12 * (1 + Math.cos(3 * r));   // 3-fold torsional barrier
}

function render() {
  nearTriad.setAttribute('transform', `rotate(${state.phi} ${cx} ${cy})`);
  for (let i = 0; i < 3; i++) {
    const a = (state.phi + 120 + i * 120) * Math.PI / 180;
    groups[i].setAttribute('x', cx + radius * Math.cos(a));
    groups[i].setAttribute('y', cy + radius * Math.sin(a));
  }
  dot.setAttribute('cx', xForPhi(state.phi));
  dot.setAttribute('cy', yForEnergy(energy(state.phi)));
  readout.textContent = `${Math.round(state.phi)}°`;
  conformer.textContent = conformerName(state.phi);  // gauche / trans / eclipsed
}
```

`xForPhi` and `yForEnergy` are fixed linear maps from the plot's domain to its pixel box. Draw the curve once from the same `energy()` function so the dot cannot drift off it.

### 3. Step-through (Next / Back / Restart)

Use a small state machine; do not encode the step in a pile of `display` flags.

```js
const steps = [
  { title: 'The C–C bond', show: ['bond'], say: 'This is the bond we look down.' },
  { title: 'Carbon 3', show: ['far'], say: 'These three bonds belong to carbon 3.' },
  { title: 'Carbon 2', show: ['near'], say: 'These belong to carbon 2.' },
];
let i = 0;
function render() {
  document.querySelectorAll('[data-step]').forEach(el => {
    el.style.display = steps[i].show.includes(el.dataset.step) ? '' : 'none';
  });
  instruction.textContent = steps[i].say;
  prev.disabled = i === 0;
  next.disabled = i === steps.length - 1;
}
next.onclick = () => { if (i < steps.length - 1) { i++; render(); } };
prev.onclick = () => { if (i > 0) { i--; render(); } };
restart.onclick = () => { i = 0; render(); };
```

Use real `<button>` elements, a visible `:focus-visible` style, and `aria-live="polite"` on the instruction. A clickable `<div>` is not a control.

### 4. Simulation loop (play / pause / speed)

One `requestAnimationFrame` loop, a fixed maximum step, and a pause when the tab is hidden. Do not drive the physics with `setInterval`.

```js
let paused = false, speed = 1, last = 0;
function frame(t) {
  if (!last) last = t;
  const dt = Math.min((t - last) / 1000, 0.05);
  last = t;
  if (!paused && !document.hidden) step(dt * speed);
  render();
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
document.addEventListener('visibilitychange', () => { last = 0; });
```

The first frame must be a valid state, not a blank canvas that only fills after the first tick.

### 5. Dependency-free 3-D projection (the Butane pattern)

If the request is a molecule, a camera orbit or a rotating solid, do the math yourself rather than pulling in a 3-D library.

```js
function project(p, ax, ay) {
  const cx = Math.cos(ax), sx = Math.sin(ax);
  const cy = Math.cos(ay), sy = Math.sin(ay);
  const y1 = p.y * cx - p.z * sx;
  const z1 = p.y * sx + p.z * cx;
  const x2 = p.x * cy + z1 * sy;
  const z2 = -p.x * sy + z1 * cy;
  const scale = focal / (focal + z2);
  return { x: originX + x2 * scale, y: originY + y1 * scale, z: z2, scale };
}
```

Project every point, sort by `z` (back to front), then draw the lines and atoms in that order. Scale the atom radius by `scale` and keep labels screen-aligned. The viewer only needs two angles: horizontal drag changes `ay`, vertical drag changes `ax`.

### 6. Libraries — only when they earn their weight

- Inline the code first. A 10–30 KB helper is cheaper than a dependency.
- A shared library page is `Animation:Lib/<name>.js`, created with `{{tool:mediawiki-mcp:create-page}}(title="Animation:Lib/<name>.js", source=<js>, contentModel="javascript")`. Reference it absolutely: `<script src="https://librescience.org/wiki/Special:AnimationFrame/Lib/<name>.js"></script>`.
- The two allowlisted CDNs are `https://cdn.jsdelivr.net` and `https://cdnjs.cloudflare.com`; pin the exact version and load only the script/style you need. The frame's CSP blocks everything else.
- Load at most one graphics library. A p5.js page pins **p5 1.11.10** (`https://cdn.jsdelivr.net/npm/p5@1.11.10/lib/p5.min.js`); do not use p5 2.x in the frame — at load it `fetch`es `translations/<lang>/extracted.json`, blocked by `connect-src 'none'` and logged as a CSP error. A local `Animation:Lib/p5.min.js` page is the fallback.
- Do not add a framework for a drag handler. A dependency that needs `fetch`, a worker or a build step does not belong in this frame.

### 7. Accessibility and reduced motion

```js
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
let paused = reduced;                 // start still, let the reader press Play
```

- Every pointer surface has a keyboard equivalent; every control is a real `<button>`, `<input>` or `<select>`.
- The SVG carries `<title>` and `<desc>`; controls carry visible or `aria-label` names.
- Do not move text while it is being read; move the frame, not the labels.
- `aria-live="polite"` for a changing instruction or value; do not announce every animation frame.

### 8. Performance

- Update `transform`, `opacity` and SVG attributes; avoid layout reads (`getBoundingClientRect`, `getTotalLength`) inside the hot loop.
- Cache paths, point arrays and text lengths; measure once at load.
- Cap the pixel ratio for a canvas; keep the SVG node count low.
- Stop the loop when the tab is hidden, and do not run an infinite loop that ignores `prefers-reduced-motion`.

### 9. Failure modes to design out

| Do not | Because |
|---|---|
| `fetch`, `XMLHttpRequest`, `WebSocket` | `connect-src 'none'`; the call never leaves the frame |
| `https://…` image, font, audio, video | `img-src`/`font-src`/`media-src` are `data:` only |
| `localStorage`, `document.cookie` | opaque origin; storage is unavailable or isolated |
| `window.open`, `top.location`, `parent.document` | no popups, no top navigation, no parent DOM |
| `<form action=…>` | `form-action 'none'` |
| `alert`/`confirm`/`prompt` | the sandbox has no `allow-modals` |
| a relative `Lib/foo.js` from a subpage | it resolves under the animation's subpage; use the absolute wiki URL |
| a looping animation as the only state | the first frame must read as a still; a reader may never see the loop |
