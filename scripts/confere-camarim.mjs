// A página é um catálogo público pelo endereço direto, com exemplos inventados.
import { closeSync, existsSync, openSync, readdirSync, readFileSync, readSync } from 'node:fs';
import { relative, join } from 'node:path';
import { confereTabelas } from './confere-camarim-tabelas.mjs';
import { temas } from './cores-temas.mjs';

const dist = 'dist';
const problemas = [];
const ler = (arquivo) => readFileSync(arquivo, 'utf8');
const listarHtml = (pasta) => readdirSync(pasta, { withFileTypes: true }).flatMap((item) => {
  const arquivo = join(pasta, item.name);
  if (item.isDirectory()) return listarHtml(arquivo);
  return item.name.endsWith('.html') ? [arquivo] : [];
});
const rota = (nome) => '/' + relative(dist, nome).replace(/(?:^|\/)index\.html$/, '').replace(/\.html$/, '');
const endereco = (href, base = '/') => {
  try { return new URL(href, 'https://festaabsurda.com' + base); }
  catch { return null; }
};
const noCamarim = (href, base) => {
  const url = endereco(href, base);
  return url && /(^|\.)festaabsurda\.com$/.test(url.hostname)
    && /^\/camarim(?:[/.]|$)/.test(decodeURIComponent(url.pathname));
};
const atributo = (tag, nome) => tag.match(new RegExp(`\\s${nome}=(?:"([^"]*)"|'([^']*)'|([^\\s>]+))`, 'i'))?.slice(1).find((valor) => valor !== undefined);
const normaliza = (texto) => texto.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
const escapaRegExp = (texto) => texto.replace(/[.*+?^$(){}|[\]\\]/g, '\\$&');
const entidades = (texto) => texto.replace(/&(?:#(x[\da-f]+|\d+)|(nbsp|amp|quot|apos|lt|gt|dollar));/gi, (_, numero, nome) => {
  if (numero) {
    const codigo = numero[0].toLowerCase() === 'x' ? parseInt(numero.slice(1), 16) : Number(numero);
    return codigo <= 0x10ffff ? String.fromCodePoint(codigo) : ' ';
  }
  return { nbsp: ' ', amp: '&', quot: '"', apos: "'", lt: '<', gt: '>', dollar: '$' }[nome.toLowerCase()];
});

if (!existsSync(join(dist, 'camarim.html')) || !existsSync(join(dist, 'camarim/espelho.html'))) {
  console.error('Falta /camarim no build. Rode npm run build.');
  process.exit(1);
}

const mapa = ler(join(dist, 'sitemap.xml'));
for (const [, href] of mapa.matchAll(/<loc>\s*([^<]+?)\s*<\/loc>/g)) {
  if (noCamarim(href)) problemas.push('O Camarim entrou no sitemap.');
}

const logos = readdirSync('notas/camarim/logo').filter((nome) => nome.endsWith('.svg'));
const downloads = logos.flatMap((nome) => [nome, nome.replace('.svg', '-1000.png'), nome.replace('.svg', '-3000.png')]);
for (const nome of logos) {
  const original = readFileSync(join('notas/camarim/logo', nome));
  for (const pasta of ['public/marca', 'dist/marca']) {
    const arquivo = join(pasta, nome);
    if (!existsSync(arquivo) || !original.equals(readFileSync(arquivo))) problemas.push(`SVG ausente ou diferente do oficial em ${arquivo}.`);
  }
}

function conferePngs(html) {
  // Cada link de PNG diz a medida dele (data-medida), e a medida tem de ser a do arquivo.
  const anunciadas = new Map();
  for (const [tag] of html.matchAll(/<a\b[^>]*\shref="\/marca\/[^"]+-(?:1000|3000)\.png"[^>]*>/g)) {
    const nome = atributo(tag, 'href').slice('/marca/'.length);
    const medida = atributo(tag, 'data-medida')?.replace(/ px$/, '');
    if (anunciadas.has(nome) && anunciadas.get(nome) !== medida) problemas.push(`Duas medidas anunciadas para ${nome}.`);
    anunciadas.set(nome, medida);
  }
  for (const nome of downloads.filter((nome) => nome.endsWith('.png'))) {
    const arquivo = join(dist, 'marca', nome);
    if (!existsSync(arquivo)) {
      problemas.push(`PNG ausente em ${arquivo}.`);
      continue;
    }
    const cabecalho = Buffer.alloc(24);
    const fd = openSync(arquivo, 'r');
    try {
      if (readSync(fd, cabecalho, 0, cabecalho.length, 0) !== cabecalho.length
          || cabecalho.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a'
          || cabecalho.toString('ascii', 12, 16) !== 'IHDR') {
        problemas.push(`Cabeçalho PNG inválido em ${arquivo}.`);
        continue;
      }
    } finally {
      closeSync(fd);
    }
    const largura = cabecalho.readUInt32BE(16);
    const altura = cabecalho.readUInt32BE(20);
    const lado = Number(nome.match(/-(1000|3000)\.png$/)[1]);
    const anuncio = anunciadas.get(nome);
    if (Math.max(largura, altura) !== lado || `${largura} × ${altura}` !== anuncio) {
      problemas.push(`${arquivo}: ${largura} × ${altura} px, lado maior esperado de ${lado} px, anúncio: ${anuncio ?? 'ausente'}.`);
    }
  }
}

