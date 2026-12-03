/* Adon Mevix page logic: scroll scenes, DNA service cards, process path, pricing tabs, work gallery, contact form. */
{
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const root = document.documentElement;
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const coarse = matchMedia('(pointer: coarse)').matches;
const small = Math.min(innerWidth, innerHeight) < 700 || coarse;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const LAST_SCENE = 6;

/* ---------- decoding headline effect ---------- */
const GLYPHS = 'ADONMEVIXadonmevix*+/';
function scramble(el) {
  const fin = el.dataset.txt || (el.dataset.txt = el.textContent);
  if (RM) { el.textContent = fin; return; }
  const n = fin.length, dur = Math.min(1200, 480 + n * 24), t0 = performance.now();
  const order = Array.from({ length: n }, (_, i) => i / n * .7 + Math.random() * .3);
  cancelAnimationFrame(el._raf);
  const step = now => {
    const k = Math.min(1, (now - t0) / dur);
    let s = '';
    for (let i = 0; i < n; i++) { const c = fin[i]; s += (c === ' ' || k >= order[i]) ? c : GLYPHS[Math.random() * GLYPHS.length | 0]; }
    el.textContent = s;
    if (k < 1) el._raf = requestAnimationFrame(step);
  };
  el._raf = requestAnimationFrame(step);
}
const reveal = new IntersectionObserver(entries => {
  for (const e of entries) {
    if (!e.isIntersecting) continue;
    if (e.target.classList.contains('rv')) e.target.classList.add('in'); else scramble(e.target);
  }
}, { threshold: .25 });
$$('[data-scr]:not(.card [data-scr]), .rv').forEach(el => reveal.observe(el));

/* ---------- scroll position -> 3D scene ---------- */
const sections = $$('[data-scene]');
let keys = [[0, +(sections[0]?.dataset.scene || 0)]], VH = innerHeight;
function measure() {
  VH = innerHeight; keys = [];
  for (const s of sections) {
    const T = s.getBoundingClientRect().top + scrollY, H = s.offsetHeight, k = +s.dataset.scene;
    keys.push([T, k]);
    if (H > VH + 2) keys.push([T + H - VH, k]);
  }
  if (!keys.length) keys = [[0, 0]];
  measureServices(); buildPath();
}
function sceneAt(y) {
  if (y <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [a, ka] = keys[i - 1], [b, kb] = keys[i];
    if (y <= b) return b > a ? ka + (kb - ka) * (y - a) / (b - a) : kb;
  }
  return keys[keys.length - 1][1];
}

/* ---------- services: glass cards revolving around the DNA ---------- */
const svc = $('#services.services'), cards = $$('.card'), NC = cards.length;
const STEP_DEG = 60; // one card every 60 degrees: six per turn of the helix
let sT = 0, sH = 1, tiltX = 0, tiltY = 0, spinTarget = 0;
function measureServices() { if (svc) { sT = svc.getBoundingClientRect().top + scrollY; sH = svc.offsetHeight; } }
function layoutCards() {
  if (!svc || !NC) return;
  const f = clamp((scrollY - sT) / Math.max(1, sH - VH), 0, 1) * (NC - 1), W = innerWidth;
  const radius = W < 600 ? Math.min(W * .42, 180) : Math.min(W * .27, 400), dy = W < 600 ? 92 : 118;
  spinTarget = -f * STEP_DEG * Math.PI / 180;
  cards.forEach((c, i) => {
    const d = i - f, th = d * STEP_DEG, facing = Math.cos(th * Math.PI / 180);
    if (Math.abs(d) > 2.6 || facing < .02) {
      if (c.style.visibility !== 'hidden') { c.style.visibility = 'hidden'; c.style.opacity = 0; }
      return;
    }
    const near = Math.abs(d) < .5;
    const side = W < 600 ? .55 : 1; // phones: keep the neighbours quieter so the front card reads clearly
    const o = clamp((.18 * side + (.82 + .18 * (1 - side)) * facing ** (W < 600 ? 4 : 2)) * (1 - Math.max(0, Math.abs(d) - 1) * .55), 0, 1);
    const tilt = near ? ` rotateY(${(tiltX * 6).toFixed(2)}deg) rotateX(${(-tiltY * 5).toFixed(2)}deg)` : '';
    c.style.transform = `translate(-50%,-50%) translateY(${(d * dy).toFixed(1)}px) rotateY(${th.toFixed(2)}deg) translateZ(${radius.toFixed(0)}px)${tilt}`;
    c.style.opacity = o.toFixed(3);
    c.style.visibility = 'visible';
    c.style.pointerEvents = near ? 'auto' : 'none';
    c.style.zIndex = near ? 3 : 1;
  });
}
$('.stick')?.addEventListener('pointermove', e => { tiltX = (e.clientX / innerWidth - .5) * 2; tiltY = (e.clientY / innerHeight - .5) * 2; });

/* ---------- how we work: a path that draws itself through six stages ---------- */
const proc = $('#process'), track = proc?.querySelector('.track'), svgPath = proc?.querySelector('.path');
const pathBase = proc?.querySelector('.path .base'), pathLine = proc?.querySelector('.path .line'), steps = proc ? [...proc.querySelectorAll('.step')] : [];
let pathLen = 0;
function buildPath() {
  if (!track || steps.length < 2) return;
  const tr = track.getBoundingClientRect();
  const pts = steps.map(s => { const n = s.querySelector('.node').getBoundingClientRect(); return [n.left + n.width / 2 - tr.left, n.top + n.height / 2 - tr.top]; });
  svgPath.setAttribute('viewBox', `0 0 ${tr.width.toFixed(1)} ${tr.height.toFixed(1)}`);
  let d = `M${pts[0][0].toFixed(1)},${pts[0][1].toFixed(1)}`;
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6], c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += ` C${c1.map(v => v.toFixed(1))} ${c2.map(v => v.toFixed(1))} ${p2.map(v => v.toFixed(1))}`;
  }
  pathBase.setAttribute('d', d); pathLine.setAttribute('d', d);
  pathLen = pathLine.getTotalLength();
  pathLine.style.strokeDasharray = pathLen;
}
function updatePath() {
  if (!track || !pathLen) return;
  let p;
  if (getComputedStyle(proc.querySelector('.pin')).position === 'sticky') {
    const T = proc.getBoundingClientRect().top + scrollY;
    p = clamp(((scrollY - T) / Math.max(1, proc.offsetHeight - VH) - .05) / .8, 0, 1);
  } else {
    const r = track.getBoundingClientRect();
    p = clamp((VH * .72 - r.top) / r.height, 0, 1);
  }
  if (RM) p = p > 0 ? 1 : 0;
  pathLine.style.strokeDashoffset = (pathLen * (1 - p)).toFixed(1);
  steps.forEach((s, i) => s.classList.toggle('on', p >= i / (steps.length - 1) - .03));
}

