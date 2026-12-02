// Gera os SVGs do conceito da família de ícones (ABS-15) em notas/icones-conceito/, a partir de
// src/components/icones-conceito/familia.mjs. Só desta branch de conceito: npm não chama este
// script; rode à mão (node scripts/icones-conceito.mjs) depois de mudar um ícone.
import { mkdirSync, rmSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { icones, svg } from '../src/components/icones-conceito/familia.mjs';

const raiz = 'notas/icones-conceito';
rmSync(raiz, { recursive: true, force: true });
let total = 0;
for (const proposta of /** @type {const} */ (['a', 'b', 'c'])) {
  for (const versao of /** @type {const} */ (['traco', 'cheio'])) {
    const pasta = join(raiz, proposta, versao);
    mkdirSync(pasta, { recursive: true });
    for (const icone of icones) {
      writeFileSync(join(pasta, `${icone.id}.svg`), svg(icone, proposta, versao) + '\n');
      total++;
    }
  }
}
console.log(`${total} SVGs em ${raiz}/.`);
