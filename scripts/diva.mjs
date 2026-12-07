// Integração do Astro: confere a marca do Divã no HTML gerado (7 dez 2026, ver CLAUDE.md, "Divã").
//
// O Divã lê `data-sa-festa-venda` na tag <html> do HTML que o servidor entrega. Sem festa à venda o
// valor é vazio, e o Astro escreve um atributo vazio sem o `=""`. O Divã pede o atributo sempre
// presente, então este passo acrescenta o `=""` onde faltar. Depois falha o build se alguma página
// ficar sem o atributo ou se duas páginas disserem festas diferentes (o valor sai de um lugar só,
// o Base.astro, e é o mesmo no site inteiro).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const achaHtml = (pasta) => fs.readdirSync(pasta, { withFileTypes: true }).flatMap((d) => {
  const caminho = path.join(pasta, d.name);
  if (d.isDirectory()) return d.name === '_astro' || d.name === 'img' ? [] : achaHtml(caminho);
  return d.name.endsWith('.html') ? [caminho] : [];
});

export default function diva() {
  return {
    name: 'absurda-diva',
    hooks: {
      'astro:build:done': async ({ dir, logger }) => {
        const dist = fileURLToPath(dir);
        const valores = new Map();
        for (const arquivo of achaHtml(dist)) {
          let html = fs.readFileSync(arquivo, 'utf8');
          const corrigido = html.replace(/(<html\b[^>]*?\sdata-sa-festa-venda)(?=[\s>])/, '$1=""');
          if (corrigido !== html) fs.writeFileSync(arquivo, corrigido);
          html = corrigido;
          const m = html.match(/<html\b[^>]*?\sdata-sa-festa-venda="([^"]*)"/);
          if (!m) throw new Error(`Divã: ${path.relative(dist, arquivo)} sem data-sa-festa-venda na tag <html>.`);
          valores.set(m[1], (valores.get(m[1]) ?? 0) + 1);
        }
        if (valores.size !== 1) throw new Error(`Divã: as páginas dizem festas à venda diferentes: ${[...valores.keys()].map((v) => JSON.stringify(v)).join(', ')}.`);
        const [valor] = valores.keys();
        logger.info(`Divã: data-sa-festa-venda ${valor ? JSON.stringify(valor) : 'vazio'} em ${[...valores.values()][0]} páginas.`);
      },
    },
  };
}