// O pacote: os 36 arquivos da marca, em pastas por formato (scripts/logos-camarim.mjs).
const PACOTE = '/marca/absurda-marca.zip';
const PACOTE_ICONES = '/marca/absurda-icones.zip';
const pastaNoPacote = (nome) => 'absurda-marca/' + (nome.endsWith('.svg') ? 'svg' : nome.endsWith('-1000.png') ? 'png-1000-tela' : 'png-3000-impressao') + '/' + nome;
function conferePacote() {
  const arquivo = join(dist, PACOTE);
  if (!existsSync(arquivo)) return problemas.push(`Falta o pacote ${PACOTE}.`);
  const zip = readFileSync(arquivo);
  const fim = zip.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06]));
  if (fim < 0) return problemas.push(`${PACOTE} não é um ZIP.`);
  const total = zip.readUInt16LE(fim + 10);
  let posicao = zip.readUInt32LE(fim + 16);
  const nomes = [];
  for (let i = 0; i < total && zip.readUInt32LE(posicao) === 0x02014b50; i++) {
    const tamanhoNome = zip.readUInt16LE(posicao + 28);
    nomes.push(zip.toString('utf8', posicao + 46, posicao + 46 + tamanhoNome));
    posicao += 46 + tamanhoNome + zip.readUInt16LE(posicao + 30) + zip.readUInt16LE(posicao + 32);
  }
  const esperados = downloads.map(pastaNoPacote).sort();
  if (JSON.stringify(nomes.sort()) !== JSON.stringify(esperados)) problemas.push(`${PACOTE} não tem exatamente os ${esperados.length} arquivos da marca, nas pastas por formato.`);
}
conferePacote();

// Na tabela de contraste, a célula precisa continuar célula: regra que troca o display de table,
// tr, th ou td desmonta as colunas (foi o defeito do td { display: grid }).
function confereColunas(html) {
  for (const [, href] of html.matchAll(/<link\b[^>]*rel="stylesheet"[^>]*href="([^"]+)"/g)) {
    const arquivo = join(dist, href);
    if (!existsSync(arquivo)) continue;
    const css = ler(arquivo).replace(/\/\*[\s\S]*?\*\//g, '');
    for (const [, seletores, corpo] of css.matchAll(/([^{}@]+)\{([^{}]*)\}/g)) {
      const display = corpo.match(/(?:^|;)\s*display\s*:\s*([^;!]+)/)?.[1].trim();
      if (!display || /^(table|none|revert|inherit|initial|unset|contents)/.test(display)) continue;
      for (const seletor of seletores.split(',')) {
        const ultimo = seletor.trim().split(/[\s>+~]+/).pop() ?? '';
        if (/^(table|thead|tbody|tr|th|td)(?![\w-])/.test(ultimo)) problemas.push(`${href}: "${seletor.trim()}" troca o display da tabela para ${display}.`);
      }
    }
  }
  for (const [tag] of html.matchAll(/<(?:table|tr|td|th)\b[^>]*\sstyle="[^"]*display\s*:/g)) problemas.push(`Tabela com display no style: ${tag.slice(0, 60)}.`);
}

