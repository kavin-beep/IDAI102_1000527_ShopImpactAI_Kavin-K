"""The dashboard's cinematic month line: an animated SVG line chart with its own control bar.

Python prepares the month's data (one point per day, plus every purchase), and a small, self-contained
HTML/JS page draws it inside a Streamlit component:

* a control bar to switch between estimated CO2e and spending, and between a running total and per-day values,
  with an animated total and a goal readout;
* a glowing line that draws itself in, a gradient area, purchase markers that pop in, a pulsing "today" dot,
  a dashed goal line and a hover/keyboard crosshair with a tooltip listing that day's purchases;
* a scrubber bar underneath: drag across it to zoom into part of the month, double-click or press Reset to go back.

Animation is skipped when the app's motion switch is off, in high contrast, or when the device asks for reduced motion.
"""
import calendar
import json
from datetime import date
from html import escape

from ui import CATEGORY_COLORS, CATEGORY_ICONS

# Colours for each theme: line, glow/accent, text, muted text, grid, tooltip card, card text and the goal line.
PALETTES = {
    "Normal": {"line": "#DCE6EA", "accent": "#9FD8B4", "ink": "#EEF2F4", "muted": "#B3C0C6", "grid": "rgba(255,255,255,.08)",
               "card": "rgba(46,57,64,.96)", "cardInk": "#EEF2F4", "goal": "#E8C872", "track": "rgba(255,255,255,.06)"},
    "Day": {"line": "#26323A", "accent": "#2F8F62", "ink": "#26323A", "muted": "#4F616B", "grid": "rgba(38,50,58,.12)",
            "card": "rgba(255,255,255,.97)", "cardInk": "#26323A", "goal": "#B07A12", "track": "rgba(38,50,58,.08)"},
    "Night": {"line": "#F0F2F3", "accent": "#3FE0D0", "ink": "#F0F2F3", "muted": "#A8AFB5", "grid": "rgba(255,255,255,.07)",
              "card": "rgba(23,25,28,.97)", "cardInk": "#F0F2F3", "goal": "#E8C872", "track": "rgba(255,255,255,.05)"},
    "Earth": {"line": "#F3EEDF", "accent": "#A8D5A2", "ink": "#F3EEDF", "muted": "#D2C8B0", "grid": "rgba(243,238,223,.09)",
              "card": "rgba(42,51,37,.97)", "cardInk": "#F3EEDF", "goal": "#E2C275", "track": "rgba(243,238,223,.06)"},
    "Contrast": {"line": "#FFFFFF", "accent": "#FFD400", "ink": "#FFFFFF", "muted": "#FFFFFF", "grid": "rgba(255,255,255,.35)",
                 "card": "#000000", "cardInk": "#FFFFFF", "goal": "#FFD400", "track": "#222222"},
}


def month_series(purchases, month, today=None):
    """Build the chart data: days in the month, the last day to draw, and every purchase with its day.

    The line stops at today for the current month, so it never draws into days that have not happened yet.
    """
    today = today or date.today()
    year, number = int(month[:4]), int(month[5:7])
    days = calendar.monthrange(year, number)[1]
    if (year, number) == (today.year, today.month):
        last = today.day
    elif (year, number) > (today.year, today.month):
        last = 1
    else:
        last = days
    rows = []
    for purchase in sorted(purchases, key=lambda p: p["purchase_date"]):
        day = int(purchase["purchase_date"][8:10])
        last = max(last, day)  # a purchase dated later this month still appears
        rows.append({"day": day, "type": purchase["product_type"], "icon": CATEGORY_ICONS.get(purchase["product_type"], "🛒"),
                     "color": CATEGORY_COLORS.get(purchase["product_type"], "#DCE6EA"), "brand": purchase["brand"],
                     "price": round(float(purchase["price"]), 2), "co2": round(float(purchase["estimated_co2"]), 2)})
    return {"days": days, "last": last, "purchases": rows,
            "label": date(year, number, 1).strftime("%B %Y"), "short": date(year, number, 1).strftime("%b")}


