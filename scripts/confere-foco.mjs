// Confere o contorno que o navegador desenha ao navegar por Tab. Roda depois do build.
import { chromium } from 'playwright';
import { abrirSiteMontado } from './site-montado.mjs';
import { dois, paletas } from './cores-temas.mjs';

const TELAS = [
  { nome: 'celular', viewport: { width: 320, height: 700 }, hasTouch: true, isMobile: true },
  { nome: 'desktop', viewport: { width: 1440, height: 900 } },
];
const MINIMO = 3;
const detalhe = process.argv.includes('--detalhes');
const { paginas, servidor, origem } = await abrirSiteMontado(process.env.DIST_FOCO);
const fila = TELAS.flatMap(({ nome, ...opcoes }) => paginas.map((rota) => ({ rota, nome, opcoes })));
const falhas = new Set();
const pioresTemas = new Map();
const pioresAlvos = new Map();
let total = 0;
let semFundoSolido = 0;
let semPontoNaTela = 0;

// Executa dentro da página, com o foco posto pelo teclado do navegador.
function medir({ recemVisitados }) {
  const alvo = document.activeElement;
  const raiz = document.documentElement;
  if (!alvo || alvo === document.body || alvo === raiz) return { fim: true };
  if (recemVisitados || !window.__focosVisitados) window.__focosVisitados = new WeakSet();
  if (window.__focosVisitados.has(alvo)) return { fim: true };
  window.__focosVisitados.add(alvo);

  // Nesses controles, o contorno é desenhado na peça visível.
  const indicador = alvo.querySelector('.credito-foto-tag')
    ?? (alvo.matches('.fita input') ? alvo.nextElementSibling : alvo);
  const nome = [alvo.tagName.toLowerCase(), ...[...alvo.classList].filter(c => !c.startsWith('astro-')).slice(0, 2)].join('.');
  const rotulo = (alvo.getAttribute('aria-label') || alvo.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 56);
  const resultado = { nome: `${nome}${rotulo ? ' “' + rotulo + '”' : ''}`, medidas: [] };
  const estilo = getComputedStyle(indicador);
  const espessura = parseFloat(estilo.outlineWidth);
  if (!alvo.matches(':focus-visible') || !espessura || estilo.outlineStyle === 'none') {
    return { ...resultado, semContorno: true };
  }

  const pais = [];
  let opacidade = 1;
  let matriz = new DOMMatrix();
  for (let e = indicador; e; e = e.parentElement) {
    const s = getComputedStyle(e);
    opacidade *= Number(s.opacity);
    if (s.transform !== 'none') matriz = new DOMMatrix(s.transform).multiply(matriz);
    if (s.rotate.endsWith('deg')) matriz = new DOMMatrix().rotate(parseFloat(s.rotate)).multiply(matriz);
    if (e !== indicador && (s.overflowX !== 'visible' || s.overflowY !== 'visible')) {
      pais.push({ r: e.getBoundingClientRect(), x: s.overflowX !== 'visible', y: s.overflowY !== 'visible' });
    }
  }

  // Amostra no centro do traço dos quatro lados de cada caixa, incluindo links que quebram linha.
  // O sinal do offset distingue um contorno interno de um contorno sobre o fundo em volta.
  const d = parseFloat(estilo.outlineOffset) + espessura / 2;
  const pontos = [...indicador.getClientRects()].flatMap(r => {
    if (!r.width || !r.height) return [];
    const cx = (r.left + r.right) / 2, cy = (r.top + r.bottom) / 2;
    // Desfaz a caixa envolvente nas peças inclinadas e volta a projetar o meio dos lados.
    const { a, b, c, d: escalaY } = matriz;
    const [aa, ab, ac, ad] = [a, b, c, escalaY].map(Math.abs);
    const det = aa * ad - ab * ac;
    const w = Math.abs(det) > 0.001 ? (ad * r.width - ac * r.height) / det : indicador.offsetWidth;
    const h = Math.abs(det) > 0.001 ? (aa * r.height - ab * r.width) / det : indicador.offsetHeight;
    return [[-w / 2 - d, 0], [w / 2 + d, 0], [0, -h / 2 - d], [0, h / 2 + d]]
      .map(([x, y]) => [cx + a * x + c * y, cy + b * x + escalaY * y]);
  }).filter(([x, y]) => x >= 0 && x < innerWidth && y >= 0 && y < innerHeight
    && pais.every(p => (!p.x || (x >= p.r.left && x < p.r.right)) && (!p.y || (y >= p.r.top && y < p.r.bottom))));
  const camadas = pontos.map(([x, y]) => document.elementsFromPoint(x, y));
  if (opacidade === 0) return { ...resultado, semContorno: true };
  if (!camadas.length) return { ...resultado, semPonto: true };

  const pixel = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  const cache = new Map();
  const rgba = (cor) => {
    if (!cache.has(cor)) {
      pixel.clearRect(0, 0, 1, 1);
      pixel.fillStyle = cor;
      pixel.fillRect(0, 0, 1, 1);
      const [r, g, b, a] = pixel.getImageData(0, 0, 1, 1).data;
      cache.set(cor, [r, g, b, a / 255]);
    }
    return cache.get(cor);
  };
  const sobre = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1);
  const linear = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
  const luz = (cor) => 0.2126 * linear(cor[0]) + 0.7152 * linear(cor[1]) + 0.0722 * linear(cor[2]);
  const fundos = (estilos) => camadas.flatMap(pilha => {
    const transparentes = [];
    for (const e of pilha) {
      const s = estilos.get(e);
      if (s.opacity === '0') continue;
      if (e.matches('img, video, canvas') || s.backgroundImage !== 'none') return [];
      const cor = rgba(s.backgroundColor);
      const alpha = cor[3] * Number(s.opacity);
      if (alpha === 1) return [transparentes.reduceRight((fundo, camada) => sobre(camada, fundo), cor)];
      if (alpha > 0) transparentes.push([...cor.slice(0, 3), alpha]);
    }
    return [];
  });
  const elementos = new Set(camadas.flat());

  const vars = ['--fundo', '--texto', '--destaque'];
  const lerRaiz = () => vars.map(v => raiz.style.getPropertyValue(v)).join('|');
  const aplicar = (tema) => {
    const cores = tema.split('|');
    vars.forEach((v, i) => raiz.style.setProperty(v, cores[i]));
    window.__derivadas(...cores);
  };
  const inicial = lerRaiz();
  const fixos = [...document.querySelectorAll('[data-tema]')].flatMap(e => (e.dataset.temaLista ?? e.dataset.tema).split(';'));
  const trecho = alvo.closest('[data-tema]');
  const sorteio = window.__sorteio ?? [];
  const temas = trecho
    ? trecho.dataset.temaLista?.split(';') ?? (trecho.dataset.tema === 'sorteio' ? sorteio : [trecho.dataset.tema])
    : [...sorteio, ...fixos];
  const validar = (lista) => [...new Set(lista)].filter(t => /^#[\da-f]+\|#[\da-f]+\|#[\da-f]+$/i.test(t));
  // O palco do Camarim tem fundo opaco e substitui todas as cores do tema da página.
  const raizTemas = alvo.closest('#amostras-das-pecas, [data-palco]') ? [inicial] : validar(temas);
  if (!raizTemas.length) raizTemas.push(inicial);

  const cartaz = alvo.closest('.cartaz[data-cores]');
  const amostras = alvo.closest('#amostras-das-pecas');
  const prova = alvo.closest('[data-palco]');
  const local = cartaz ?? amostras ?? prova;
  const antes = local?.style.cssText;
  const opcoes = cartaz ? validar(cartaz.dataset.cores.split(';')).map(tema => ({
    tema, estilo: Object.fromEntries(tema.split('|').map((cor, i) => [['--f', '--t', '--d'][i], cor])),
  })) : amostras ? [...document.querySelectorAll('[data-tema-pecas] option')].map(opcao => {
    const estilo = Object.fromEntries(opcao.value.split(';').map(v => v.split(':')));
    const tema = vars.map(v => estilo['--amostra-' + v.slice(2)]).join('|');
    return { tema, estilo };
  }) : prova ? [...document.querySelectorAll('.fita input[data-cores]')].map(({ dataset }) => {
    const cores = JSON.parse(dataset.cores);
    const estilo = Object.fromEntries(Object.entries(cores).map(([v, cor]) => ['--' + v, cor]));
    return { tema: vars.map(v => estilo[v]).join('|'), estilo };
  }) : [{ tema: '', estilo: {} }];

  // O Safari recebe um retoque de um quadro no fundo do html. Congela a passagem entre temas
  // pelo fundo assentado, que vem de --fundo como no resto da visita.
  const retoque = raiz.style.backgroundColor;
  raiz.style.removeProperty('background-color');
  for (const tema of raizTemas) {
    aplicar(tema);
    for (const opcao of opcoes) {
      if (local) for (const [v, cor] of Object.entries(opcao.estilo)) local.style.setProperty(v, cor);
      const estilos = new Map([...elementos].map(e => [e, getComputedStyle(e)]));
      const cor = rgba(estilo.outlineColor);
      const razoes = fundos(estilos).map(fundo => {
        const a = luz(sobre([...cor.slice(0, 3), cor[3] * opacidade], fundo)), b = luz(fundo);
        return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
      });
      if (razoes.length) {
        const menor = Math.min(...razoes);
        resultado.medidas.push({ tema, local: opcao.tema, razao: menor });
      }
    }
  }
  if (local) local.style.cssText = antes;
  aplicar(inicial);
  raiz.style.backgroundColor = retoque;
  return resultado;
}