// Um nome artístico pode ser também uma cor. Libere só o nome completo de cada tema.
const coresComNome = new RegExp(`\\b(?:${temas.map(({ nome }) => normaliza(nome)).sort((a, b) => b.length - a.length).map(escapaRegExp).join('|')})\\b`, 'g');
const atracoes = JSON.parse(ler('src/data/atracoes.json'));
const nomes = [
  ...readdirSync('src/content/pessoas').filter((nome) => nome.endsWith('.md'))
    .map((nome) => ler(join('src/content/pessoas', nome)).match(/^nome:\s*["']?([^"\r\n]+?)["']?\s*$/m)?.[1]),
  ...JSON.parse(ler('src/data/wig.json')).elenco.map((pessoa) => pessoa.nome),
  ...Object.values(atracoes).flat().map((pessoa) => pessoa.nome),
].filter(Boolean).map(normaliza);

const faltamPecas = new Set(
  ['src/components', 'src/components/marca'].flatMap((pasta) => readdirSync(pasta)
    .filter((nome) => nome.endsWith('.astro'))
    .map((nome) => relative('src/components', join(pasta, nome)).replace(/\.astro$/, ''))),
);
let paginas = 0;
// As três páginas e as âncoras que cada uma precisa ter (os capítulos, a ficha de cada logo e os temas).
const ANCORAS = {
  '/camarim': ['logo', 'cores', 'fonte', 'logo-completo', 'logo-arroba', 'logo-vertical', 'logo-silabas', 'logo-arroba-escrito', 'logo-arroba-escrito-grande', 'cor-escura', 'cor-branca', 'fonte-urbanist', ...temas.map(({ id }) => id)],
  '/camarim/manual': ['logo', 'cores', 'tipografia', 'icones', 'voz'],
  '/camarim/espelho': ['tokens', 'contraste', 'provar-tema', 'comparar-uso', 'tipo', 'espaco', 'movimento', 'pecas'],
};

for (const arquivo of listarHtml(dist)) {
  const html = ler(arquivo);
  const caminho = rota(arquivo);
  const links = [...html.matchAll(/<a\b[^>]*>/gi)].map(([tag]) => tag);
  if (!noCamarim(caminho)) {
    if (links.some((link) => noCamarim(entidades(atributo(link, 'href') ?? ''), caminho))) problemas.push(`${caminho} tem link para o Camarim.`);
    continue;
  }

  paginas++;
  const metas = html.match(/<meta\b[^>]*>/gi) ?? [];
  if (!metas.some((tag) => atributo(tag, 'name')?.toLowerCase() === 'robots'
      && atributo(tag, 'content')?.split(/[\s,]+/).includes('noindex'))) problemas.push(`${caminho} precisa de noindex.`);

  const publico = html.replace(/<(script|style)\b[^>]*>[\s\S]*?<\/\1>/gi, ' ').replace(/<!--[\s\S]*?-->/g, ' ');
  const texto = entidades(publico.replace(/<[^>]+>/g, ' '));
  const rotulos = [...publico.matchAll(/\s(?:alt|title|aria-label)="([^"]+)"/gi)].map(([, valor]) => entidades(valor)).join(' ');
  const corpus = ` ${normaliza(texto + ' ' + rotulos).replace(coresComNome, ' ')} `;
  if (nomes.some((nome) => corpus.includes(` ${nome} `))) problemas.push(`${caminho} contém nome de pessoa cadastrada no site.`);
  if (/(?:R\$|\bBRL)\s*\d|\b\d[\d.,]*\s+rea(?:l|is)\b/i.test(texto + ' ' + rotulos)) problemas.push(`${caminho} contém valor em reais.`);
  if (/\bdata-(?:privad[oa]|private)\b|\bdata-visibilidade=["']privad[oa]["']|<!--\s*(?:privad[oa]|private)\s*-->/i.test(html)) problemas.push(`${caminho} contém uma marca de conteúdo privado.`);

  const baixaveis = links.filter((tag) => /\sdownload(?:[\s=>]|$)/i.test(tag)).map((tag) => atributo(tag, 'href'));
  for (const href of baixaveis) {
    if (href === PACOTE) continue;
    // Ícones (ABS-19): o pacote e os SVGs da família; o confere:icones confere o conteúdo.
    if ((href === PACOTE_ICONES || href?.startsWith('/marca/icones/')) && existsSync(join(dist, href))) continue;
    if (!href?.startsWith('/marca/') || !downloads.includes(href.slice('/marca/'.length)) || !existsSync(join(dist, href))) problemas.push(`${caminho} aponta para um download ausente: ${href}.`);
  }
  for (const id of ANCORAS[caminho] ?? []) {
    if (!html.includes(`id="${id}"`)) problemas.push(`${caminho}: falta a âncora #${id}.`);
  }

  if (caminho === '/camarim') {
    conferePngs(html);
    for (const nome of downloads) {
      if (!baixaveis.includes('/marca/' + nome)) problemas.push(`Falta o download de ${nome}.`);
    }
    if (!baixaveis.includes(PACOTE)) problemas.push(`Falta o download de ${PACOTE}.`);
    if (!baixaveis.includes(PACOTE_ICONES)) problemas.push(`Falta o download de ${PACOTE_ICONES}.`);
    // Endereços do Camarim de antes: o script da Arara leva cada um ao lugar novo.
    for (const antigo of ['cores-da-marca', 'a-definir', 'site', 'temas']) {
      if (!html.includes(`'${antigo}'`)) problemas.push(`A Arara não leva mais #${antigo} ao lugar novo.`);
    }
    const busca = (html.match(/\sdata-busca="/g) ?? []).length;
    if (busca < logos.length / 2 + 2 + temas.length + 1) problemas.push(`A busca da Arara não cobre todos os itens (${busca}).`);
  }
  if (caminho === '/camarim/espelho') {
    problemas.push(...confereTabelas(html).map((problema) => `${caminho} · ${problema}`));
    confereColunas(html);
    for (const [, lista] of html.matchAll(/\sdata-pecas="([^"]+)"/g)) {
      for (const peca of lista.split(' ')) faltamPecas.delete(peca);
    }
  }
}

if (faltamPecas.size) problemas.push(`Peças sem amostra: ${[...faltamPecas].join(', ')}.`);
if (paginas !== Object.keys(ANCORAS).length) problemas.push(`O Camarim deve ter ${Object.keys(ANCORAS).length} páginas: ${Object.keys(ANCORAS).join(', ')}.`);

if (problemas.length) {
  console.error(problemas.join('\n'));
  process.exit(1);
}
console.log(`Camarim em ordem: ${paginas} páginas fora do índice, ${temas.length} temas no Espelho, peças completas, ${logos.length} SVGs oficiais, ${downloads.length} downloads e o pacote.`);
