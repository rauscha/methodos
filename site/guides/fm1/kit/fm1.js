// FM-1 guide kit: <fm1-keys>, <fm1-grid>, <fm1-roll>, <fm1-player>.
// Everything is drawn in ink on paper: marked things are filled, labelled, or outlined
// heavier, never told apart by hue alone.

const NS = 'http://www.w3.org/2000/svg';
const NATURALS = ['F3','G3','A3','B3','C4','D4','E4','F4','G4','A4','B4','C5','D5','E5','F5','G5'];
// accidental name -> index of the natural key on its left
const ACCIDENTALS = {'F#3':0,'G#3':1,'A#3':2,'C#4':4,'D#4':5,'F#4':7,'G#4':8,'A#4':9,'C#5':11,'D#5':12,'F#5':14};
const NAMES = ['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B'];
const noteName = m => NAMES[m % 12] + (Math.floor(m / 12) - 1);

function el(tag, attrs = {}, text) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (text != null) e.textContent = text;
  return e;
}
function svg(w, h, label) {
  const s = el('svg', {viewBox: `0 0 ${w} ${h}`, width: w, height: h, role: 'img', 'aria-label': label || ''});
  s.style.color = getComputedStyle(document.body).color;
  return s;
}
const songCache = {};
function loadSong(src) {
  if (!songCache[src]) songCache[src] = fetch(src).then(r => r.json());
  return songCache[src];
}
function cssVar(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }

