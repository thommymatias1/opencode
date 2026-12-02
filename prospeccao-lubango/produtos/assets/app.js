/* ============================================================
   Helpers partilhados — demos de produto
   Sem dependências.
   ============================================================ */

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

/* ---------- persistência local ---------- */

function store(key, fallback) {
  let data;
  try {
    data = JSON.parse(localStorage.getItem(key));
  } catch (e) {
    data = null;
  }
  if (!data || typeof data !== 'object') data = structuredClone(fallback);
  return {
    get all() { return data; },
    set(v) { data = v; save(); return data; },
    save() { try { localStorage.setItem(key, JSON.stringify(data)); } catch (e) {} },
    reset() { data = structuredClone(fallback); save(); return data; }
  };
}

/* ---------- formatação ---------- */

const fmt = {
  kz(n) {
    const v = Number(n) || 0;
    return v.toLocaleString('pt-PT', { maximumFractionDigits: 0 }) + ' Kz';
  },
  num(n, d = 0) {
    return (Number(n) || 0).toLocaleString('pt-PT', {
      minimumFractionDigits: d, maximumFractionDigits: d
    });
  },
  date(iso) {
    if (!iso) return '—';
    const d = new Date(iso + 'T00:00:00Z');
    if (isNaN(d)) return iso;
    return d.toLocaleDateString('pt-PT', { timeZone: 'UTC', day: '2-digit', month: 'short', year: 'numeric' });
  },
  short(iso) {
    if (!iso) return '—';
    const d = new Date(iso + 'T00:00:00Z');
    if (isNaN(d)) return iso;
    return d.toLocaleDateString('pt-PT', { timeZone: 'UTC', day: '2-digit', month: '2-digit' });
  },
  addDays(iso, n) {
    const d = new Date(iso + 'T00:00:00Z');
    d.setUTCDate(d.getUTCDate() + n);
    return d.toISOString().slice(0, 10);
  },
  today() {
    const d = new Date();
    return new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  }
};

/* ---------- ids ---------- */

let _seq = Date.now() % 100000;
function uid(prefix = '') {
  _seq += 1;
  return prefix + String(_seq).slice(-6);
}

function esc(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[c]));
}

/* ---------- toast ---------- */

function toast(msg, ms = 2600) {
  let wrap = $('.toast-wrap');
  if (!wrap) {
    wrap = document.createElement('div');
    wrap.className = 'toast-wrap';
    document.body.appendChild(wrap);
  }
  const t = document.createElement('div');
  t.className = 'toast';
  t.textContent = msg;
  wrap.appendChild(t);
  setTimeout(() => {
    t.style.transition = 'opacity .25s';
    t.style.opacity = '0';
    setTimeout(() => t.remove(), 260);
  }, ms);
}

/* ---------- modais ---------- */

function openModal(id) {
  const m = typeof id === 'string' ? document.getElementById(id) : id;
  if (m) m.classList.add('open');
}
function closeModal(id) {
  const m = typeof id === 'string' ? document.getElementById(id) : id;
  if (m) m.classList.remove('open');
}
document.addEventListener('click', e => {
  const t = e.target.closest('[data-close]');
  if (t) closeModal(t.getAttribute('data-close') || t.closest('.modal'));
  if (e.target.classList.contains('modal')) e.target.classList.remove('open');
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') $$('.modal.open').forEach(m => m.classList.remove('open'));
});

/* ---------- navegação de vistas ---------- */

function setupViews() {
  const links = $$('.nav a[data-view]');
  const views = $$('[data-panel]');
  function show(name) {
    views.forEach(v => {
      v.style.display = v.getAttribute('data-panel') === name ? '' : 'none';
    });
    links.forEach(a => a.classList.toggle('active', a.getAttribute('data-view') === name));
    const active = links.find(a => a.getAttribute('data-view') === name);
    if (active) {
      const title = active.getAttribute('data-title') || active.textContent.trim();
      const h = $('#page-title');
      if (h) h.textContent = title;
      const s = active.getAttribute('data-sub');
      const sub = $('#page-sub');
      if (sub && s) sub.textContent = s;
    }
    window.scrollTo({ top: 0 });
    document.dispatchEvent(new CustomEvent('viewchange', { detail: name }));
  }
  links.forEach(a => a.addEventListener('click', e => {
    e.preventDefault();
    show(a.getAttribute('data-view'));
  }));
  const first = links[0];
  if (first) show(first.getAttribute('data-view'));
  return show;
}

/* ---------- modo apresentação ---------- */

function togglePresent() {
  document.body.classList.toggle('present');
  const on = document.body.classList.contains('present');
  toast(on ? 'Modo apresentação (Esc para sair)' : 'Modo normal');
}

/* ---------- exportação ---------- */

function downloadJSON(name, obj) {
  const blob = new Blob([JSON.stringify(obj, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

function downloadCSV(name, rows, sep = ';') {
  const body = rows.map(r => r.map(c => {
    const s = String(c ?? '');
    return /[";\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
  }).join(sep)).join('\r\n');
  const blob = new Blob(['\uFEFF' + body], { type: 'text/csv;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

/* ---------- código visual (não é QR real — é um código de lote) ---------- */

function lotCodeSVG(code, size = 96) {
  let h = 2166136261;
  for (let i = 0; i < code.length; i++) {
    h ^= code.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  const n = 11, cell = size / n, cells = [];
  let x = h >>> 0;
  for (let r = 0; r < n; r++) {
    for (let c = 0; c < n; c++) {
      x ^= x << 13; x ^= x >>> 17; x ^= x << 5; x >>>= 0;
      if (x % 100 < 45) cells.push(`<rect x="${c * cell}" y="${r * cell}" width="${cell}" height="${cell}"/>`);
    }
  }
  // marcadores de canto, para parecer um código legível
  const m = cell * 3;
  const finder = (px, py) => `<rect x="${px}" y="${py}" width="${m}" height="${m}" fill="none" stroke="#000" stroke-width="${cell}"/>`;
  return `<svg width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Código de lote ${esc(code)}">
    <rect width="${size}" height="${size}" fill="#fff"/>
    <g fill="#111">${cells.join('')}</g>
    ${finder(0, 0)}${finder(size - m, 0)}${finder(0, size - m)}
  </svg>`;
}

/* ---------- data de hoje legível ---------- */

function todayLong() {
  return new Date().toLocaleDateString('pt-PT', {
    weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'
  });
}
