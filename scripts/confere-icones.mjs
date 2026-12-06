// A família de ícones (ABS-19, CLAUDE.md, "Ícones"): o manifesto em public/marca/icones/ é o que o
// Bastidores copia e confere, então ele tem de bater com os arquivos, byte a byte. Falha se um
// arquivo do manifesto faltar ou tiver outro hash, se sobrar SVG fora dele, se o hash da família não
// for o dos arquivos, se o pacote do build não tiver exatamente o traço e o cheio de cada ícone
// (sem as redes) ou se a lista não tiver os 62 ícones. Desenho mudou: rode
// python3 -B scripts/icones/familia.py (e suba VERSAO lá).
import { createHash } from 'node:crypto';
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const PASTA = 'public/marca/icones';
const TOTAL = 62;
const problemas = [];
const sha = (dados) => createHash('sha256').update(dados).digest('hex');
const manifesto = JSON.parse(readFileSync(join(PASTA, 'manifesto.json'), 'utf8'));

if (manifesto.total !== TOTAL || manifesto.icones.length !== TOTAL) problemas.push(`A família tem ${TOTAL} ícones; o manifesto diz ${manifesto.total} e lista ${manifesto.icones.length}.`);
if (!/^\d+\.\d+\.\d+$/.test(manifesto.versao ?? '')) problemas.push(`Versão inválida no manifesto: ${manifesto.versao}.`);

const listados = [];
const ids = new Set();
for (const icone of manifesto.icones) {
  if (ids.has(icone.id)) problemas.push(`Ícone repetido no manifesto: ${icone.id}.`);
  ids.add(icone.id);
  const esperadas = icone.rede ? ['oficial'] : ['traco', 'cheio'];
  if (JSON.stringify(Object.keys(icone.arquivos).sort()) !== JSON.stringify([...esperadas].sort())) problemas.push(`${icone.id}: versões ${Object.keys(icone.arquivos).join(', ')}, esperadas ${esperadas.join(', ')}.`);
  for (const { arquivo, sha256 } of Object.values(icone.arquivos)) {
    listados.push({ arquivo, sha256, rede: icone.rede });
    const caminho = join(PASTA, arquivo);
    if (!existsSync(caminho)) { problemas.push(`Falta ${caminho}.`); continue; }
    const dados = readFileSync(caminho);
    if (sha(dados) !== sha256) problemas.push(`${caminho} não bate com o hash do manifesto.`);
    if (!icone.rede && !/fill="currentColor"/.test(dados.toString('utf8'))) problemas.push(`${caminho} precisa desenhar em currentColor.`);
  }
}
const nomes = new Set(listados.map(({ arquivo }) => arquivo));
for (const arquivo of readdirSync(PASTA)) {
  if (arquivo !== 'manifesto.json' && !nomes.has(arquivo)) problemas.push(`${join(PASTA, arquivo)} está na pasta e fora do manifesto.`);
}
const linhas = listados.map(({ arquivo, sha256 }) => `${arquivo}:${sha256}\n`).sort().join(''); // ordem de código, como o sorted do Python
if (sha(linhas) !== manifesto.hash) problemas.push('O hash da família no manifesto não é o dos arquivos.');

// O pacote do build: só existe depois de npm run build.
const pacote = 'dist/marca/absurda-icones.zip';
if (existsSync(pacote)) {
  const zip = readFileSync(pacote);
  const fim = zip.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06]));
  const nomesNoZip = [];
  if (fim >= 0) {
    let posicao = zip.readUInt32LE(fim + 16);
    for (let i = 0; i < zip.readUInt16LE(fim + 10) && zip.readUInt32LE(posicao) === 0x02014b50; i++) {
      const tamanho = zip.readUInt16LE(posicao + 28);
      nomesNoZip.push(zip.toString('utf8', posicao + 46, posicao + 46 + tamanho));
      posicao += 46 + tamanho + zip.readUInt16LE(posicao + 30) + zip.readUInt16LE(posicao + 32);
    }
  }
  const esperados = listados.filter(({ rede }) => !rede).map(({ arquivo }) => `absurda-icones/${arquivo.endsWith('-traco.svg') ? 'traco' : 'cheio'}/${arquivo}`).sort();
  if (JSON.stringify(nomesNoZip.sort()) !== JSON.stringify(esperados)) problemas.push(`${pacote} não tem exatamente o traço e o cheio dos ${esperados.length / 2} ícones da família, sem as redes.`);
  if (!existsSync('dist/marca/icones/manifesto.json')) problemas.push('O manifesto não foi publicado em /marca/icones/manifesto.json.');
}

if (problemas.length) {
  console.error(problemas.join('\n'));
  process.exit(1);
}
console.log(`Ícones em ordem: ${TOTAL} na família ${manifesto.versao} (${manifesto.hash.slice(0, 12)}), ${listados.length} arquivos com o hash do manifesto${existsSync(pacote) ? ' e o pacote completo' : ''}.`);
