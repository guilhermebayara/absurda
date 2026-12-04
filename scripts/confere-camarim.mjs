// O Camarim são três páginas escondidas: /camarim (abertura e índice), /camarim/marca (o manual de
// marca, mandado a quem é de fora) e /camarim/site (o sistema do site). Públicas pelo endereço
// direto, com exemplos inventados. Esta conferência roda no build e trava a publicação.
import { closeSync, existsSync, openSync, readdirSync, readFileSync, readSync } from 'node:fs';
import { relative, join } from 'node:path';
import { crc32 } from 'node:zlib';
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

const PAGINAS = { indice: '/camarim', marca: '/camarim/marca', site: '/camarim/site' };
const PACOTE = 'absurda-marca.zip';
for (const caminho of Object.values(PAGINAS)) {
  if (!existsSync(join(dist, caminho.slice(1) + '.html'))) {
    console.error(`Falta ${caminho} no build. Rode npm run build.`);
    process.exit(1);
  }
}
// Ids de cada página e marcas de estilo (data-astro-cid-...) de cada componente.
const ids = (html) => new Set([...html.matchAll(/\sid="([^"]+)"/g)].map(([, id]) => id));
const cids = (html) => new Set([...html.matchAll(/\sdata-astro-cid-([a-z0-9]+)/g)].map(([, cid]) => cid));
const htmlDe = Object.fromEntries(Object.entries(PAGINAS).map(([parte, caminho]) => [parte, ler(join(dist, caminho.slice(1) + '.html'))]));

const mapa = ler(join(dist, 'sitemap.xml'));
for (const [, href] of mapa.matchAll(/<loc>\s*([^<]+?)\s*<\/loc>/g)) {
  if (noCamarim(href)) problemas.push('O Camarim entrou no sitemap.');
}

const logos = readdirSync('notas/camarim/logo').filter((nome) => nome.endsWith('.svg'));
const downloads = logos.flatMap((nome) => [nome, nome.replace('.svg', '-1000.png'), nome.replace('.svg', '-3000.png')]);
const pastaNoPacote = (nome) => 'absurda-marca/' + (nome.endsWith('.svg') ? 'svg' : nome.endsWith('-1000.png') ? 'png-1000-tela' : 'png-3000-impressao') + '/' + nome;
for (const nome of logos) {
  const original = readFileSync(join('notas/camarim/logo', nome));
  for (const pasta of ['public/marca', 'dist/marca']) {
    const arquivo = join(pasta, nome);
    if (!existsSync(arquivo) || !original.equals(readFileSync(arquivo))) problemas.push(`SVG ausente ou diferente do oficial em ${arquivo}.`);
  }
}

function conferePngs(html) {
  // Cada link de PNG anuncia a medida em data-medida, e o rótulo diz o lado maior.
  const anunciadas = new Map();
  for (const [tag] of html.matchAll(/<a\b[^>]*>/g)) {
    const href = atributo(tag, 'href');
    const nome = href?.match(/^\/marca\/([^"]+-(?:1000|3000)\.png)$/)?.[1];
    if (nome) anunciadas.set(nome, entidades(atributo(tag, 'data-medida') ?? ''));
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
    if (!href?.startsWith('/marca/') || ![...downloads, PACOTE].includes(href.slice('/marca/'.length)) || !existsSync(join(dist, href))) problemas.push(`${caminho} aponta para um download ausente.`);
  }

  if (caminho === PAGINAS.marca) {
    conferePngs(html);
    for (const id of ['indice', 'logo', 'cores-da-marca', 'a-definir']) {
      if (!html.includes(`id="${id}"`)) problemas.push(`Falta a âncora #${id} na Marca.`);
    }
    for (const nome of [...downloads, PACOTE]) {
      if (!baixaveis.includes('/marca/' + nome)) problemas.push(`Falta o download de ${nome} na Marca.`);
    }
    // A Marca vai para quem é de fora: o texto não fala de bastidor.
    const bastidor = (texto + ' ' + rotulos).match(/\bGui\b|\bABS-\d|\bbuild\b|reposit[oó]rio|\bnotas\/|\bpublic\/|\bsess(?:ão|ões)\b|\bconfere:|\bcommit\b|\bbranch\b/i);
    if (bastidor) problemas.push(`A Marca fala de bastidor: "${bastidor[0]}".`);
    // Cada capítulo da Marca fecha com a volta ao índice.
    for (const [secao] of html.matchAll(/<section\b[^>]*class="secao"[\s\S]*?<\/section>/g)) {
      if (!/<a\b[^>]*href="#indice"[^>]*>[\s\S]*?Voltar ao índice/.test(secao)) problemas.push('Capítulo da Marca sem volta ao índice.');
    }
    // As principais vêm antes e são exatamente duas; as alternativas dizem que não substituem.
    const principais = html.match(/class="versao versao-principal"/g)?.length ?? 0;
    const alternativas = html.match(/class="versao versao-alternativa"/g)?.length ?? 0;
    if (principais !== 2 || alternativas !== logos.length / 2 - 2) problemas.push(`A Marca deve ter 2 versões principais e ${logos.length / 2 - 2} alternativas (tem ${principais} e ${alternativas}).`);
    if (!/não substituem as principais/.test(texto)) problemas.push('O capítulo Logo precisa dizer que as alternativas não substituem as principais.');
  }

  if (caminho === PAGINAS.site) {
    problemas.push(...confereTabelas(html).map((problema) => `${caminho} · ${problema}`));
    for (const id of ['indice', 'temas', 'tipo', 'espaco', 'movimento', 'pecas', 'arquivos-da-marca']) {
      if (!html.includes(`id="${id}"`)) problemas.push(`Falta a âncora #${id} no Site.`);
    }
    for (const [, lista] of html.matchAll(/\sdata-pecas="([^"]+)"/g)) {
      for (const peca of lista.split(' ')) faltamPecas.delete(peca);
    }
  }

  if (caminho === PAGINAS.indice) {
    // As âncoras de quando Marca e Site moravam em /camarim levam à rota nova.
    const lista = html.match(/<script type="application\/json" id="ancoras-da-marca">([\s\S]*?)<\/script>/)?.[1];
    if (!lista || !/location\.replace\(/.test(html)) problemas.push('Falta em /camarim o redirecionamento das âncoras antigas.');
    else confereRedirecionamento(JSON.parse(lista));
  }
}

// Âncoras antigas: as da Marca estão na lista e existem em /camarim/marca; as do Site não estão na
// lista (vão para /camarim/site) e nenhuma das páginas novas tem âncora que o índice prenderia.
function confereRedirecionamento(daMarca) {
  const daPagina = { indice: ids(htmlDe.indice), marca: ids(htmlDe.marca), site: ids(htmlDe.site) };
  const comuns = new Set([...daPagina.marca].filter((id) => daPagina.site.has(id)));
  for (const id of daMarca) {
    if (id !== 'marca' && !daPagina.marca.has(id)) problemas.push(`Âncora antiga #${id} leva à Marca, que não a tem.`);
    if (daPagina.site.has(id) && !comuns.has(id)) problemas.push(`Âncora #${id} é do Site e está na lista da Marca.`);
  }
  for (const id of daPagina.marca) {
    if (comuns.has(id) || id.endsWith('-titulo')) continue;
    if (!daMarca.includes(id)) problemas.push(`Âncora #${id} da Marca falta na lista de redirecionamento de /camarim.`);
  }
  for (const id of [...daPagina.marca, ...daPagina.site]) {
    if (!comuns.has(id) && daPagina.indice.has(id)) problemas.push(`Âncora #${id} existe em /camarim e não seria redirecionada.`);
  }
}

// Quem abre a Marca não baixa nada da parte Site: nenhum estilo de componente do Site no CSS da
// Marca, e nenhuma imagem fora da logo.
const soDoSite = [...cids(htmlDe.site)].filter((cid) => !cids(htmlDe.marca).has(cid));
const cssDaMarca = [
  ...[...htmlDe.marca.matchAll(/<style\b[^>]*>([\s\S]*?)<\/style>/g)].map(([, css]) => css),
  ...[...htmlDe.marca.matchAll(/<link\b[^>]*>/g)].map(([tag]) => tag)
    .filter((tag) => atributo(tag, 'rel') === 'stylesheet')
    .map((tag) => ler(join(dist, atributo(tag, 'href')))),
].join('\n');
const vazou = soDoSite.filter((cid) => cssDaMarca.includes('data-astro-cid-' + cid));
if (!soDoSite.length) problemas.push('Não achei os estilos próprios do Site para comparar com a Marca.');
if (vazou.length) problemas.push(`A Marca carrega estilos da parte Site (${vazou.join(', ')}).`);
for (const [tag] of htmlDe.marca.matchAll(/<img\b[^>]*>/g)) {
  if (!atributo(tag, 'src')?.startsWith('/marca/')) problemas.push(`A Marca carrega uma imagem de fora da logo: ${atributo(tag, 'src')}.`);
}

// O pacote: um ZIP que se abre, com todos os downloads soltos, cada um igual ao arquivo servido.
function conferePacote() {
  const arquivo = join(dist, 'marca', PACOTE);
  if (!existsSync(arquivo)) return problemas.push(`Falta o pacote ${arquivo}.`);
  const zip = readFileSync(arquivo);
  const fim = zip.length - 22;
  if (fim < 0 || zip.readUInt32LE(fim) !== 0x06054b50) return problemas.push(`${arquivo} não é um ZIP legível.`);
  const total = zip.readUInt16LE(fim + 10);
  let posicao = zip.readUInt32LE(fim + 16);
  const achados = new Map();
  for (let i = 0; i < total; i++) {
    if (zip.readUInt32LE(posicao) !== 0x02014b50) return problemas.push(`${arquivo}: diretório do ZIP quebrado.`);
    const tamanhoNome = zip.readUInt16LE(posicao + 28);
    const extra = zip.readUInt16LE(posicao + 30);
    const comentario = zip.readUInt16LE(posicao + 32);
    achados.set(zip.toString('utf8', posicao + 46, posicao + 46 + tamanhoNome), { crc: zip.readUInt32LE(posicao + 16), tamanho: zip.readUInt32LE(posicao + 24) });
    posicao += 46 + tamanhoNome + extra + comentario;
  }
  const esperados = downloads.map(pastaNoPacote);
  for (const nome of esperados) {
    const achado = achados.get(nome);
    const solto = join(dist, 'marca', nome.split('/').pop());
    if (!achado) problemas.push(`O pacote não tem ${nome}.`);
    else if (existsSync(solto)) {
      const dados = readFileSync(solto);
      if (achado.crc !== crc32(dados) || achado.tamanho !== dados.length) problemas.push(`${nome} no pacote difere do download solto.`);
    }
  }
  for (const nome of achados.keys()) if (!esperados.includes(nome)) problemas.push(`O pacote tem um arquivo a mais: ${nome}.`);
}
conferePacote();

if (faltamPecas.size) problemas.push(`Peças sem amostra: ${[...faltamPecas].join(', ')}.`);
if (paginas !== 3) problemas.push(`O Camarim deve ter três páginas (${Object.values(PAGINAS).join(', ')}); tem ${paginas}.`);

if (problemas.length) {
  console.error(problemas.join('\n'));
  process.exit(1);
}
console.log(`Camarim em ordem: ${paginas} páginas fora do índice, âncoras antigas redirecionadas, a Marca sem nada do Site, ${temas.length} temas, peças completas, ${logos.length} SVGs oficiais, ${downloads.length} downloads e o pacote com todos.`);
