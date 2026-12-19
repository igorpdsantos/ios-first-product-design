/* Alinhamento e espaçamento: colar como o probe.js. Devolve as margens e os ritmos usados.
   Bom: poucos valores. Mais de um recuo de texto em listas ou de um respiro entre grupos pede revisão. */
(() => {
  const vis = e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden';
  const q = s => [...document.querySelectorAll(s)].filter(vis);
  const uniq = a => [...new Set(a.filter(v => v != null))].sort((m, n) => m - n);
  const x = e => Math.round(e.getBoundingClientRect().left);
  const texto = e => {
    const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) {
      if (!n.textContent.trim() || !vis(n.parentElement)) continue;
      const r = document.createRange(); r.selectNodeContents(n);
      const b = r.getClientRects()[0];
      if (b) return b;
    }
    return null;
  };
  const main = document.querySelector('main, [role=main]') || document.body;
  const blocks = [...main.children].filter(vis);
  const listas = q('ul, ol, [role=list]').map(l => ({
    lista: l.className || l.tagName.toLowerCase(),
    recuos: uniq([...l.children].filter(vis).map(i => { const b = texto(i); return b && Math.round(b.left); }))
  })).filter(l => l.recuos.length);
  const vizinhos = q('body *').filter(e => /grid|flex/.test(getComputedStyle(e).display) && !/column/.test(getComputedStyle(e).flexDirection))
    .flatMap(e => {
      const linhas = {};
      [...e.children].filter(vis).forEach(c => {
        const b = texto(c); if (!b) return;
        (linhas[Math.round(c.getBoundingClientRect().top)] ||= []).push(Math.round(b.top));
      });
      return Object.values(linhas).filter(t => t.length > 1 && Math.max(...t) - Math.min(...t) > 1 && Math.max(...t) - Math.min(...t) <= 12)
        .map(t => ({ em: e.className || e.tagName.toLowerCase(), topos: uniq(t) }));
    });
  return JSON.stringify({
    recuoTextoListas: listas,
    margemTitulos: uniq(q('h1, h2, h3').map(x)),
    margemBlocos: uniq(blocks.map(x)),
    respiro: uniq(blocks.slice(1).map((e, i) => Math.round(e.getBoundingClientRect().top - blocks[i].getBoundingClientRect().bottom))),
    textoQuaseAlinhado: vizinhos
  });
})();