def month_line_html(purchases, month, theme="Normal", high_contrast=False, motion=True,
                    co2_goal=None, spend_goal=None, today=None):
    """Return the self-contained HTML page for the dashboard's animated month line."""
    palette = PALETTES["Contrast" if high_contrast else theme if theme in PALETTES else "Normal"]
    data = month_series(purchases, month, today)
    data["goals"] = {"co2": float(co2_goal) if co2_goal else None, "spend": float(spend_goal) if spend_goal else None}
    data["motion"] = bool(motion and not high_contrast)
    payload = json.dumps(data).replace("</", "<\\/")
    colors = json.dumps(palette)
    return (_TEMPLATE.replace("__DATA__", payload).replace("__COLORS__", colors)
            .replace("__TITLE__", escape(f"Running estimate for {data['label']}")))


_TEMPLATE = r"""<!doctype html><html><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet">
<style>
:root{--ink:#EEF2F4;--muted:#B3C0C6;--accent:#9FD8B4;--line:#DCE6EA;--grid:rgba(255,255,255,.08);--card:rgba(46,57,64,.96);--card-ink:#EEF2F4;--goal:#E8C872;--track:rgba(255,255,255,.06)}
*{box-sizing:border-box}html,body{margin:0;background:transparent;color:var(--ink);font-family:'DM Sans',system-ui,sans-serif;overflow:hidden}
.wrap{position:relative;padding:4px 2px 0}
.bar{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px;margin-bottom:6px}
.read{flex:1 0 100%}
.read b{display:block;font-size:30px;font-weight:600;letter-spacing:-.03em;line-height:1.05;font-variant-numeric:tabular-nums}
.read small{color:var(--muted);font-size:12.5px}
.seg{display:inline-flex;padding:3px;border-radius:999px;background:var(--track);border:1px solid var(--grid);position:relative}
.seg button{position:relative;z-index:1;border:0;background:transparent;color:var(--muted);font:600 12.5px 'DM Sans',sans-serif;padding:7px 14px;border-radius:999px;cursor:pointer;transition:color .3s}
.seg button[aria-pressed="true"]{color:var(--ink)}
.seg i{position:absolute;z-index:0;top:3px;bottom:3px;border-radius:999px;background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,.06));box-shadow:0 0 0 1px var(--grid),0 6px 18px -6px var(--accent);transition:left .45s cubic-bezier(.34,1.56,.64,1),width .45s cubic-bezier(.34,1.56,.64,1)}
.seg button:focus-visible,.reset:focus-visible,svg:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
svg{display:block;width:100%;overflow:visible}
.grid line{stroke:var(--grid);stroke-dasharray:2 6}
.axis text{fill:var(--muted);font-size:11.5px}
.glow{fill:none;stroke:var(--accent);stroke-width:12;opacity:.16;stroke-linecap:round;stroke-linejoin:round;filter:blur(3px)}
.path{fill:none;stroke:var(--line);stroke-width:2.8;stroke-linecap:round;stroke-linejoin:round}
.goal{stroke:var(--goal);stroke-width:1.6;stroke-dasharray:6 6;opacity:.9}
.goal-t{fill:var(--goal);font-size:11.5px;font-weight:700}
.mk{cursor:pointer;transform-box:fill-box;transform-origin:center}
.mk circle.core{stroke:rgba(0,0,0,.35);stroke-width:2}
.mk.pop{animation:pop .6s cubic-bezier(.34,1.56,.64,1) both}
@keyframes pop{0%{transform:scale(0)}100%{transform:scale(1)}}
.pulse{fill:none;stroke:var(--accent);stroke-width:2;animation:pulse 2.2s ease-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes pulse{0%{opacity:.9;transform:scale(.6)}100%{opacity:0;transform:scale(2.6)}}
.cross{stroke:var(--muted);stroke-width:1;stroke-dasharray:3 4;opacity:0;transition:opacity .2s}
.hot{opacity:0;transition:opacity .2s}
.tip{position:absolute;pointer-events:none;min-width:190px;max-width:260px;padding:10px 12px;border-radius:10px;background:var(--card);color:var(--card-ink);
  border:1px solid var(--grid);box-shadow:0 18px 40px -12px rgba(0,0,0,.55);font-size:12.5px;line-height:1.45;opacity:0;transform:translateY(6px);transition:opacity .18s,transform .18s}
.tip.on{opacity:1;transform:none}
.tip b{display:block;font-size:13.5px;margin-bottom:2px}
.tip .v{font-size:18px;font-weight:700;letter-spacing:-.02em}
.tip ul{list-style:none;margin:6px 0 0;padding:6px 0 0;border-top:1px solid var(--grid)}
.tip li{display:flex;gap:6px;justify-content:space-between}
.tip li span:first-child{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.scrub{position:relative;margin-top:4px;height:46px;border-radius:10px;background:var(--track);border:1px solid var(--grid);cursor:crosshair;touch-action:none}
.scrub svg{position:absolute;inset:0;height:100%}
.win{position:absolute;top:0;bottom:0;border-radius:9px;background:rgba(255,255,255,.10);box-shadow:inset 0 0 0 1px var(--accent);cursor:grab}
.win::before,.win::after{content:"";position:absolute;top:12px;bottom:12px;width:4px;border-radius:4px;background:var(--accent)}
.win::before{left:4px}.win::after{right:4px}
.foot{display:flex;justify-content:space-between;align-items:center;margin-top:6px;color:var(--muted);font-size:11.5px}
.reset{border:1px solid var(--grid);background:var(--track);color:var(--ink);font:600 11.5px 'DM Sans',sans-serif;padding:5px 12px;border-radius:999px;cursor:pointer;opacity:.5;transition:opacity .3s}
.reset.on{opacity:1}
.empty{display:grid;place-items:center;height:260px;color:var(--muted);font-size:14px;text-align:center}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style></head><body>
<div class="wrap" id="wrap" role="group" aria-label="__TITLE__">
  <div class="bar">
    <div class="read"><b id="total" aria-live="polite">0</b><small id="sub"></small></div>
    <div class="seg" id="measure" role="group" aria-label="Measure"><i></i>
      <button type="button" data-v="co2" aria-pressed="true">CO₂e</button><button type="button" data-v="spend" aria-pressed="false">Spending</button></div>
    <div class="seg" id="mode" role="group" aria-label="View"><i></i>
      <button type="button" data-v="total" aria-pressed="true">Running total</button><button type="button" data-v="day" aria-pressed="false">Per day</button></div>
  </div>
  <svg id="chart" tabindex="0" role="img" aria-label="Line chart. Use the left and right arrow keys to read each day."></svg>
  <div class="tip" id="tip" role="status"></div>
  <div class="scrub" id="scrub" title="Drag to zoom into part of the month · double-click to reset"><svg id="mini" preserveAspectRatio="none"></svg><div class="win" id="win"></div></div>
  <div class="foot"><span id="range"></span><button type="button" class="reset" id="reset">Reset zoom</button></div>
</div>
<script>
(function(){
const D = __DATA__, C = __COLORS__;
const root = document.documentElement.style;
Object.entries({ink:C.ink,muted:C.muted,accent:C.accent,line:C.line,grid:C.grid,card:C.card,'card-ink':C.cardInk,goal:C.goal,track:C.track}).forEach(([k,v])=>root.setProperty('--'+k,v));
const reduce = !D.motion || matchMedia('(prefers-reduced-motion: reduce)').matches;
const NS = 'http://www.w3.org/2000/svg';
const $ = id => document.getElementById(id);
const svg = $('chart'), tip = $('tip'), mini = $('mini'), scrub = $('scrub'), win = $('win');
const state = {measure:'co2', mode:'total', from:1, to:D.last, hover:null};
const H = 290, PAD = {l:46, r:18, t:22, b:30};

// Per-day totals and purchases, then the running total.
function series(){
  const daily = Array(D.days + 1).fill(0), buys = Array.from({length:D.days + 1}, () => []);
  D.purchases.forEach(p => { daily[p.day] += p[key()]; buys[p.day].push(p); });
  const out = []; let run = 0;
  for (let d = 1; d <= D.last; d++) { run += daily[d]; out.push({d, v: state.mode === 'total' ? run : daily[d], day: daily[d], buys: buys[d]}); }
  return out;
}
const key = () => state.measure === 'co2' ? 'co2' : 'price';  // each purchase stores 'co2' and 'price'
const fmt = v => state.measure === 'co2' ? v.toFixed(2) + ' kg' : 'INR ' + Math.round(v).toLocaleString('en-IN');
const short = v => state.measure === 'co2' ? (v >= 100 ? Math.round(v) : v.toFixed(v >= 10 ? 0 : 1)) : (v >= 1000 ? (v/1000).toFixed(v >= 10000 ? 0 : 1) + 'k' : Math.round(v));
const el = (tag, attrs, parent) => { const n = document.createElementNS(NS, tag); for (const k in attrs) n.setAttribute(k, attrs[k]); (parent || svg).appendChild(n); return n; };

// Smooth line through the points without overshooting (monotone cubic interpolation).
function curve(pts){
  if (pts.length < 2) return pts.length ? `M${pts[0][0]},${pts[0][1]}` : '';
  const n = pts.length, dx = [], m = [], t = [];
  for (let i = 0; i < n - 1; i++) { dx[i] = pts[i+1][0] - pts[i][0]; m[i] = (pts[i+1][1] - pts[i][1]) / (dx[i] || 1); }
  t[0] = m[0]; t[n-1] = m[n-2];
  for (let i = 1; i < n - 1; i++) t[i] = m[i-1] * m[i] <= 0 ? 0 : (m[i-1] + m[i]) / 2;
  for (let i = 0; i < n - 1; i++) { if (m[i] === 0) { t[i] = 0; t[i+1] = 0; continue; }
    const a = t[i] / m[i], b = t[i+1] / m[i], s = a*a + b*b; if (s > 9) { const k = 3 / Math.sqrt(s); t[i] = k*a*m[i]; t[i+1] = k*b*m[i]; } }
  let d = `M${pts[0][0]},${pts[0][1]}`;
  for (let i = 0; i < n - 1; i++) { const h = dx[i] / 3;
    d += `C${pts[i][0]+h},${pts[i][1]+t[i]*h} ${pts[i+1][0]-h},${pts[i+1][1]-t[i+1]*h} ${pts[i+1][0]},${pts[i+1][1]}`; }
  return d;
}

function countUp(node, to, text){
  if (reduce) { node.textContent = text(to); return; }
  const from = parseFloat(node.dataset.v || 0), t0 = performance.now();
  (function step(now){ const k = Math.min(1, (now - t0) / 900), e = 1 - Math.pow(1 - k, 3);
    node.textContent = text(from + (to - from) * e); if (k < 1) requestAnimationFrame(step); else node.dataset.v = to; })(t0);
}

let geo = null;
function draw(animate){
  const W = Math.max(300, $('wrap').clientWidth - 4);
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`); svg.setAttribute('height', H); svg.innerHTML = '';
  const all = series(), rows = all.filter(r => r.d >= state.from && r.d <= state.to);
  const total = all.reduce((s, r) => s + r.day, 0);
  const goal = state.mode === 'total' ? D.goals[state.measure] : null;
  countUp($('total'), total, fmt);
  $('sub').textContent = (goal ? `${Math.round(total / goal * 100)}% of your ${fmt(goal)} goal · ` : '') + `${D.purchases.length} purchase${D.purchases.length === 1 ? '' : 's'} in ${D.label}`;
  if (!D.purchases.length) { svg.innerHTML = ''; svg.setAttribute('height', 0); $('wrap').insertAdjacentHTML('beforeend', ''); return; }
  let top = Math.max(...rows.map(r => r.v), 0);
  const showGoal = goal && top >= goal * 0.45;  // only draw the goal line when it is near enough to read the line clearly
  if (showGoal) top = Math.max(top, goal);
  top = top * 1.18 || 1;
  const x0 = PAD.l, x1 = W - PAD.r, y0 = H - PAD.b, y1 = PAD.t;
  const span = Math.max(1, state.to - state.from);
  const X = d => x0 + (d - state.from) / span * (x1 - x0), Y = v => y0 - v / top * (y0 - y1);
  geo = {X, Y, rows, x0, x1};
  const defs = el('defs', {});
  const g = el('linearGradient', {id:'fill', x1:0, x2:0, y1:0, y2:1}, defs);
  el('stop', {offset:'0%', 'stop-color':C.accent, 'stop-opacity':.38}, g); el('stop', {offset:'70%', 'stop-color':C.accent, 'stop-opacity':.06}, g);
  el('stop', {offset:'100%', 'stop-color':C.accent, 'stop-opacity':0}, g);
  const clip = el('clipPath', {id:'reveal'}, defs), clipRect = el('rect', {x:0, y:0, width: animate && !reduce ? 0 : W, height:H}, clip);
  // grid and axes
  const grid = el('g', {class:'grid'}), axis = el('g', {class:'axis'});
  for (let i = 0; i <= 4; i++) { const v = top / 1.18 * i / 4, y = Y(v);
    el('line', {x1:x0, x2:x1, y1:y, y2:y}, grid); const t = el('text', {x:x0 - 10, y:y + 4, 'text-anchor':'end'}, axis); t.textContent = short(v); }
  const step = Math.max(1, Math.ceil(span / Math.max(2, Math.floor((x1 - x0) / 56))));
  for (let d = state.from; d <= state.to; d += step) { const t = el('text', {x:X(d), y:H - 8, 'text-anchor':'middle'}, axis); t.textContent = `${d} ${D.short}`; }
  if (showGoal) { const gy = Y(goal); el('line', {class:'goal', x1:x0, x2:x1, y1:gy, y2:gy});
    const t = el('text', {class:'goal-t', x:x1, y:gy - 7, 'text-anchor':'end'}); t.textContent = `Goal ${fmt(goal)}`; }
  // area, glow and line
  const pts = rows.map(r => [X(r.d), Y(r.v)]), path = curve(pts);
  const art = el('g', {'clip-path':'url(#reveal)'});
  if (pts.length > 1) el('path', {d:`${path}L${pts[pts.length-1][0]},${y0}L${pts[0][0]},${y0}Z`, fill:'url(#fill)'}, art);
  el('path', {class:'glow', d:path}, art);
  const line = el('path', {class:'path', d:path}, art);
  // purchase markers: one per purchase day, coloured by the day's largest purchase
  const marks = el('g', {});
  rows.filter(r => r.buys.length).forEach((r, i) => {
    const big = r.buys.reduce((a, b) => b[key()] > a[key()] ? b : a);
    // the outer group places the marker; the inner group pops (a CSS transform would otherwise replace the position)
    const at = el('g', {transform:`translate(${X(r.d)},${Y(r.v)})`}, marks);
    const m = el('g', {class:'mk' + (animate && !reduce ? ' pop' : ''), style:`animation-delay:${0.35 + i * 0.08}s`}, at);
    el('circle', {r:13, fill:big.color, opacity:.18}, m); el('circle', {class:'core', r:6.5, fill:big.color}, m);
  });
  // a pulsing dot on the latest day
  const lastRow = rows[rows.length - 1];
  if (lastRow) { el('circle', {class:'pulse', cx:X(lastRow.d), cy:Y(lastRow.v), r:8}); el('circle', {cx:X(lastRow.d), cy:Y(lastRow.v), r:4.5, fill:C.accent}); }
  // hover crosshair
  el('line', {class:'cross', id:'cross', x1:0, x2:0, y1:y1, y2:y0});
  el('circle', {class:'hot', id:'hot', r:7, fill:C.line, stroke:C.accent, 'stroke-width':3});
  // cinematic draw-in: the clip reveals left to right while a bright comet travels along the line
  if (animate && !reduce && line.getTotalLength) {
    const len = line.getTotalLength(), comet = el('circle', {r:5, fill:'#fff', style:'filter:drop-shadow(0 0 8px ' + C.accent + ')'}), t0 = performance.now();
    (function run(now){ const k = Math.min(1, (now - t0) / 1400), e = 1 - Math.pow(1 - k, 3), p = line.getPointAtLength(len * e);
      clipRect.setAttribute('width', p.x + 14); comet.setAttribute('cx', p.x); comet.setAttribute('cy', p.y);
      if (k < 1) requestAnimationFrame(run); else { clipRect.setAttribute('width', W); comet.remove(); } })(t0);
  }
  drawMini(all, W); placeWin(W);
  $('range').textContent = state.from === 1 && state.to === D.last ? `Showing the whole month · ${D.last} day${D.last === 1 ? '' : 's'}` : `Zoomed: ${state.from}–${state.to} ${D.short}`;
  $('reset').classList.toggle('on', !(state.from === 1 && state.to === D.last));
  if (state.hover) showDay(state.hover);
}

function drawMini(all, W){
  mini.setAttribute('viewBox', `0 0 ${W} 46`); mini.innerHTML = '';
  const top = Math.max(...all.map(r => r.v), 0) * 1.15 || 1, span = Math.max(1, D.last - 1);
  const pts = all.map(r => [6 + (r.d - 1) / span * (W - 12), 40 - r.v / top * 32]);
  const d = curve(pts);
  const n = document.createElementNS(NS, 'path'); n.setAttribute('d', `${d}L${pts[pts.length-1][0]},44L${pts[0][0]},44Z`); n.setAttribute('fill', C.accent); n.setAttribute('opacity', '.18'); mini.appendChild(n);
  const l = document.createElementNS(NS, 'path'); l.setAttribute('d', d); l.setAttribute('fill', 'none'); l.setAttribute('stroke', C.line); l.setAttribute('stroke-width', '1.5'); l.setAttribute('opacity', '.8'); mini.appendChild(l);
}
const dayAt = (px, W) => Math.min(D.last, Math.max(1, Math.round(1 + (px - 6) / (W - 12) * Math.max(1, D.last - 1))));
const pxAt = (d, W) => 6 + (d - 1) / Math.max(1, D.last - 1) * (W - 12);
function placeWin(W){ const a = pxAt(state.from, W), b = pxAt(state.to, W); win.style.left = (a - 6) + 'px'; win.style.width = Math.max(18, b - a + 12) + 'px'; }

function showDay(d){
  if (!geo) return; const r = geo.rows.find(r => r.d === d); if (!r) return hide();
  state.hover = d; const x = geo.X(d), y = geo.Y(r.v);
  const cross = $('cross'), hot = $('hot'); cross.setAttribute('x1', x); cross.setAttribute('x2', x); cross.style.opacity = 1;
  hot.setAttribute('cx', x); hot.setAttribute('cy', y); hot.style.opacity = 1;
  const list = r.buys.map(p => `<li><span>${p.icon} ${p.brand.replace(/[&<>]/g, '')}</span><span>${state.measure === 'co2' ? p.co2.toFixed(2) + ' kg' : 'INR ' + Math.round(p.price).toLocaleString('en-IN')}</span></li>`).join('');
  tip.innerHTML = `<b>${d} ${D.label}</b><span class="v">${fmt(r.v)}</span> <small>${state.mode === 'total' ? 'running total' : 'that day'}</small>${list ? `<ul>${list}</ul>` : '<ul><li><span>No purchases this day</span></li></ul>'}`;
  const box = svg.getBoundingClientRect(), sx = box.width / (geo.x1 + PAD.r), left = x * sx, wrapW = $('wrap').clientWidth;
  tip.style.left = Math.min(wrapW - 200, Math.max(0, left + (left > wrapW / 2 ? -214 : 16))) + 'px';
  tip.style.top = Math.max(60, y * sx + 30) + 'px'; tip.classList.add('on');
}
function hide(){ state.hover = null; tip.classList.remove('on'); ['cross', 'hot'].forEach(id => { const n = $(id); if (n) n.style.opacity = 0; }); }

svg.addEventListener('pointermove', e => { if (!geo) return; const box = svg.getBoundingClientRect(), x = (e.clientX - box.left) * (geo.x1 + PAD.r) / box.width;
  let best = geo.rows[0]; geo.rows.forEach(r => { if (Math.abs(geo.X(r.d) - x) < Math.abs(geo.X(best.d) - x)) best = r; }); if (best) showDay(best.d); });
svg.addEventListener('pointerleave', hide);
svg.addEventListener('keydown', e => { if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(e.key)) return; e.preventDefault();
  let d = state.hover || state.to; d = e.key === 'ArrowLeft' ? d - 1 : e.key === 'ArrowRight' ? d + 1 : e.key === 'Home' ? state.from : state.to;
  showDay(Math.min(state.to, Math.max(state.from, d))); });
svg.addEventListener('blur', hide);

// the control bar: animated sliding pill behind the chosen option
function seg(id, key){
  const box = $(id), pill = box.querySelector('i'), btns = [...box.querySelectorAll('button')];
  const place = () => { const on = btns.find(b => b.dataset.v === state[key]); pill.style.left = on.offsetLeft + 'px'; pill.style.width = on.offsetWidth + 'px'; };
  btns.forEach(b => b.addEventListener('click', () => { state[key] = b.dataset.v; btns.forEach(x => x.setAttribute('aria-pressed', x === b)); place(); hide(); draw(true); }));
  requestAnimationFrame(place); addEventListener('resize', place);
}
seg('measure', 'measure'); seg('mode', 'mode');

// the scrubber: drag to choose a range of days, drag the window to move it, double-click or Reset to see the whole month
let drag = null;
scrub.addEventListener('pointerdown', e => { if (D.last < 3) return; const box = scrub.getBoundingClientRect(), W = box.width, d = dayAt(e.clientX - box.left, W);
  const zoomed = !(state.from === 1 && state.to === D.last);  // at full view a drag always draws a new range
  drag = zoomed && e.target === win ? {move:true, start:d, from:state.from, to:state.to, W} : {move:false, start:d, W}; scrub.setPointerCapture(e.pointerId); });
scrub.addEventListener('pointermove', e => { if (!drag) return; const box = scrub.getBoundingClientRect(), d = dayAt(e.clientX - box.left, drag.W);
  if (drag.move) { const shift = Math.max(1 - drag.from, Math.min(D.last - drag.to, d - drag.start)); state.from = drag.from + shift; state.to = drag.to + shift; }
  else { state.from = Math.min(drag.start, d); state.to = Math.max(drag.start, d); if (state.to - state.from < 2) state.to = Math.min(D.last, state.from + 2); }
  placeWin(drag.W); });
scrub.addEventListener('pointerup', () => { if (drag) { drag = null; hide(); draw(false); } });
const reset = () => { state.from = 1; state.to = D.last; hide(); draw(true); };
scrub.addEventListener('dblclick', reset); $('reset').addEventListener('click', reset);

if (!D.purchases.length) { $('wrap').innerHTML = '<div class="empty">Add a purchase to watch this month’s line draw itself.</div>'; return; }
let raf; addEventListener('resize', () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => draw(false)); });
document.fonts && document.fonts.ready.then(() => draw(true)); setTimeout(() => { if (!geo) draw(true); }, 400);
})();
</script></body></html>"""
