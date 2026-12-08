// Versões do site e do camarim (Gui, 8 dez 2026). A fonte é src/data/versoes.json: uma lista por série,
// da mais nova para a mais antiga, e a primeira é a versão em uso. Cada versão pode ter um ícone próprio
// (`icone`, o nome de um SVG em src/assets/versoes/); sem ele vale a barra inclinada da marca. O texto do
// que mudou vem de notas/changelog.md, casado pelo número. A rodada que sobe a versão acrescenta a
// entrada no topo da lista do json e a seção no changelog; o build falha se faltar uma das duas.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import dados from '../data/versoes.json';

export type Serie = 'site' | 'camarim';
export interface Versao { versao: string; data: string | null; icone: string | null }
export interface Entrada extends Versao { paragrafos: string[]; itens: string[] }

const svgs = import.meta.glob('../assets/versoes/*.svg', { eager: true, query: '?raw', import: 'default' }) as Record<string, string>;
const chave = (nome: string) => `../assets/versoes/${nome}.svg`;

for (const s of ['site', 'camarim'] as Serie[]) {
  for (const v of dados[s].versoes) {
    if (v.icone && !svgs[chave(v.icone)]) throw new Error(`Versão ${v.versao}: o ícone "${v.icone}" não existe em src/assets/versoes/.`);
  }
}

export const serie = (s: Serie) => ({ nome: dados[s].nome, serie: dados[s].serie, versoes: dados[s].versoes as Versao[], atual: dados[s].versoes[0] as Versao });

// SVG do ícone da versão (64 x 64, em currentColor), ou null para usar a barra inclinada padrão.
export function iconeDaVersao(icone: string | null): string | null {
  if (!icone) return null;
  return svgs[chave(icone)].replace(/<!--[\s\S]*?-->/g, '').replace('<svg ', '<svg aria-hidden="true" focusable="false" ');
}

export const dataLonga = (iso: string | null) =>
  iso ? new Date(`${iso}T12:00:00-03:00`).toLocaleDateString('pt-BR', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'America/Sao_Paulo' }) : null;

const esc = (t: string) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const inline = (t: string) => esc(t).replace(/`([^`]+)`/g, '<code>$1</code>');

// O que mudou em cada versão do site, de notas/changelog.md. O camarim é oculto e não sai daqui.
export function mudancasDoSite(): Entrada[] {
  const texto = readFileSync(join(process.cwd(), 'notas/changelog.md'), 'utf-8');
  const blocos = texto.split(/^## /m).find((s) => s.startsWith('Site'))?.split(/^### /m).slice(1) ?? [];
  const porNumero = new Map<string, { paragrafos: string[]; itens: string[] }>();
  for (const bloco of blocos) {
    const [titulo, ...linhas] = bloco.trim().split('\n');
    const numero = titulo.match(/^(\d+\.\d+\.\d+)/)?.[1];
    if (!numero) continue;
    const itens: string[] = [];
    const paragrafos: string[] = [];
    for (const l of linhas) {
      if (l.startsWith('- ')) itens.push(inline(l.slice(2)));
      else if (itens.length && l.startsWith('  ')) itens[itens.length - 1] += ' ' + inline(l.trim());
      else if (l.trim()) paragrafos.push(inline(l.trim()));
    }
    porNumero.set(numero, { paragrafos, itens });
  }
  return dados.site.versoes.map((v) => {
    const m = porNumero.get(v.versao);
    if (!m) throw new Error(`A versão ${v.versao} do site está em src/data/versoes.json, mas não tem seção em notas/changelog.md.`);
    return { ...v, ...m };
  });
}
