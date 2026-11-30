// Downloads transparentes, gerados dos SVGs oficiais sem rasterizar a prévia da página.
import { createHash } from 'node:crypto';
import { copyFile, mkdir, readFile, readdir, rename, stat, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const CACHE = 'node_modules/.astro/absurda-logos';
const TAMANHOS = [1000, 3000];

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
        await mkdir(CACHE, { recursive: true });
        let bytes = 0;
        let gerados = 0;
        for (const nome of arquivos) {
          const svg = await readFile(join(pasta, nome), 'utf8');
          const medidas = svg.match(/viewBox="[^ ]+ [^ ]+ ([\d.]+) ([\d.]+)"/);
          if (!medidas) throw new Error(`Não achei as medidas de ${nome}.`);
          const eixo = Number(medidas[1]) >= Number(medidas[2]) ? 'width' : 'height';
          const base = nome.slice(0, -4);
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
          }
        }
        logger.info(`${arquivos.length * TAMANHOS.length} PNGs, ${gerados} gerados, ${bytes} bytes em ${((performance.now() - inicio) / 1000).toFixed(3)} s`);
      },
    },
  };
}
