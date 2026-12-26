const $ = s => document.querySelector(s);
const LEIS = window.LEIS, saida = $('#saida'), painel = $('#painel');
let modo = 'classica', refazer = null, pedido = 0;

function el(tag, cls, ...filhos) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  filhos.flat().forEach(f => f != null && e.append(f));   // texto entra sempre como texto, nunca como HTML
  return e;
}
const pct = v => (v * 100).toLocaleString('pt-BR', { maximumFractionDigits: 1 }) + '%';
const nomeArt = a => `${LEIS[a.lei].icone} ${a.lei === 'INQ' ? 'Lei do Inquilinato' : a.lei}, art. ${a.artigo}`;
const plural = (n, s, p) => `${n} ${n === 1 ? s : p}`;

/* abas */
const abas = [...document.querySelectorAll('[role=tab]')];
function trocar(m, foco) {
  if (m === modo) return;
  modo = m; painel.dataset.modo = m; painel.setAttribute('aria-labelledby', 'aba-' + m);
  abas.forEach(b => { const s = b.dataset.modo === m; b.setAttribute('aria-selected', s); b.tabIndex = s ? 0 : -1; if (s && foco) b.focus(); });
  history.replaceState(null, '', '#' + m);
  if (refazer) refazer(false);
}
abas.forEach(b => {
  b.onclick = () => trocar(b.dataset.modo);
  b.onkeydown = e => { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') trocar(modo === 'classica' ? 'quantica' : 'classica', true); };
});

/* pix */
const janela = $('#janela-pix');
$('#abrir-pix').onclick = () => janela.showModal();
$('#fechar-pix').onclick = () => janela.close();
janela.onclick = e => { if (e.target === janela) janela.close(); };
$('#copiar-pix').onclick = async e => {
  const t = $('#codigo-pix');
  try { await navigator.clipboard.writeText(t.value); } catch { t.select(); document.execCommand('copy'); }
  e.target.textContent = '✅ Código copiado'; setTimeout(() => e.target.textContent = '📋 Copiar código', 2500);
};

/* formulários */
const pdf = $('#pdf'), solta = $('#solta');
const mostrarNome = () => $('#nome-pdf').textContent = pdf.files[0] ? '📄 ' + pdf.files[0].name : 'Clique para escolher o PDF ou arraste até aqui';
pdf.onchange = () => { mostrarNome(); if (pdf.files[0]) $('#contrato').value = ''; };
['dragover', 'dragleave', 'drop'].forEach(n => solta.addEventListener(n, e => { e.preventDefault(); solta.classList.toggle('sobre', n === 'dragover'); }));
solta.addEventListener('drop', e => { if (e.dataTransfer.files[0]) { pdf.files = e.dataTransfer.files; pdf.onchange(); } });
$('#contrato').oninput = () => { if (pdf.value) { pdf.value = ''; mostrarNome(); } };
document.querySelectorAll('#f-consulta .sugestoes button').forEach(b => b.onclick = () => { $('#pergunta').value = b.textContent; $('#f-consulta').requestSubmit(); });
document.querySelectorAll('[data-ex]').forEach(b => b.onclick = async () => {
  const r = await fetch('/api/exemplo/' + b.dataset.ex); const d = await r.json();
  pdf.value = ''; mostrarNome(); $('#contrato').value = d.texto; $('#tipo').value = 'auto'; $('#f-analise').requestSubmit();
});

async function enviar(url, corpo, desenhar, rolar) {
  const n = ++pedido, bts = document.querySelectorAll('form .bt');
  bts.forEach(b => b.disabled = true);
  try {
    const r = await fetch(url, corpo);
    const d = await r.json().catch(() => ({ erro: 'O servidor não respondeu como esperado. Tente de novo.' }));
    if (n !== pedido) return;
    saida.replaceChildren(...(r.ok ? desenhar(d) : [el('p', 'erro', '⚠️ ' + d.erro)]));
  } catch {
    if (n === pedido) saida.replaceChildren(el('p', 'erro', '⚠️ Sem conexão com o servidor. Tente de novo.'));
  } finally {
    if (n === pedido) bts.forEach(b => b.disabled = false);
  }
  if (rolar && n === pedido) { saida.focus({ preventScroll: true }); saida.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }
}
$('#f-consulta').onsubmit = e => {
  e.preventDefault();
  const texto = $('#pergunta').value, tipo = $('#tipo').value;
  refazer = rolar => enviar('/api/consultar', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ texto, tipo, modo }) }, desenharConsulta, rolar);
  refazer(true);
};
$('#f-analise').onsubmit = e => {
  e.preventDefault();
  const arq = pdf.files[0], texto = $('#contrato').value, tipo = $('#tipo').value;
  refazer = rolar => { const f = new FormData(); if (arq) f.append('pdf', arq); else f.append('texto', texto); f.append('tipo', tipo); f.append('modo', modo);
    enviar('/api/analisar', { method: 'POST', body: f }, desenharAnalise, rolar); };
  refazer(true);
};

