(() => {
  const d = document, R = d.documentElement, $ = (s, e = d) => e.querySelector(s);
  let t;
  try { t = localStorage.theme } catch (e) {}
  R.dataset.theme = t || (matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light');
  const num = (v, n, min = 0) => { if (v.trim() === '' || !isFinite(+v) || +v < min) throw Error('Enter a valid ' + n + (min === 0 ? ' (0 or more).' : '.')); return +v };
  const f = n => +n.toFixed(2) + '';
  const pos = (v, n) => { const x = num(v, n); if (!x) throw Error(n + ' must be above 0.'); return x };
  const U = { m: ['length', 1], km: ['length', 1000], cm: ['length', .01], mile: ['length', 1609.344], foot: ['length', .3048], inch: ['length', .0254], kg: ['weight', 1], g: ['weight', .001], lb: ['weight', .45359237], oz: ['weight', .028349523125], C: ['temp'], F: ['temp'], K: ['temp'] };
  const today = () => new Date(Date.now() - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
  const count = s => { const w = (s.trim().match(/\S+/g) || []).length; return { w, c: [...s].length, n: [...s.replace(/\s/g, '')].length, l: s ? s.split('\n').length : 0 } };
  const txt = ['s|Your text|area'], img = ['file|Choose an image|file'];
  const T = {
    'age-calculator': [['a|Date of birth|date', 'b|Age on|date'], v => {
      if (!v.a || !v.b) throw Error('Choose both dates.');
      const a = new Date(v.a), b = new Date(v.b);
      if (a > b) throw Error('Date of birth must be before the second date.');
      const add = m => { const y = a.getUTCFullYear(), mo = a.getUTCMonth() + m, last = new Date(Date.UTC(y, mo + 1, 0)).getUTCDate(); return new Date(Date.UTC(y, mo, Math.min(a.getUTCDate(), last))) };
      let m = (b.getUTCFullYear() - a.getUTCFullYear()) * 12 + b.getUTCMonth() - a.getUTCMonth();
      if (add(m) > b) m--;
      return `${m / 12 | 0} years, ${m % 12} months, ${(b - add(m)) / 864e5} days\nTotal days: ${(b - a) / 864e5}`;
    }],
    'percentage-calculator': [['m|Question|select|What is X% of Y;X is what % of Y;% change from X to Y', 'x|X|number', 'y|Y|number'], v => {
      const x = num(v.x, 'X', -1e300), y = num(v.y, 'Y', -1e300);
      if (v.m[0] == 'W') return f(x * y / 100);
      if (v.m[0] == 'X') { if (!y) throw Error('Y cannot be 0.'); return f(x / y * 100) + '%' }
      if (!x) throw Error('X cannot be 0.');
      return f((y - x) / Math.abs(x) * 100) + '%';
    }],
    'gst-calculator': [['a|Amount|number', 'r|GST rate %|number||18', 'm|Amount is|select|Excluding GST;Including GST'], v => {
      const a = num(v.a, 'amount'), r = num(v.r, 'rate'), n = v.m[0] == 'E' ? a : a / (1 + r / 100), g = n * r / 100;
      return `Net amount: ${n.toFixed(2)}\nGST: ${g.toFixed(2)}\nCGST / SGST: ${(g / 2).toFixed(2)} each (within a state)\nTotal: ${(n + g).toFixed(2)}`;
    }],
    'bmi-calculator': [['w|Weight (kg)|number', 'h|Height (cm)|number'], v => {
      const b = pos(v.w, 'Weight') / (pos(v.h, 'Height') / 100) ** 2;
      return `BMI: ${b.toFixed(1)}\nWHO adult category: ${b < 18.5 ? 'Underweight' : b < 25 ? 'Healthy weight' : b < 30 ? 'Overweight' : 'Obesity'}`;
    }],
    'word-counter': [txt, v => { const c = count(v.s); return `Words: ${c.w}\nCharacters: ${c.c}\nLines: ${c.l}\nReading time: ${Math.ceil(c.w / 200)} min` }],
    'character-counter': [txt, v => { const c = count(v.s); return `With spaces: ${c.c}\nWithout spaces: ${c.n}\nUTF-8 bytes: ${new TextEncoder().encode(v.s).length}` }],
    'case-converter': [[...txt, 'm|Convert to|select|UPPER CASE;lower case;Title Case;Sentence case'], v => {
      const l = v.s.toLowerCase();
      return v.m[0] == 'U' ? v.s.toUpperCase() : v.m[0] == 'l' ? l : v.m[0] == 'T' ? l.replace(/(^|\s)(\p{L})/gu, (m, a, b) => a + b.toUpperCase()) : l.replace(/(^\s*|[.!?]\s+)(\p{L})/gu, (m, a, b) => a + b.toUpperCase());
    }],
    'unit-converter': [['x|Value|number', 'a|From|select|' + Object.keys(U).join(';'), 'b|To|select|' + Object.keys(U).join(';')], v => {
      const x = num(v.x, 'value', -1e300), A = U[v.a], B = U[v.b];
      if (A[0] != B[0]) throw Error('Choose two units of the same type (length, weight or temperature).');
      let r;
      if (A[0] == 'temp') {
        const c = v.a == 'F' ? (x - 32) * 5 / 9 : v.a == 'K' ? x - 273.15 : x;
        if (c < -273.15) throw Error('Below absolute zero.');
        r = v.b == 'F' ? c * 9 / 5 + 32 : v.b == 'K' ? c + 273.15 : c;
      } else r = x * A[1] / B[1];
      return +r.toPrecision(10) + ' ' + v.b;
    }],
    'json-formatter': [['s|JSON|area', 'm|Output|select|Formatted;Minified'], v => JSON.stringify(JSON.parse(v.s), null, v.m[0] == 'F' ? 2 : 0)],
    'marks-percentage-calculator': [['a|Marks obtained, one per subject, comma separated|text', 'b|Maximum marks per subject|number||100'], v => {
      const m = v.a.split(',').map(x => num(x, 'mark')), x = pos(v.b, 'Maximum');
      if (m.some(n => n > x)) throw Error('A mark is higher than the maximum.');
      const s = m.reduce((p, n) => p + n);
      return `Total: ${f(s)} / ${x * m.length}\nPercentage: ${f(s / x / m.length * 100)}%`;
    }],
    'qr-code-generator': [['s|Text or link|area'], v => {
      if (!v.s.trim()) throw Error('Enter text or a link.');
      const q = qrcode(0, 'M'); qrcode.stringToBytes = qrcode.stringToBytesFuncs['UTF-8'];
      try { q.addData(v.s); q.make() } catch (e) { throw Error('Text is too long for a QR code.') }
      const n = q.getModuleCount(), c = d.createElement('canvas'), g = c.getContext('2d');
      c.width = c.height = (n + 8) * 8; g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); g.fillStyle = '#000';
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (q.isDark(y, x)) g.fillRect((x + 4) * 8, (y + 4) * 8, 8, 8);
      return c;
    }],
    'image-resizer': [[...img, 'w|New width in pixels (height keeps the ratio)|number||800'], v => image(v, pos(v.w, 'Width'))],
    'image-compressor': [[...img, 'q|Quality (1 to 100)|number||70', 'm|Format|select|webp;jpeg'], v => image(v)],
    'study-timer': [['m|Minutes|number||25']]
  };
  async function image(v, w) {
    if (!v.file) throw Error('Choose an image file.');
    let b;
    try { b = await createImageBitmap(v.file) } catch (e) { throw Error('This file is not a readable image.') }
    const c = d.createElement('canvas'); c.width = Math.round(w || b.width); c.height = Math.round(b.height * c.width / b.width);
    if (!c.height || c.width * c.height > 4e7) throw Error('Choose a width that gives a sensible image size.');
    const g = c.getContext('2d'), type = w ? (v.file.type == 'image/jpeg' ? 'image/jpeg' : 'image/png') : 'image/' + v.m, q = w ? .92 : num(v.q, 'quality', 1) / 100;
    if (q > 1) throw Error('Quality must be 1 to 100.');
    if (type == 'image/jpeg') { g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height) }
    g.drawImage(b, 0, 0, c.width, c.height);
    const o = await new Promise(r => c.toBlob(r, type, q));
    c.blob = o;
    c.note = `${c.width}×${c.height}, ${(v.file.size / 1024).toFixed(1)} KB → ${(o.size / 1024).toFixed(1)} KB${o.size >= v.file.size ? ' (not smaller, keep your original or lower the settings)' : ''}`;
    return c;
  }
  const save = (blob, name) => { const a = d.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1e4) };
  function mount(el) {
    const id = el.dataset.tool, [spec, run] = T[id];
    el.innerHTML = spec.map(s => {
      const [k, l, y, o, def] = s.split('|'), i = id + k, dv = def || (y == 'date' && k == 'b' ? today() : '');
      return `<label for="${i}">${l}</label>` + (y == 'area' ? `<textarea id="${i}" data-k="${k}"></textarea>` : y == 'select' ? `<select id="${i}" data-k="${k}">${o.split(';').map(x => `<option>${x}</option>`).join('')}</select>` : `<input id="${i}" data-k="${k}" type="${y}" ${y == 'file' ? 'accept="image/*"' : ''} ${y == 'number' ? 'step="any"' : ''} value="${dv}">`);
    }).join('') + '<div class="row"></div><p class="err" role="alert"></p><pre aria-live="polite" hidden></pre><div class="out"></div>';
    const row = $('.row', el), pre = $('pre', el), err = $('.err', el), out = $('.out', el);
    const btn = (n, fn, c = '') => { const b = d.createElement('button'); b.textContent = n; b.className = c; b.onclick = fn; row.append(b); return b };
    const vals = () => Object.fromEntries([...el.querySelectorAll('[data-k]')].map(e => [e.dataset.k, e.type == 'file' ? e.files[0] : e.value]));
    if (!run) {
      let left = 0, end = 0, h;
      pre.hidden = false;
      const show = s => pre.textContent = `${String(s / 60 | 0).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
      show(1500);
      const stop = () => { if (h) { left = Math.max(0, Math.ceil((end - Date.now()) / 1000)); clearInterval(h); h = 0 } };
      btn('Start', () => {
        if (h) return;
        err.textContent = '';
        try { if (!left) left = Math.round(pos(vals().m, 'Minutes') * 60) } catch (e) { return err.textContent = e.message }
        end = Date.now() + left * 1000; show(left);
        h = setInterval(() => { const s = Math.max(0, Math.ceil((end - Date.now()) / 1000)); show(s); if (!s) { stop(); err.textContent = 'Time is up. Take a break.' } }, 250);
      }, 'b');
      btn('Pause', stop);
      btn('Reset', () => { stop(); left = 0; err.textContent = ''; show(Math.round((+vals().m || 25) * 60)) });
      return;
    }
    let res, dl, cp;
    btn(id.includes('image') || id[0] == 'q' ? 'Create' : 'Calculate', async () => {
      err.textContent = ''; out.innerHTML = ''; pre.hidden = true;
      if (dl) dl.hidden = true;
      if (cp) cp.hidden = true;
      try {
        res = await run(vals());
        if (typeof res == 'string') { pre.textContent = res; pre.hidden = false } else { out.append(res); if (res.note) { const p = d.createElement('p'); p.textContent = res.note; out.append(p) } }
        dl.hidden = false;
        if (cp) cp.hidden = !!pre.hidden;
      } catch (e) { err.textContent = e instanceof SyntaxError ? 'Invalid JSON: ' + e.message : e.message }
    }, 'b');
    if (!/image|qr/.test(id)) {
      cp = btn('Copy', async () => { try { await navigator.clipboard.writeText(pre.textContent); cp.textContent = 'Copied' } catch (e) { err.textContent = 'Copy failed. Select the text and copy it.' } setTimeout(() => cp.textContent = 'Copy', 1500) });
      cp.hidden = true;
    }
    dl = btn('Download', () => {
      if (typeof res == 'string') return save(new Blob([res]), id + (id[0] == 'j' ? '.json' : '.txt'));
      const go = b => save(b, id + '.' + b.type.split('/')[1]); res.blob ? go(res.blob) : res.toBlob(go);
    });
    dl.hidden = true;
  }
  d.querySelectorAll('[data-tool]').forEach(mount);
  const th = $('#theme');
  th.onclick = () => { R.dataset.theme = R.dataset.theme == 'dark' ? 'light' : 'dark'; try { localStorage.theme = R.dataset.theme } catch (e) {} };
  const q = $('#q');
  if (q) q.oninput = () => { let n = 0; d.querySelectorAll('.card').forEach(c => { c.hidden = !c.textContent.toLowerCase().includes(q.value.trim().toLowerCase()); n += !c.hidden }); $('#none').hidden = !!n };
  const cf = $('#contact');
  if (cf) cf.onsubmit = e => { e.preventDefault(); location.href = `mailto:${cf.dataset.to}?subject=Toolora message&body=${encodeURIComponent(cf.msg.value)}` };
})();
