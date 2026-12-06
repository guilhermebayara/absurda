// Dados comuns às três páginas do Camarim (CLAUDE.md, "Camarim"): os lugares, a logo, as tintas
// dos arquivos e os temas. Tudo sai de arquivos do próprio site: a logo de public/marca/ (cópia
// sem edição de notas/camarim/logo/) e os temas da mesma conta do confere:temas
// (scripts/cores-temas.mjs). Nada aqui é inventado: o que falta decidir mora em
// manual/regras.ts, na linha "Na próxima edição" de cada capítulo.
import { coresDoTema, paletas, PALETAS } from '../../../../scripts/cores-temas.mjs';
import manifesto from '../../../../public/marca/icones/manifesto.json';

// ---- Lugares ----------------------------------------------------------------------------
export type Lugar = 'arara' | 'manual' | 'espelho';
export const LUGARES: { id: Lugar; nome: string; href: string; faz: string }[] = [
  { id: 'arara', nome: 'Arara', href: '/camarim', faz: 'Pegar a logo, as cores, a fonte e os ícones.' },
  { id: 'manual', nome: 'Manual', href: '/camarim/manual', faz: 'As regras da marca.' },
  { id: 'espelho', nome: 'Espelho', href: '/camarim/espelho', faz: 'Tokens, contraste e as peças do site.' },
];

// ---- Logo -------------------------------------------------------------------------------
// As duas principais são as de uso real; as outras quatro são alternativas para cenários
// específicos e nunca substituem as principais (Gui, 4 dez 2026). "desenho" descreve a forma,
// nunca o uso. "componente" é o desenho no código do site, quando existe.
// Versão nova: SVG escuro e branco em notas/camarim/logo/ e public/marca/, sem edição, e uma linha aqui.
export type Grupo = 'principal' | 'alternativa';
const svgs = import.meta.glob('/public/marca/*.svg', { query: '?raw', eager: true, import: 'default' }) as Record<string, string>;
const lista: { id: string; nome: string; grupo: Grupo; desenho: string; componente?: string }[] = [
  { id: 'principal_completo', nome: 'Completo', grupo: 'principal', desenho: 'O @ e o nome numa linha.', componente: 'marca/Completo' },
  { id: 'principal_arroba', nome: 'Arroba', grupo: 'principal', desenho: 'Só o @.', componente: 'marca/Arroba' },
  { id: 'secundaria_vertical', nome: 'Vertical', grupo: 'alternativa', desenho: 'O nome em pé, duas letras por linha.', componente: 'marca/Vertical' },
  { id: 'secundaria_silabas', nome: 'Sílabas', grupo: 'alternativa', desenho: 'O nome em três linhas: @B, SUR, DA.', componente: 'marca/Silabas' },
  { id: 'composicao_arroba-escrito', nome: 'Arroba escrito', grupo: 'alternativa', desenho: 'O @ grande, com o nome pequeno na base.' },
  { id: 'composicao_arroba-escrito-grande', nome: 'Arroba escrito grande', grupo: 'alternativa', desenho: 'O nome maior, cruzando a base do @.' },
];

export const TINTAS = [
  { id: 'escura', nome: 'Escura', codigo: '#231f20', papel: '#f5f5f5', sufixo: '' },
  { id: 'branca', nome: 'Branca', codigo: '#f5f5f5', papel: '#231f20', sufixo: '_branco' },
] as const;

/** Medida do PNG: o lado maior do desenho vale 1000 ou 3000 px; o outro sai da proporção. */
const png = (largura: number, altura: number, lado: number) => largura >= altura
  ? `${lado} × ${Math.round(lado * altura / largura)}`
  : `${Math.round(lado * largura / altura)} × ${lado}`;