function anotar(medida, contexto) {
  total++;
  const onde = `${contexto} · ${medida.nome}`;
  if (medida.semContorno) falhas.add(`${onde}: sem contorno de foco visível.`);
  if (medida.semPonto) semPontoNaTela++;
  if (!medida.medidas.length && !medida.semContorno && !medida.semPonto) semFundoSolido++;
  for (const { tema, local, razao } of medida.medidas) {
    const cores = `${tema}${local ? ' / tema local ' + local : ''}`;
    const descricao = `${onde}, ${dois(razao)}:1 com ${cores}`;
    if (razao < MINIMO) falhas.add(descricao);
    const chave = (local || tema).toLowerCase();
    if (razao < (pioresTemas.get(chave)?.razao ?? Infinity)) pioresTemas.set(chave, { razao, descricao });
    if (razao < (pioresAlvos.get(onde)?.razao ?? Infinity)) pioresAlvos.set(onde, { razao, descricao });
  }
}

async function percorrer(pg, contexto) {
  for (let passo = 0; passo < 2000; passo++) {
    await pg.keyboard.press('Tab');
    const resultado = await pg.evaluate(medir, { recemVisitados: passo === 0 });
    if (resultado.fim) return passo;
    anotar(resultado, contexto);
  }
  throw new Error('O percurso por Tab passou de 2.000 passos.');
}

