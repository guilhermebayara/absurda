// Os desenhos que quase toda página usa (o anel dos botões, as setas dele e o link externo do menu)
// entram uma vez só, no começo do <body>, como <symbol> (Simbolos.astro); cada uso é um <use>. O resto
// da família entra inline, só onde é usado (Icone.astro). Motivo: leveza (CLAUDE.md, "Leveza"); com o
// desenho repetido em cada botão, a Home e a Agenda ganhavam uns 5 KB com gzip.
export const ICONES_COMUNS = ['seta-direita', 'seta-diagonal', 'link-externo'] as const;
export const ANEIS = ['seta', 'externo'] as const;
export type Anel = (typeof ANEIS)[number];

const arquivos = import.meta.glob('/public/marca/icones/*-*.svg', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
const aneis = import.meta.glob('/src/assets/anel/*.svg', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;

/** Os <path> de um SVG da família, sem a moldura. Nome que não existe quebra o build. */
export function desenho(nome: string, versao: 'traco' | 'cheio' = 'traco') {
  const svg = arquivos[`/public/marca/icones/${nome}-${versao}.svg`];
  if (!svg) throw new Error(`Ícone desconhecido: "${nome}" (${versao}). A lista mora em public/marca/icones/manifesto.json.`);
  return svg.match(/<path[^>]*\/>/g)!.join('');
}

/** Os <path> de um anel (grade de 40), de src/assets/anel/. */
export function desenhoDoAnel(anel: Anel) {
  const svg = aneis[`/src/assets/anel/aro-${anel}.svg`];
  if (!svg) throw new Error(`Anel desconhecido: ${anel}.`);
  return svg.match(/<path[^>]*\/>/g)!.join('');
}
