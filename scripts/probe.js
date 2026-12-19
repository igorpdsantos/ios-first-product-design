/* Sonda de interface: mede a página renderizada. Sem dependências, só lê o DOM.
   Uso: colar o arquivo inteiro em javascript_tool, DevTools ou page.evaluate().
   O valor final é um JSON. Repetir em 320/390/768/1440 e em claro e escuro. */
(() => {
  const B = 'BLOQUEIA', A = 'AVISO';
  const found = [], notMeasured = new Set(['foco por teclado (usar Tab real)', 'leitor de tela', 'estados hover/erro/loading não abertos']);
  const vw = document.documentElement.clientWidth, mobile = vw <= 600;
  const sel = e => {
    let s = e.tagName.toLowerCase();
    if (e.id) return s + '#' + e.id;
    if (typeof e.className === 'string' && e.className.trim()) s += '.' + e.className.trim().split(/\s+/).slice(0, 2).join('.');
    const t = (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 30);
    return t ? `${s} "${t}"` : s;
  };
  const add = (id, level, e, detail) => found.push({ id, level, where: e ? sel(e) : 'documento', detail });

  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', { willReadFrequently: true });
  const rgba = c => { cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0, 0, 1, 1); const d = cx.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255]; };
  const over = (top, under) => [0, 1, 2].map(i => top[i] * top[3] + under[i] * (1 - top[3])).concat(1);
  const lum = c => { const [r, g, b] = c.slice(0, 3).map(v => (v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const ratio = (a, b) => { const [h, l] = [lum(a), lum(b)].sort((x, y) => y - x); return (h + 0.05) / (l + 0.05); };
  const backdrop = e => {
    const layers = [];
    for (let n = e; n; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage !== 'none') return null;
      const c = rgba(s.backgroundColor);
      if (c[3] > 0) layers.push(c);
      if (c[3] >= 0.999) break;
    }
    return layers.reverse().reduce((u, t) => over(t, u), [255, 255, 255, 1]);
  };
  const opacity = e => { let o = 1; for (let n = e; n; n = n.parentElement) o *= +getComputedStyle(n).opacity; return o; };
  const srOnly = (r, s) => (r.width <= 1 && r.height <= 1) || s.clipPath === 'inset(50%)' || s.clip === 'rect(0px, 0px, 0px, 0px)';
  const scrollable = e => { for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) if (getComputedStyle(n).overflowX !== 'visible') return true; return false; };
  const disabled = e => e.closest('[disabled],[aria-disabled="true"],[inert]');

  const all = [...document.body.querySelectorAll('*')].filter(e => !/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE|BR)$/.test(e.tagName) && !e.closest('svg *'));
  const seenPairs = new Set(), sizes = new Set(), weights = new Set(), families = new Set();
  let textChars = 0, hiddenChars = 0;

  if (document.documentElement.scrollWidth > vw + 1) {
    const worst = all.filter(e => e.getBoundingClientRect().right > vw + 1 && !scrollable(e)).slice(0, 3);
    add('overflow-x', B, worst[0], `página com ${document.documentElement.scrollWidth}px em tela de ${vw}px; ${worst.map(sel).join(' | ')}`);
  }

  for (const e of all) {
    const own = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (!own) continue;
    const s = getComputedStyle(e), r = e.getBoundingClientRect();
    if (s.display === 'none' || srOnly(r, s)) continue;
    textChars += own.length;
    if (s.visibility === 'hidden' || opacity(e) < 0.05) { hiddenChars += own.length; continue; }
    if (!r.width || !r.height) continue;
    const px = parseFloat(s.fontSize), weight = +s.fontWeight || 400;
    sizes.add(Math.round(px)); weights.add(weight); families.add(s.fontFamily.split(',')[0].replace(/["']/g, '').trim());
    if (!/\p{L}|\p{N}/u.test(own)) continue;
    if (px < 11) add('tiny-text', B, e, `${px}px`);
    else if (px < 12 && own.length > 40) add('tiny-text', B, e, `corpo em ${px}px`);
    else if (mobile && px < 16 && own.length > 120) add('small-body', A, e, `texto corrido em ${px}px`);
    const lh = parseFloat(s.lineHeight), lines = lh ? Math.round(r.height / lh) : 1;
    if (own.length > 80 && lh && lines > 1 && lh / px < 1.3) add('tight-leading', A, e, `entrelinha ${(lh / px).toFixed(2)}`);
    if (lines > 1 && own.length / lines > 90) add('long-line', A, e, `~${Math.round(own.length / lines)} caracteres por linha`);
    if (s.overflow === 'hidden' && s.textOverflow !== 'ellipsis' && s.webkitLineClamp === 'none' && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1)) add('clipped-text', A, e, 'texto cortado');
    if (disabled(e)) continue;
    const bg = backdrop(e);
    if (!bg || s.webkitTextFillColor === 'rgba(0, 0, 0, 0)') { notMeasured.add('contraste sobre imagem ou gradiente: ' + sel(e)); continue; }
    const fg = rgba(s.color); fg[3] *= opacity(e);
    const cr = ratio(over(fg, bg), bg), min = px >= 24 || (px >= 18.66 && weight >= 700) ? 3 : 4.5;
    const key = s.color + bg.join() + min;
    if (cr < min && !seenPairs.has(key)) { seenPairs.add(key); add('contrast', B, e, `${(Math.floor(cr * 100) / 100).toFixed(2)}:1, mínimo ${min}:1`); }
  }
  if (textChars >= 150 && hiddenChars / textChars > 0.3) add('hidden-content', B, null, `${Math.round(100 * hiddenChars / textChars)}% do texto invisível após carregar (ou há abas/menus fechados)`);

  const Q = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=tab],[role=switch],[role=checkbox],[role=menuitem],[tabindex]:not([tabindex="-1"])';
  const targets = [...document.querySelectorAll(Q)].filter(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width && s.visibility !== 'hidden' && !srOnly(r, s) && !disabled(e); });
  const box = e => { const l = /^(checkbox|radio)$/.test(e.type) && e.labels && e.labels[0]; return (l || e).getBoundingClientRect(); };
  for (const e of targets) {
    const r = box(e), s = getComputedStyle(e);
    const inline = e.tagName === 'A' && s.display === 'inline' && e.parentElement.textContent.trim().length > e.textContent.trim().length;
    if (!inline) {
      if (r.width < 24 || r.height < 24) {
        const x = r.left + r.width / 2, y = r.top + r.height / 2;
        const crowded = targets.some(o => { if (o === e || o.contains(e) || e.contains(o)) return false; const q = box(o); return Math.hypot(x - Math.max(q.left, Math.min(x, q.right)), y - Math.max(q.top, Math.min(y, q.bottom))) < 12; });
        add('target-24', crowded ? B : A, e, `${Math.round(r.width)}x${Math.round(r.height)}${crowded ? ', colado em outro alvo' : ', salvo pelo espaçamento'}`);
      } else if (mobile && (r.height < 43.5 || r.width < 43.5)) add('target-44', A, e, `${Math.round(r.width)}x${Math.round(r.height)}`);
    }
    const name = (e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.innerText || e.getAttribute('title') || (e.labels && e.labels[0] && e.labels[0].innerText) || (/^(submit|button)$/.test(e.type) && e.value) || (e.querySelector('img[alt]:not([alt=""]),svg title') && 'ok') || '').trim();
    if (!name) add('no-name', B, e, 'controle sem nome acessível');
    if (mobile && /^(INPUT|SELECT|TEXTAREA)$/.test(e.tagName) && !/^(checkbox|radio|range|submit|button|file|color)$/.test(e.type) && parseFloat(s.fontSize) < 16) add('ios-zoom', B, e, `campo em ${s.fontSize}: iOS dá zoom`);
  }

  for (const img of document.images) {
    if (img.complete && !img.naturalWidth && img.getAttribute('src')) add('broken-img', B, img, img.getAttribute('src').slice(0, 80));
    if (!img.hasAttribute('alt')) add('img-alt', B, img, 'sem atributo alt');
    if (!(img.getAttribute('width') && img.getAttribute('height')) && getComputedStyle(img).aspectRatio === 'auto' && getComputedStyle(img).position !== 'absolute') add('img-size', A, img, 'sem dimensão reservada (salto de layout)');
  }
  let last = 0;
  for (const h of document.querySelectorAll('h1,h2,h3,h4,h5,h6')) {
    if (h.closest('footer')) continue;
    const n = +h.tagName[1];
    if (last && n > last + 1) add('heading-skip', A, h, `h${last} para h${n}`);
    last = n;
  }
  const isCard = e => { const s = getComputedStyle(e); return parseFloat(s.borderTopLeftRadius) >= 8 && (s.boxShadow !== 'none' || parseFloat(s.borderTopWidth) > 0) && e.offsetWidth > 120 && e.offsetHeight > 80 && !/^(BUTTON|INPUT|TEXTAREA|SELECT)$/.test(e.tagName); };
  for (const e of all.filter(isCard)) if (all.some(o => o !== e && o.contains(e) && isCard(o))) add('nested-card', A, e, 'card dentro de card');
  if (families.size > 2) add('font-families', A, null, [...families].join(', '));
  if (weights.size > 3) add('font-weights', A, null, [...weights].sort().join(', '));
  if (sizes.size > 6) add('font-sizes', A, null, [...sizes].sort((a, b) => a - b).join(', ') + ' px');

  const count = {}, findings = found.filter(f => (count[f.id] = (count[f.id] || 0) + 1) <= 8);
  return JSON.stringify({ url: location.pathname, width: vw, dark: matchMedia('(prefers-color-scheme: dark)').matches,
    blocking: found.filter(f => f.level === B).length, warnings: found.filter(f => f.level === A).length, counts: count,
    findings, notMeasured: [...notMeasured].slice(0, 12) });
})()