const navegador = await chromium.launch();
try {
  async function trabalhar() {
    for (let item = fila.shift(); item; item = fila.shift()) {
      const { nome, rota, opcoes } = item;
      const contexto = `${rota} (${nome})`;
      const ctx = await navegador.newContext({ ...opcoes, reducedMotion: 'reduce' });
      const pg = await ctx.newPage();
      try {
        await pg.goto(origem + rota, { waitUntil: 'load' });
        await pg.evaluate(() => document.fonts.ready);
        await pg.addStyleTag({ content: '*, *::before, *::after { transition: none !important; }' });
        if (rota === '/camarim/site') await pg.locator('details.paleta').evaluateAll(es => es.forEach(e => { e.open = true; }));
        if (!await percorrer(pg, contexto)) throw new Error('Nenhum elemento recebeu foco por Tab.');
        const abre = pg.locator('.menu-abre');
        if (await abre.isVisible()) {
          await abre.focus();
          await pg.keyboard.press('Enter');
          if (!await pg.locator('#menu-celular').isVisible()) throw new Error('O menu móvel não abriu.');
          if (!await percorrer(pg, contexto + ', menu aberto')) throw new Error('Nenhum elemento do menu recebeu foco.');
          await pg.keyboard.press('Escape');
        }
      } catch (e) {
        falhas.add(`${contexto}: ${e.message}`);
      } finally {
        await ctx.close();
      }
    }
  }
  await Promise.all(Array.from({ length: 4 }, trabalhar));
} finally {
  await navegador.close();
  servidor.close();
}

for (const { id, temas } of paletas) {
  const resultados = temas.map(({ nome, fundo, texto, destaque }) => ({
    nome, ...pioresTemas.get([fundo, texto, destaque].join('|').toLowerCase()),
  }));
  const medidas = resultados.filter(m => m.razao !== undefined);
  const menor = Math.min(...medidas.map(m => m.razao));
  console.log(`${id}: ${medidas.length}/${temas.length} temas medidos${medidas.length ? ', menor razão ' + dois(menor) + ':1' : ''}.`);
  if (medidas.length !== temas.length) {
    falhas.add(`${id}: faltou fundo sólido para medir ${resultados.filter(m => m.razao === undefined).map(m => m.nome).join(', ')}.`);
  }
  if (detalhe) for (const m of resultados) console.log(`  ${m.nome}: ${m.razao === undefined ? 'sem medida' : dois(m.razao) + ':1'}`);
}
if (detalhe) for (const { descricao } of [...pioresAlvos.values()].sort((a, b) => a.descricao.localeCompare(b.descricao))) console.log(descricao);
console.log(`Foco: ${paginas.length} páginas, ${TELAS.length} telas, ${total} paradas de Tab. ${semFundoSolido} sem fundo sólido e ${semPontoNaTela} sem amostra do contorno na tela.`);
if (falhas.size) {
  console.error(`Falhas na conferência de foco (${falhas.size}):`);
  for (const falha of [...falhas].sort()) console.error('  ' + falha);
  process.exitCode = 1;
} else {
  console.log('Contraste do foco em ordem: todas as razões medidas chegam a 3:1.');
}
