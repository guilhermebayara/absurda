// Dados comuns às duas propostas do conceito "balcão de retirada" (ABS-24). Tudo aqui é real:
// a logo vem de public/marca/, os temas saem da mesma conta do confere:temas e os ícones são os da
// prévia da família (ABS-18, branch tst-icones-ideias). Rascunho: a construção decide onde cada dado mora.
import familia from './familia.json';
import { coresDoTema, medidasDoTema, dois, nivelTexto, paletas, PALETAS, USOS } from '../../scripts/cores-temas.mjs';

export const RAIZ = '/camarim-conceito';

// ---- Logo -------------------------------------------------------------------------------
const svgs = import.meta.glob('/public/marca/*.svg', { query: '?raw', eager: true, import: 'default' }) as Record<string, string>;
const lista = [
  { id: 'principal_completo', nome: 'Completo', grupo: 'principal', desenho: 'O @ e o nome numa linha.', componente: 'marca/Completo' },
  { id: 'principal_arroba', nome: 'Arroba', grupo: 'principal', desenho: 'Só o @.', componente: 'marca/Arroba' },
  { id: 'secundaria_vertical', nome: 'Vertical', grupo: 'alternativa', desenho: 'O nome em pé, duas letras por linha.', componente: 'marca/Vertical' },
  { id: 'secundaria_silabas', nome: 'Sílabas', grupo: 'alternativa', desenho: 'O nome em três linhas: @B, SUR, DA.', componente: 'marca/Silabas' },
  { id: 'composicao_arroba-escrito', nome: 'Arroba escrito', grupo: 'alternativa', desenho: 'O @ grande, com o nome pequeno na base.', componente: '' },
  { id: 'composicao_arroba-escrito-grande', nome: 'Arroba escrito grande', grupo: 'alternativa', desenho: 'O nome maior, cruzando a base do @.', componente: '' },
] as const;
const png = (largura: number, altura: number, lado: number) => largura >= altura
  ? `${lado} × ${Math.round(lado * altura / largura)}`
  : `${Math.round(lado * largura / altura)} × ${lado}`;

export const logos = lista.map((versao) => {
  const medidas = svgs[`/public/marca/absurda_${versao.id}.svg`]?.match(/viewBox="[^ ]+ [^ ]+ ([\d.]+) ([\d.]+)"/);
  if (!medidas) throw new Error(`Não achei as medidas de absurda_${versao.id}.svg.`);
  const largura = Number(medidas[1]);
  const altura = Number(medidas[2]);
  const ancora = 'logo-' + versao.id.split('_')[1];
  // Rótulo de download: formato, tamanho e uso (herdado da ABS-20).
  const baixar = (sufixo: string) => [
    { formato: 'PNG', detalhe: `${png(largura, altura, 1000)} px`, uso: 'tela', href: `/marca/absurda_${versao.id}${sufixo}-1000.png` },
    { formato: 'PNG', detalhe: `${png(largura, altura, 3000)} px`, uso: 'impressão', href: `/marca/absurda_${versao.id}${sufixo}-3000.png` },
    { formato: 'SVG', detalhe: 'vetor', uso: 'qualquer tamanho', href: `/marca/absurda_${versao.id}${sufixo}.svg` },
  ];
  return { ...versao, ancora, largura, altura, escura: baixar(''), branca: baixar('_branco') };
});
export const PACOTE = '/marca/absurda-marca.zip';
export const tintas = [
  { id: 'escura', nome: 'Escura', codigo: '#231f20', sobre: '#f5f5f5' },
  { id: 'branca', nome: 'Branca', codigo: '#f5f5f5', sobre: '#231f20' },
];

// ---- Cores ------------------------------------------------------------------------------
export const NOMES_DAS_CORES: Record<string, string> = {
  fundo: 'Fundo', texto: 'Texto', destaque: 'Destaque',
  'destaque-texto': 'Destaque para texto', suave: 'Texto de apoio', enfeite: 'Enfeite sobre invertido',
  vivo: 'Objeto vivo', 'sobre-vivo': 'Texto no vivo', 'vivo-detalhe': 'Detalhe do vivo',
};
export const BASE = ['fundo', 'texto', 'destaque'];
export const blocos = paletas.map(({ id, temas }: { id: string; temas: { id: string; nome: string; fundo: string; texto: string; destaque: string }[] }) => ({
  id, nome: PALETAS[id].nome as string, onde: PALETAS[id].onde as string,
  temas: temas.map((tema) => {
    const cores = coresDoTema(tema) as Record<string, string>;
    const medidas = (medidasDoTema(cores) as { cor: string; superficie: string; minimo: number; razao: number; confere: boolean }[]).map((m) => ({
      ...m, par: m.cor + '/' + m.superficie, uso: USOS[m.cor + '/' + m.superficie] as string,
      texto: dois(m.razao) as string, nivel: nivelTexto(m.razao) as string,
      estado: !m.confere ? 'info' : m.razao >= m.minimo ? 'sim' : 'nao',
    }));
    return { id: tema.id, nome: tema.nome, cores, medidas };
  }),
}));
export const todosOsTemas = blocos.flatMap((bloco) => bloco.temas.map((tema) => ({ ...tema, paleta: bloco.nome })));
export const pares = blocos[0].temas[0].medidas.map(({ par, uso, minimo, confere }) => ({ par, uso, minimo, confere }));

// ---- Ícones -----------------------------------------------------------------------------
// Os de rede seguem o desenho oficial de cada rede e não entram no download da família (Gui, 5 dez).
const REDES = ['instagram', 'tiktok', 'youtube', 'spotify', 'whatsapp'];
const GRUPOS: Record<string, string> = { navegacao: 'Navegação e ação', festa: 'Festa e evento', redes: 'Comunicação', gestao: 'Gestão' };
export const gruposDeIcones = Object.entries(GRUPOS).map(([id, nome]) => ({ id, nome }));
export const icones = (familia.icones as { id: string; nome: string; grupo: string; marca: string; leitura: string }[])
  .filter((icone) => icone.marca === 'fica')
  .map(({ id, nome, grupo, leitura }) => ({
    id, nome, leitura, rede: REDES.includes(id),
    // "O que falta na lista" (favorito, play, pausa) entra em Navegação e ação.
    grupo: grupo === 'falta' ? 'navegacao' : grupo,
    traco: `${RAIZ}/icones/${id}-traco.svg`, cheio: `${RAIZ}/icones/${id}-cheio.svg`,
  }));