export type Download = { formato: string; medida: string; uso: string; href: string };
export const logos = lista.map((versao) => {
  const medidas = svgs[`/public/marca/absurda_${versao.id}.svg`]?.match(/viewBox="[^ ]+ [^ ]+ ([\d.]+) ([\d.]+)"/);
  if (!medidas) throw new Error(`Não achei as medidas de absurda_${versao.id}.svg.`);
  const largura = Number(medidas[1]);
  const altura = Number(medidas[2]);
  // Rótulo de download: formato, tamanho e uso (da ABS-20).
  const baixar = (sufixo: string): Download[] => [
    { formato: 'PNG', medida: `${png(largura, altura, 1000)} px`, uso: 'tela', href: `/marca/absurda_${versao.id}${sufixo}-1000.png` },
    { formato: 'PNG', medida: `${png(largura, altura, 3000)} px`, uso: 'impressão', href: `/marca/absurda_${versao.id}${sufixo}-3000.png` },
    { formato: 'SVG', medida: 'vetor', uso: 'qualquer tamanho', href: `/marca/absurda_${versao.id}${sufixo}.svg` },
  ];
  return {
    ...versao,
    ancora: 'logo-' + versao.id.split('_')[1],
    largura, altura,
    arquivos: Object.fromEntries(TINTAS.map(({ id, sufixo }) => [id, baixar(sufixo)])) as Record<'escura' | 'branca', Download[]>,
  };
});

/** O pacote com a marca inteira, gerado no build por scripts/logos-camarim.mjs. */
export const PACOTE = { href: '/marca/absurda-marca.zip', medida: '6 versões × 2 cores × 3 formatos' };

// ---- Fonte ------------------------------------------------------------------------------
export const FONTE = {
  nome: 'Urbanist',
  href: 'https://fonts.google.com/specimen/Urbanist',
  pesos: [500, 600, 700, 800],
  css: "'Urbanist Variable', sans-serif",
};

// ---- Ícones ----------------------------------------------------------------------------
// A família da ABS-19: os SVGs e o manifesto saem de scripts/icones/familia.py para
// public/marca/icones/. Ícone novo entra lá, nunca aqui: a Arara, o Manual e o Espelho leem o manifesto.
type IconeLido = { grupo: string; id: string; nome: string; rede: boolean; versoes: string[]; corte: string; leitura: string; nota: string; busca: string; cor?: string; arquivos: Record<string, { arquivo: string; sha256: string }> };
export const FAMILIA = { versao: manifesto.versao, total: manifesto.total, hash: manifesto.hash };
export const ICONES = manifesto.icones as unknown as IconeLido[];
/** Grupos da família na ordem do manifesto; as redes oficiais ficam à parte (REDES). */
export const GRUPOS_DE_ICONES = manifesto.grupos.map((grupo) => ({ ...grupo, itens: ICONES.filter((icone) => icone.grupo === grupo.id && !icone.rede) })).filter(({ itens }) => itens.length);
export const REDES = ICONES.filter((icone) => icone.rede);
/** O pacote da família, gerado no build por scripts/logos-camarim.mjs. */
export const PACOTE_ICONES = { href: '/marca/absurda-icones.zip', medida: `${ICONES.length - REDES.length} ícones × traço e cheio, SVG` };

// ---- Temas ------------------------------------------------------------------------------
// Nome de cada cor de um tema, na língua de quem faz peça.
export const NOMES_DAS_CORES: Record<string, string> = {
  fundo: 'Fundo', texto: 'Texto', destaque: 'Destaque',
  'destaque-texto': 'Destaque para texto', suave: 'Texto de apoio', enfeite: 'Enfeite sobre invertido',
  vivo: 'Objeto vivo', 'sobre-vivo': 'Texto no vivo', 'vivo-detalhe': 'Detalhe do vivo',
};
export const BASE = ['fundo', 'texto', 'destaque'] as const;

type TemaLido = { id: string; nome: string; fundo: string; texto: string; destaque: string };
export const blocos = (paletas as { id: string; temas: TemaLido[] }[]).map(({ id, temas }) => ({
  id,
  nome: PALETAS[id].nome as string,
  onde: PALETAS[id].onde as string,
  ancora: 'paleta-' + (PALETAS[id].nome as string).toLowerCase(),
  temas: temas.map((tema) => ({ ...tema, cores: coresDoTema(tema) as Record<string, string> })),
}));
export const todosOsTemas = blocos.flatMap((bloco) => bloco.temas.map((tema) => ({ ...tema, paleta: bloco.nome })));
/** O tema em que o camarim abre: o primeiro do site. */
export const PRIMEIRO = todosOsTemas[0];

/** Busca sem acento e sem caixa: "Sílabas" acha "silabas". */
export const paraBusca = (texto: string) => texto.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/\s+/g, ' ').trim();