/* ---------- pricing tabs ---------- */
const tabs = $$('[role=tab]');
const selectTab = (tab, focusIt) => {
  tabs.forEach(t => {
    const on = t === tab;
    t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1;
    document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
  });
  if (focusIt) tab.focus();
  requestAnimationFrame(measure);
};
tabs.forEach((t, i) => {
  t.addEventListener('click', () => selectTab(t));
  t.addEventListener('keydown', e => {
    const step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
    if (step) { e.preventDefault(); selectTab(tabs[(i + step + tabs.length) % tabs.length], true); }
  });
});

/* ---------- work gallery: filters and a larger view ---------- */
const filters = $$('.filters button'), shots = $$('.shot');
filters.forEach(b => b.addEventListener('click', () => {
  filters.forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
  shots.forEach(s => { s.hidden = b.dataset.filter !== 'all' && s.dataset.group !== b.dataset.filter; });
  requestAnimationFrame(measure);
}));
const lightbox = $('#lightbox');
$$('.shot-open').forEach(b => b.addEventListener('click', () => {
  if (!lightbox || typeof lightbox.showModal !== 'function') return;
  lightbox.querySelector('img').src = b.dataset.src;
  lightbox.querySelector('img').alt = b.dataset.title;
  lightbox.querySelector('.lb-title').textContent = b.dataset.title;
  lightbox.showModal();
}));
lightbox?.querySelector('.x').addEventListener('click', () => lightbox.close());
lightbox?.addEventListener('click', e => { if (e.target === lightbox) lightbox.close(); });

/* ---------- mobile menu ---------- */
const menuBtn = $('.menu-btn'), menu = $('#menu');
const setMenu = open => { menu.hidden = !open; menuBtn.setAttribute('aria-expanded', open); menuBtn.textContent = open ? 'Close' : 'Menu'; root.style.overflow = open ? 'hidden' : ''; };
menuBtn?.addEventListener('click', () => setMenu(menu.hidden));
menu?.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
addEventListener('keydown', e => { if (e.key === 'Escape' && menu && !menu.hidden) setMenu(false); });

