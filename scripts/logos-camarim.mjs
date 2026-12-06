// Downloads da Arara do Camarim (/camarim), gerados dos SVGs oficiais a cada build:
// PNGs transparentes de 1000 e 3000 px e o pacote absurda-marca.zip com a marca inteira. Os dois
// ficam em cache, para um build sem mudança na logo só copiar os arquivos.
import { createHash } from 'node:crypto';
import { crc32, deflateRawSync } from 'node:zlib';
import { copyFile, mkdir, readFile, readdir, rename, stat, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const CACHE = 'node_modules/.astro/absurda-logos';
const TAMANHOS = [1000, 3000];
// O pacote: o mesmo nome que a Arara anuncia (PACOTE, em src/components/camarim/comum/dados.ts).
const PACOTE = 'absurda-marca.zip';
// O pacote da família de ícones (ABS-19): traço e cheio, sem as redes, que têm desenho e regra de
// cada marca. O mesmo nome que a Arara anuncia (PACOTE_ICONES, em dados.ts).
const PACOTE_ICONES = 'absurda-icones.zip';
// Uma pasta por formato dentro do pacote, com os arquivos com o mesmo nome dos downloads soltos.
const pastaNoPacote = (nome) => 'absurda-marca/' + (nome.endsWith('.svg') ? 'svg' : nome.endsWith('-1000.png') ? 'png-1000-tela' : 'png-3000-impressao') + '/' + nome;

// ZIP mínimo, sem dependência: PNG vai guardado (já é comprimido) e SVG vai comprimido. Data fixa
// (1 jan 2024), para o mesmo conteúdo dar sempre o mesmo arquivo.
function zip(entradas) {
  const data = ((2024 - 1980) << 9) | (1 << 5) | 1;
  const locais = [];
  const centrais = [];
  let posicao = 0;
  for (const { nome, dados } of entradas) {
    const comprime = nome.endsWith('.svg');
    const guardado = comprime ? deflateRawSync(dados, { level: 9 }) : dados;
    const nomeBytes = Buffer.from(nome, 'utf8');
    const crc = crc32(dados);
    const local = Buffer.alloc(30);
    local.writeUInt32LE(0x04034b50, 0);
    local.writeUInt16LE(20, 4);
    local.writeUInt16LE(0x0800, 6);
    local.writeUInt16LE(comprime ? 8 : 0, 8);
    local.writeUInt16LE(0, 10);
    local.writeUInt16LE(data, 12);
    local.writeUInt32LE(crc, 14);
    local.writeUInt32LE(guardado.length, 18);
    local.writeUInt32LE(dados.length, 22);
    local.writeUInt16LE(nomeBytes.length, 26);
    local.writeUInt16LE(0, 28);
    const central = Buffer.alloc(46);
    central.writeUInt32LE(0x02014b50, 0);
    central.writeUInt16LE(20, 4);
    central.writeUInt16LE(20, 6);
    central.writeUInt16LE(0x0800, 8);
    central.writeUInt16LE(comprime ? 8 : 0, 10);
    central.writeUInt16LE(0, 12);
    central.writeUInt16LE(data, 14);
    central.writeUInt32LE(crc, 16);
    central.writeUInt32LE(guardado.length, 20);
    central.writeUInt32LE(dados.length, 24);
    central.writeUInt16LE(nomeBytes.length, 28);
    central.writeUInt32LE(posicao, 42);
    locais.push(local, nomeBytes, guardado);
    centrais.push(central, nomeBytes);
    posicao += local.length + nomeBytes.length + guardado.length;
  }
  const diretorio = Buffer.concat(centrais);
  const fim = Buffer.alloc(22);
  fim.writeUInt32LE(0x06054b50, 0);
  fim.writeUInt16LE(entradas.length, 8);
  fim.writeUInt16LE(entradas.length, 10);
  fim.writeUInt32LE(diretorio.length, 12);
  fim.writeUInt32LE(posicao, 16);
  return Buffer.concat([...locais, diretorio, fim]);
}

export default function logosCamarim() {
  return {
    name: 'absurda-logos',
    hooks: {
      'astro:build:done': async ({ dir, logger }) => {
        // O robô da agenda só usa o JSON e descarta o restante do build.
        if (process.env.SEM_FOTOS === '1') return;
        const inicio = performance.now();
        const pasta = join(fileURLToPath(dir), 'marca');
        const arquivos = (await readdir(pasta)).filter((nome) => nome.endsWith('.svg')).sort();
        // Ícones: só junta os SVGs que já estão no build, então não precisa de cache.
        const icones = (await readdir(join(pasta, 'icones'))).filter((nome) => /-(traco|cheio)\.svg$/.test(nome)).sort();
        const noPacoteIcones = await Promise.all(icones.map(async (nome) => ({
          nome: `absurda-icones/${nome.endsWith('-traco.svg') ? 'traco' : 'cheio'}/${nome}`,
          dados: await readFile(join(pasta, 'icones', nome)),
        })));
        await writeFile(join(pasta, PACOTE_ICONES), zip(noPacoteIcones));
        await mkdir(CACHE, { recursive: true });
        let bytes = 0;
        let gerados = 0;
        const noPacote = [];
        for (const nome of arquivos) {
          const original = await readFile(join(pasta, nome));
          const svg = original.toString('utf8');
          const medidas = svg.match(/viewBox="[^ ]+ [^ ]+ ([\d.]+) ([\d.]+)"/);
          if (!medidas) throw new Error(`Não achei as medidas de ${nome}.`);
          const eixo = Number(medidas[1]) >= Number(medidas[2]) ? 'width' : 'height';
          const base = nome.slice(0, -4);
          noPacote.push({ nome: pastaNoPacote(nome), dados: original });
          for (const tamanho of TAMANHOS) {
            const chave = createHash('sha256').update(`png-v2|${sharp.versions.vips}|${base}|${tamanho}|`).update(svg).digest('hex');
            const cache = join(CACHE, chave + '.png');
            const destino = join(pasta, `${base}-${tamanho}.png`);
            if (!(await stat(cache).catch((erro) => {
              if (erro.code !== 'ENOENT') throw erro;
            }))) {
              // Renderiza o vetor direto na medida final do lado maior.
              const ajustado = svg.replace(/<svg\b/, `<svg ${eixo}="${tamanho}"`);
              const png = await sharp(Buffer.from(ajustado)).png().toBuffer();
              const temporario = cache + '.' + process.pid;
              await writeFile(temporario, png);
              await rename(temporario, cache);
              gerados++;
            }
            await copyFile(cache, destino);
            bytes += (await stat(destino)).size;
            noPacote.push({ nome: pastaNoPacote(`${base}-${tamanho}.png`), dados: await readFile(destino) });
          }
        }
        // Pacote: a chave é o conteúdo de cada arquivo, então só refaz quando a logo muda.
        noPacote.sort((a, b) => a.nome.localeCompare(b.nome));
        const chave = createHash('sha256').update('zip-v1|');
        for (const { nome, dados } of noPacote) chave.update(nome + '|').update(createHash('sha256').update(dados).digest('hex') + '|');
        const cachePacote = join(CACHE, chave.digest('hex') + '.zip');
        let pacoteNovo = false;
        if (!(await stat(cachePacote).catch((erro) => {
          if (erro.code !== 'ENOENT') throw erro;
        }))) {
          const temporario = cachePacote + '.' + process.pid;
          await writeFile(temporario, zip(noPacote));
          await rename(temporario, cachePacote);
          pacoteNovo = true;
        }
        await copyFile(cachePacote, join(pasta, PACOTE));
        const bytesPacote = (await stat(join(pasta, PACOTE))).size;
        logger.info(`${arquivos.length * TAMANHOS.length} PNGs, ${gerados} gerados, ${bytes} bytes; ${PACOTE} com ${noPacote.length} arquivos, ${bytesPacote} bytes${pacoteNovo ? ', gerado' : ', do cache'}; ${PACOTE_ICONES} com ${icones.length} ícones; em ${((performance.now() - inicio) / 1000).toFixed(3)} s`);
      },
    },
  };
}