// <fm1-keys mark="5:Dm7,8:G7,F#3:KICK"> : the 27 keys, naturals numbered 1-16.
class Fm1Keys extends HTMLElement {
  connectedCallback() {
    const marks = {};
    for (const part of (this.getAttribute('mark') || '').split(',').filter(Boolean)) {
      const [k, ...rest] = part.split(':');
      marks[k.trim()] = rest.join(':').trim();
    }
    const W = 38, H = 112, TOP = 58, BW = 24, BH = 64;
    const labels = [];
    const s = svg(16 * W + 2, TOP + H + 4, this.getAttribute('label') || 'FM-1 keys');
    const ink = 'currentColor', paper = cssVar('--key') || '#fff', dark = cssVar('--keyd') || '#222';
    NATURALS.forEach((n, i) => {
      const num = String(i + 1), x = 1 + i * W, on = num in marks || n in marks;
      const lab = marks[num] ?? marks[n];
      s.append(el('rect', {x, y: TOP, width: W, height: H, fill: paper, stroke: ink, 'stroke-width': on ? 2.5 : 1.2}));
      // a marked key is filled below the accidentals, so the accidentals stay visible
      if (on) s.append(el('rect', {x: x + 1, y: TOP + BH + 2, width: W - 2, height: H - BH - 3, fill: ink}));
      const landmark = [1, 5, 9, 13].includes(i + 1);
      s.append(el('text', {x: x + W / 2, y: TOP + H - 26, 'text-anchor': 'middle', 'font-size': 15, 'font-weight': landmark ? 800 : 500, fill: on ? paper : dark, 'font-family': 'system-ui,sans-serif'}, num));
      s.append(el('text', {x: x + W / 2, y: TOP + H - 9, 'text-anchor': 'middle', 'font-size': 10, fill: on ? paper : dark, 'font-family': 'system-ui,sans-serif'}, n));
      if (on && lab) labels.push([x + W / 2, lab]);
    });
    for (const [n, i] of Object.entries(ACCIDENTALS)) {
      const x = 1 + (i + 1) * W - BW / 2, on = n in marks;
      s.append(el('rect', {x, y: TOP, width: BW, height: BH, fill: on ? paper : dark, stroke: ink, 'stroke-width': on ? 3 : 1}));
      if (on) {
        s.append(el('text', {x: x + BW / 2, y: TOP + BH - 8, 'text-anchor': 'middle', 'font-size': 8, 'font-weight': 700, fill: '#111', 'font-family': 'system-ui,sans-serif'}, n.replace('#', '♯')));
        if (marks[n]) labels.push([x + BW / 2, marks[n]]);
      }
    }
    labels.sort((a, b) => a[0] - b[0]);
    let lastX = [-99, -99];
    for (const [cx, t] of labels) {
      // two staggered rows so neighbouring labels never collide; a tick joins label to key
      const lvl = cx - lastX[0] >= 44 ? 0 : (cx - lastX[1] >= 44 ? 1 : 0);
      lastX[lvl] = cx;
      this.label(s, cx, t, TOP - lvl * 26);
      if (lvl) s.append(el('line', {x1: cx, x2: cx, y1: TOP - 26, y2: TOP - 2, stroke: 'currentColor', 'stroke-width': 1}));
    }
    this.replaceChildren(s);
  }
  label(s, cx, text, top) {
    const lines = text.split('/');
    lines.forEach((t, j) => s.append(el('text', {x: cx, y: top - 5 - (lines.length - 1 - j) * 11, 'text-anchor': 'middle', 'font-size': 11, 'font-weight': 700, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, t)));
  }
}

// <fm1-grid src="../songs/x.json" lanes="0,1,2">: drum steps. Filled square = a hit,
// F in an outlined square = FILL ONLY, two bars = ratchet x2.
class Fm1Grid extends HTMLElement {
  async connectedCallback() {
    const song = await loadSong(this.getAttribute('src'));
    const want = (this.getAttribute('lanes') || '').split(',').filter(Boolean).map(Number);
    const lanes = song.drums.lanes.filter((_, i) => !want.length || want.includes(i));
    const C = 30, L = 112, T = 6;
    const s = svg(L + 16 * C + 2, T + lanes.length * C + 26, 'Drum steps');
    lanes.forEach((lane, r) => {
      const y = T + r * C;
      s.append(el('text', {x: 0, y: y + C / 2 + 4, 'font-size': 11, 'font-weight': 700, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, lane.name));
      s.append(el('text', {x: 0, y: y + C / 2 + 15, 'font-size': 9, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, 'pick: ' + lane.pick.replace('#', '♯')));
      for (let i = 1; i <= 16; i++) {
        const x = L + (i - 1) * C;
        s.append(el('rect', {x: x + 2, y: y + 2, width: C - 4, height: C - 4, fill: 'none', stroke: 'currentColor', 'stroke-width': 0.6, opacity: 0.5}));
        if (!lane.hits.includes(i)) continue;
        const rat = lane.ratchet?.[i] || 1;
        if (lane.fill) {
          s.append(el('rect', {x: x + 3, y: y + 3, width: C - 6, height: C - 6, fill: 'none', stroke: 'currentColor', 'stroke-width': 2.5}));
          s.append(el('text', {x: x + C / 2, y: y + C / 2 + 5, 'text-anchor': 'middle', 'font-size': 13, 'font-weight': 800, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, rat > 1 ? 'F×' + rat : 'F'));
        } else if (rat > 1) {
          for (let k = 0; k < rat; k++) s.append(el('rect', {x: x + 4 + k * (C - 8) / rat, y: y + 4, width: (C - 8) / rat - 2, height: C - 8, fill: 'currentColor'}));
        } else {
          s.append(el('rect', {x: x + 4, y: y + 4, width: C - 8, height: C - 8, fill: 'currentColor'}));
        }
      }
    });
    const yb = T + lanes.length * C;
    for (let i = 1; i <= 16; i++) {
      const beat = (i - 1) % 4 === 0;
      s.append(el('text', {x: L + (i - 1) * C + C / 2, y: yb + 16, 'text-anchor': 'middle', 'font-size': beat ? 13 : 10, 'font-weight': beat ? 800 : 400, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, i));
      if (beat) s.append(el('line', {x1: L + (i - 1) * C, x2: L + (i - 1) * C, y1: T, y2: yb + 2, stroke: 'currentColor', 'stroke-width': 2}));
    }
    this.replaceChildren(s);
  }
}

// <fm1-roll src="../songs/x.json" track="bass">: a piano roll, one bar = 16 steps,
// with the key to press under each note that starts a press.
class Fm1Roll extends HTMLElement {
  async connectedCallback() {
    const song = await loadSong(this.getAttribute('src'));
    const tr = song.tracks[this.getAttribute('track')];
    const pitches = tr.notes.map(n => n[2]);
    const lo = Math.min(...pitches), hi = Math.max(...pitches);
    const SW = 9, RH = 13, L = 40, T = 34, len = song.length;
    const rows = hi - lo + 1;
    const s = svg(L + len * SW + 2, T + rows * RH + 34, tr.name);
    s.append(el('text', {x: 0, y: 12, 'font-size': 11, 'font-weight': 700, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, tr.name));
    for (let p = lo; p <= hi; p++) {
      const y = T + (hi - p) * RH;
      const blackRow = [1, 3, 6, 8, 10].includes(p % 12);
      if (blackRow) s.append(el('rect', {x: L, y, width: len * SW, height: RH, fill: 'currentColor', opacity: 0.06}));
      if (pitches.includes(p)) s.append(el('text', {x: L - 4, y: y + RH - 2, 'text-anchor': 'end', 'font-size': 9, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, noteName(p)));
    }
    for (let st = 0; st <= len; st += 4) {
      const bar = st % 16 === 0;
      s.append(el('line', {x1: L + st * SW, x2: L + st * SW, y1: T, y2: T + rows * RH, stroke: 'currentColor', 'stroke-width': bar ? 2 : 0.5, opacity: bar ? 1 : 0.5}));
      if (bar && st < len) s.append(el('text', {x: L + st * SW + 3, y: T - 5, 'font-size': 11, 'font-weight': 700, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, `bar ${st / 16 + 1}` + (song.chordNames ? ' · ' + song.chordNames[st / 16] : '')));
    }
    const yk = T + rows * RH + 14;
    s.append(el('text', {x: L - 4, y: yk, 'text-anchor': 'end', 'font-size': 9, 'font-weight': 700, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, 'key'));
    for (const [st, l, p, key] of tr.notes) {
      const x = L + (st - 1) * SW, y = T + (hi - p) * RH;
      s.append(el('rect', {x: x + 1, y: y + 1, width: l * SW - 2, height: RH - 2, rx: 2, fill: 'currentColor'}));
      if (key) s.append(el('text', {x: x + 2, y: yk, 'font-size': 11, 'font-weight': 800, fill: 'currentColor', 'font-family': 'system-ui,sans-serif'}, key));
    }
    this.replaceChildren(s);
  }
}

// <fm1-player src="../songs/x.json" parts="drums,bass" fill label="...">: plain tones,
// the right notes at the right time; not the FM-1's sound.
class Fm1Player extends HTMLElement {
  connectedCallback() {
    const b = document.createElement('button');
    b.textContent = '▶ Play';
    b.setAttribute('aria-pressed', 'false');
    const sp = document.createElement('span');
    sp.textContent = this.getAttribute('label') || '';
    this.replaceChildren(b, sp);
    b.onclick = () => this.playing ? this.stop() : this.start();
    this.btn = b;
  }
  disconnectedCallback() { this.stop(); }
  async start() {
    const song = await loadSong(this.getAttribute('src'));
    const parts = (this.getAttribute('parts') || 'drums,bass,chords,melody').split(',');
    const ctx = this.ctx || (this.ctx = new AudioContext());
    await ctx.resume();
    const out = ctx.createGain(); out.gain.value = 0.5; out.connect(ctx.destination);
    this.out = out;
    const stepDur = 60 / song.bpm / 4;
    let step = 0, t = ctx.currentTime + 0.08;
    this.playing = true; this.btn.textContent = '■ Stop'; this.btn.setAttribute('aria-pressed', 'true');
    const tick = () => {
      while (t < ctx.currentTime + 0.25) {
        const s1 = (step % song.length) + 1, bar = Math.floor((step % song.length) / 16);
        if (parts.includes('drums')) {
          const ds = (step % song.drums.length) + 1;
          for (const lane of song.drums.lanes) {
            if (lane.fill && !(this.hasAttribute('fill') && bar === 3)) continue;
            if (!lane.hits.includes(ds)) continue;
            const r = lane.ratchet?.[ds] || 1;
            for (let k = 0; k < r; k++) this.drum(lane.sound, t + k * stepDur / r);
          }
        }
        for (const name of ['bass', 'chords', 'melody']) {
          if (!parts.includes(name)) continue;
          const tr = song.tracks[name];
          for (const [st, l, p] of tr.notes) if (st === s1) this.tone(tr.sound, p, t, l * stepDur);
        }
        step++; t += stepDur;
      }
    };
    tick();
    this.timer = setInterval(tick, 50);
  }
  stop() {
    clearInterval(this.timer);
    if (this.out) { const o = this.out; o.gain.setTargetAtTime(0, this.ctx.currentTime, 0.03); setTimeout(() => o.disconnect(), 300); }
    this.playing = false;
    if (this.btn) { this.btn.textContent = '▶ Play'; this.btn.setAttribute('aria-pressed', 'false'); }
  }
  tone(kind, midi, t, dur) {
    const ctx = this.ctx, f = 440 * 2 ** ((midi - 69) / 12);
    const o = ctx.createOscillator(), g = ctx.createGain();
    const shape = {bass: ['sine', 0.5], keys: ['triangle', 0.09], flute: ['triangle', 0.16]}[kind] || ['sine', 0.2];
    o.type = shape[0]; o.frequency.value = f;
    if (kind === 'bass') { o.frequency.setValueAtTime(f * 2, t); o.frequency.exponentialRampToValueAtTime(f, t + 0.06); }
    g.gain.setValueAtTime(0, t);
    g.gain.linearRampToValueAtTime(shape[1], t + (kind === 'flute' ? 0.04 : 0.008));
    g.gain.setTargetAtTime(shape[1] * (kind === 'keys' ? 0.5 : 0.8), t + 0.05, 0.2);
    g.gain.setTargetAtTime(0, t + dur * 0.95, kind === 'keys' ? 0.15 : 0.05);
    o.connect(g).connect(this.out); o.start(t); o.stop(t + dur + 0.8);
  }
  drum(kind, t) {
    const ctx = this.ctx;
    if (kind === 'kick') {
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.frequency.setValueAtTime(140, t); o.frequency.exponentialRampToValueAtTime(45, t + 0.12);
      g.gain.setValueAtTime(0.9, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.35);
      o.connect(g).connect(this.out); o.start(t); o.stop(t + 0.4);
      return;
    }
    const len = kind === 'hat' ? 0.05 : 0.18;
    const buf = ctx.createBuffer(1, Math.ceil(ctx.sampleRate * len), ctx.sampleRate);
    const d = buf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    const n = ctx.createBufferSource(); n.buffer = buf;
    const flt = ctx.createBiquadFilter(); flt.type = kind === 'hat' ? 'highpass' : 'bandpass'; flt.frequency.value = kind === 'hat' ? 7000 : 1800;
    const g = ctx.createGain(); g.gain.setValueAtTime(kind === 'hat' ? 0.25 : 0.5, t); g.gain.exponentialRampToValueAtTime(0.001, t + len);
    n.connect(flt).connect(g).connect(this.out); n.start(t);
  }
}

customElements.define('fm1-keys', Fm1Keys);
customElements.define('fm1-grid', Fm1Grid);
customElements.define('fm1-roll', Fm1Roll);
customElements.define('fm1-player', Fm1Player);