/* ---------- contact form ---------- */
const form = $('#enquiry');
// Pricing and service pages link here with ?package=... or ?service=... to pre-fill the form.
if (form) {
  const params = new URLSearchParams(location.search);
  const pick = (field, value) => { if (value && [...field.options].some(o => o.value === value)) field.value = value; };
  pick(form.elements.service, params.get('service'));
  pick(form.elements.plan, params.get('package'));
}
form?.addEventListener('submit', async e => {
  e.preventDefault();
  const msg = form.querySelector('.msg'), btn = form.querySelector('button[type=submit]');
  const data = Object.fromEntries(new FormData(form));
  const need = { name: 'Please add your name.', contact: 'Add an email or phone number so we can reply.', message: 'Tell us a little about what you need.' };
  let first = null;
  for (const [k, text] of Object.entries(need)) {
    const field = form.elements[k], bad = !String(data[k] || '').trim();
    field.setAttribute('aria-invalid', bad);
    if (bad && !first) first = [field, text];
  }
  if (first) { msg.textContent = first[1]; first[0].focus(); return; }

  btn.disabled = true; msg.textContent = 'Sending…';
  let res = null, body = {};
  try {
    res = await fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
    body = await res.json().catch(() => ({}));
  } catch (_) { res = null; }
  btn.disabled = false;

  if (res && res.ok && body.ok) { form.reset(); msg.textContent = 'Thank you! Your message is with the Adon Mevix team. We’ll be in touch soon.'; return; }
  if (res && res.status === 400 && body.errors) {
    const [k, text] = Object.entries(body.errors)[0];
    form.elements[k]?.setAttribute('aria-invalid', true); msg.textContent = text; return;
  }
  // The site couldn't send it (email not set up, offline, or a static preview).
  const email = body.email || 'adonmevix@gmail.com';
  const text = `Hi Adon Mevix,\n\n${data.message}\n\nName: ${data.name}\nContact: ${data.contact}\nService: ${data.service || 'Not sure yet'}\nPackage: ${data.plan || 'Not decided'}`;
  msg.textContent = '';
  const line = document.createElement('span');
  try {
    await navigator.clipboard.writeText(text);
    line.textContent = `We couldn’t send this from the website, so your message is copied. Paste it into an email to ${email} or call +91 92341 93677.`;
    msg.append(line);
  } catch (_) {
    line.textContent = `We couldn’t send this from the website. Please email it to ${email}:`;
    const box = document.createElement('textarea'); box.readOnly = true; box.value = text; box.setAttribute('aria-label', 'Your message');
    msg.append(line, box); box.select();
  }
});

/* ---------- cursor + pointer ---------- */
const cur = $('.cur');
let cx = innerWidth / 2, cy = innerHeight / 2, px = cx, py = cy, tmx = 0, tmy = 0, mx = 0, my = 0, mouse = false;
addEventListener('pointermove', e => { px = e.clientX; py = e.clientY; mouse = e.pointerType === 'mouse'; tmx = (px / innerWidth - .5) * 2; tmy = -(py / innerHeight - .5) * 2; });
document.addEventListener('pointerover', e => cur.classList.toggle('big', !!e.target.closest('a,button,.card,select,input,textarea')));

/* ---------- WebGL stage ---------- */
// The knight's particle points load from a JSON file, only on pages that show the logo scene.
let stage = null;
const canvas = $('#gl');
function startStage(logo) {
  if (stage || root.classList.contains('nogl')) return;
  try { stage = window.AMStage && window.AMStage.create(canvas, { logo, small, dnaSide: document.body.classList.contains('page-services') }); } catch (err) { console.error(err); stage = null; }
  if (!stage) root.classList.add('nogl');
}
if (sections.some(s => s.dataset.scene === '0') && canvas.dataset.points && window.fetch) {
  const fallback = setTimeout(() => startStage([]), 3000);
  fetch(canvas.dataset.points).then(r => r.json()).then(points => { clearTimeout(fallback); startStage(points); })
    .catch(() => { clearTimeout(fallback); startStage([]); });
} else startStage([]);

/* ---------- main loop ---------- */
measure();
addEventListener('resize', measure); addEventListener('load', measure);
if (document.fonts) document.fonts.ready.then(measure);
new ResizeObserver(() => measure()).observe(document.body);
let S = sceneAt(scrollY), spin = 0, last = performance.now(), t = 0;
const t0 = last + 250, bar = $('.rail b');
function frame(now) {
  const dt = Math.min(.05, (now - last) / 1000); last = now; t += dt * (RM ? .25 : 1);
  const target = clamp(sceneAt(scrollY), 0, LAST_SCENE);
  S += (target - S) * (1 - Math.exp(-dt * 4.2)); if (Math.abs(target - S) < 1e-4) S = target;
  if (!mouse) { tmx = Math.sin(t * .21) * .35; tmy = Math.cos(t * .17) * .2; }
  mx += (tmx - mx) * (1 - Math.exp(-dt * 3)); my += (tmy - my) * (1 - Math.exp(-dt * 3));
  cx += (px - cx) * (1 - Math.exp(-dt * 14)); cy += (py - cy) * (1 - Math.exp(-dt * 14));
  cur.style.transform = `translate(${cx}px,${cy}px)`;
  layoutCards(); updatePath();
  spin += (spinTarget - spin) * (1 - Math.exp(-dt * 6));
  const max = document.documentElement.scrollHeight - VH, rh = bar.parentNode.clientHeight;
  bar.style.transform = `translateY(${(max > 0 ? scrollY / max : 0) * (rh - 26)}px)`;
  if (stage) { const k = clamp((now - t0) / 2800, 0, 1); stage.draw(S, t, RM ? 1 : 1 - Math.pow(1 - k, 3), mx, my, spin); }
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
requestAnimationFrame(() => root.classList.add('ready'));
}
