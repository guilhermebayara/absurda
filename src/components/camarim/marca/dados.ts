// Dados da parte Marca do Camarim. A página /camarim/marca, os downloads e os redirecionamentos das
// âncoras antigas de /camarim leem daqui. Versão nova: SVG escuro e branco em notas/camarim/logo/ e em
// public/marca/, sem edição, e uma linha nesta lista (CLAUDE.md, "Camarim").
import { capitulos } from './capitulos';

export type Grupo = 'principal' | 'alternativa';

// As duas principais são as de uso real; as outras quatro são alternativas para cenários
// específicos e nunca substituem as principais (Gui, 4 dez 2026). O "desenho" descreve a forma,
// nunca o uso: os usos continuam "a definir".
export const versoes: { id: string; nome: string; grupo: Grupo; desenho: string }[] = [
  { id: 'principal_completo', nome: 'Completo', grupo: 'principal', desenho: 'O @ e o nome numa linha.' },
  { id: 'principal_arroba', nome: 'Arroba', grupo: 'principal', desenho: 'Só o @.' },
  { id: 'secundaria_vertical', nome: 'Vertical', grupo: 'alternativa', desenho: 'O nome em pé, duas letras por linha.' },
  { id: 'secundaria_silabas', nome: 'Sílabas', grupo: 'alternativa', desenho: 'O nome em três linhas: @B, SUR, DA.' },
  { id: 'composicao_arroba-escrito', nome: 'Arroba escrito', grupo: 'alternativa', desenho: 'O @ grande, com o nome pequeno na base.' },
  { id: 'composicao_arroba-escrito-grande', nome: 'Arroba escrito grande', grupo: 'alternativa', desenho: 'O nome maior, cruzando a base do @.' },
];

/** Âncora de cada versão na página da Marca (#logo-completo, #logo-arroba...). */
export const ancoraDaVersao = (id: string) => 'logo-' + id.split('_')[1];

export const cores = [
  { id: 'escura', nome: 'Escura', codigo: '#231f20', sufixo: '', arquivos: 'Arquivos sem _branco' },
  { id: 'branca', nome: 'Branca', codigo: '#f5f5f5', sufixo: '_branco', arquivos: 'Arquivos terminados em _branco' },
];

/** O pacote com a marca inteira, gerado no build por scripts/logos-camarim.mjs. */
export const PACOTE = '/marca/absurda-marca.zip';

// Âncoras que eram de /camarim quando Marca e Site moravam na mesma página. O script de
// /camarim leva cada uma para /camarim/marca; qualquer outra âncora que não seja do índice vai
// para /camarim/site. O confere:camarim confere a lista contra a página montada.
export const ancorasDaMarca = ['marca', ...capitulos.map(({ id }) => id), ...versoes.map(({ id }) => ancoraDaVersao(id))];