/* resultados */
const SELO = { alta: '⛔ Indício de desacordo', media: '⚠️ Ponto de atenção', info: 'ℹ️ Observação' };
function artigo(a) {
  const d = el('details', '', el('summary', '', `${nomeArt(a)}: ${a.titulo}`));
  if (a.resumo) d.append(el('p', '', 'Resumo: ' + a.resumo));
  if (a.literal) d.append(el('p', 'literal', a.literal));
  d.append(el('p', '', link(a.lei)));
  return d;
}
function link(lei) { const a = el('a', '', 'Abrir a lei no Planalto'); a.href = LEIS[lei].url; a.target = '_blank'; a.rel = 'noopener'; return a; }
function achado(a, contrato) {
  const x = el('article', 'achado', el('div', 'selo ' + a.nivel, SELO[a.nivel] + (contrato ? ' · ' + a.clausula : '')), el('h3', '', a.titulo));
  if (a.trecho && contrato) x.append(el('blockquote', '', a.trecho));
  x.append(el('p', '', a.motivo), el('p', '', el('strong', '', '✏️ Sugestão: '), a.ajuste), ...a.refs.map(artigo));
  if (a.proximos?.length) x.append(el('p', 'meta', '⚛️ Mais próximos no teste SWAP: ' + a.proximos.map(p => `${p.lei === 'INQ' ? 'Inquilinato' : p.lei} art. ${p.artigo} (${pct(p.pontos)})`).join(' e ')));
  return x;
}
function barra(rot, v, max, cls, txt) {
  const i = el('i', cls || ''); i.style.width = Math.max(0, v / max * 100) + '%';
  return el('div', 'barra', el('span', '', rot), el('div', '', i), el('b', '', txt || pct(v)));
}
function grover(g, oque) {
  return el('section', 'bloco', el('h2', '', '⚛️ Busca de Grover'),
    el('p', '', `${plural(g.marcados, oque[0], oque[1])} entre ${g.estados} estados (${g.qubits} qubits), com ${plural(g.iteracoes, 'iteração', 'iterações')}. O gráfico mostra a chance de uma medição encontrar um item marcado.`),
    barra('Antes', g.antes, 1, 'claro'), barra('Depois', g.depois, 1));
}
function desenharConsulta(d) {
  const a = d.analise, r = [], q = d.modo === 'quantica';
  const p = el('section', 'parecer ' + (a.achados.length ? a.veredito : ''));
  const tit = !a.achados.length ? '📖 Artigos sobre o assunto' : a.veredito === 'desacordo' ? '⛔ Há conflito com a lei' : a.veredito === 'atencao' ? '⚠️ Exige atenção' : 'ℹ️ Observação';
  p.append(el('h2', '', tit), el('p', '', a.achados.length ? 'A situação descrita corresponde a uma ou mais regras de verificação. Veja o motivo e os artigos abaixo.'
    : d.artigos.length ? 'Nenhuma regra automática corresponde ao texto. Isso não significa que a prática seja permitida. Leia os artigos mais próximos abaixo.'
    : 'Não encontrei artigos próximos. Tente usar outras palavras ou escolha o tipo de contrato.'),
    el('p', 'meta', `${a.tipo_info.icone} ${a.tipo_info.nome}. ${a.tipo_info.nota}`));
  r.push(p);
  if (a.achados.length) r.push(el('section', 'bloco', el('h2', '', '⚖️ O que diz a lei'), a.achados.map(x => achado(x, false))));
  if (d.artigos.length) {
    const max = Math.max(...d.artigos.map(x => x.pontos));
    r.push(el('section', 'bloco', el('h2', '', q ? '📊 Artigos por fidelidade quântica' : '📊 Artigos por similaridade'),
      el('p', 'meta', q ? `Estimativa do teste SWAP com ${d.medicoes.toLocaleString('pt-BR')} medições simuladas por artigo.` : 'Similaridade do cosseno entre a consulta e cada artigo.'),
      d.artigos.map(x => barra(`${nomeArt(x)}`, x.pontos, max)), d.artigos.map(artigo)));
    if (q) {
      const iguais = d.artigos.filter(x => d.comparar.includes(x.id)).length;
      if (d.grover) r.push(grover(d.grover, ['artigo marcado', 'artigos marcados']));
      r.push(el('p', 'meta', `Comparação: ${iguais} de ${d.artigos.length} artigos também aparecem na busca clássica.`));
    }
  }
  return r;
}
const STATUS = { desacordo: '⛔ Indícios de desacordo', atencao: '⚠️ Pontos de atenção', sem_indicios: '✅ Nenhum indício encontrado', nao_aplica: 'Não se aplica a este contrato' };
function desenharAnalise(d) {
  const a = d.analise, t = a.totais, r = [];
  const tit = { desacordo: '⛔ Há indícios de desacordo com a lei', atencao: '⚠️ Há pontos de atenção', sem_indicios: '✅ Nenhum indício de desacordo encontrado' }[a.veredito];
  const imp = el('button', 'bt claro', '🖨️ Imprimir ou salvar em PDF'); imp.onclick = () => { document.querySelectorAll('#saida details').forEach(x => x.open = true); print(); };
  r.push(el('section', 'parecer ' + a.veredito, el('h2', '', tit),
    el('p', '', `${plural(t.alta, 'indício de desacordo', 'indícios de desacordo')} e ${plural(t.media, 'ponto de atenção', 'pontos de atenção')} em ${plural(t.clausulas, 'trecho', 'trechos')}.`
      + (a.veredito === 'sem_indicios' ? ' Isso não garante que o contrato esteja totalmente regular.' : '')),
    el('p', 'meta', `${a.tipo_info.icone} ${a.tipo_info.nome}. ${a.tipo_info.nota}`),
    el('p', 'meta', `📄 ${d.nome}` + (d.paginas ? `, ${plural(d.paginas, 'página', 'páginas')}` : '') + (d.ocr ? '. Texto obtido por OCR, confira os trechos com o original.' : '')), el('p', '', imp)));
  r.push(el('section', 'leis', Object.entries(a.leis).map(([k, l]) => el('div', 'lei ' + l.status, el('h3', '', `${LEIS[k].icone} ${LEIS[k].nome}`), el('strong', '', STATUS[l.status]),
    l.aplica && (l.alta || l.media) ? el('small', '', [l.alta && plural(l.alta, 'indício', 'indícios'), l.media && plural(l.media, 'ponto de atenção', 'pontos de atenção')].filter(Boolean).join(' e ')) : null))));
  r.push(el('section', 'bloco', el('h2', '', '🗺️ Mapa das cláusulas'), el('ul', 'mapa', a.clausulas.map(c => el('li', c.nivel, { alta: '⛔ ', media: '⚠️ ', info: 'ℹ️ ', ok: '' }[c.nivel] + c.rotulo)))));
  if (d.grover) r.push(grover(d.grover, ['cláusula marcada', 'cláusulas marcadas']));
  if (a.achados.length) r.push(el('section', 'bloco', el('h2', '', '⚖️ O que foi encontrado'), a.achados.map(x => achado(x, true))));
  return r;
}
if (location.hash === '#quantica') trocar('quantica');
