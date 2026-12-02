import { createServer } from 'node:http';
import { existsSync, readdirSync, statSync, createReadStream } from 'node:fs';
import { extname, join, normalize, resolve, sep } from 'node:path';

export async function abrirSiteMontado(dist = 'dist') {
  if (!existsSync(join(dist, 'index.html'))) throw new Error('Não achei o site gerado. Rode npm run build antes.');

  const paginas = [];
  const anda = (pasta, rota) => {
    for (const nome of readdirSync(pasta)) {
      const caminho = join(pasta, nome);
      if (statSync(caminho).isDirectory()) anda(caminho, rota + '/' + nome);
      else if (nome.endsWith('.html')) {
        const semExt = nome.slice(0, -5);
        if (rota === '' && semExt === '404') paginas.push('/nao-existe');
        else if (rota === '' && semExt === 'index') paginas.push('/');
        else paginas.push(rota + '/' + semExt);
      }
    }
  };
  anda(dist, '');
  paginas.sort();

  const TIPOS = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.woff2': 'font/woff2', '.ico': 'image/x-icon' };
  const raizDist = resolve(dist);
  const servidor = createServer((pedido, resposta) => {
    let rota = '/';
    try { rota = decodeURIComponent(new URL(pedido.url, 'http://x').pathname); } catch { /* fica a raiz */ }
    const alvo = normalize(join(raizDist, rota));
    let arquivo = null;
    if (alvo === raizDist || alvo.startsWith(raizDist + sep)) {
      for (const c of [alvo + '.html', alvo, join(alvo, 'index.html')]) if (existsSync(c) && statSync(c).isFile()) { arquivo = c; break; }
    }
    const achou = arquivo !== null;
    if (!achou) arquivo = join(raizDist, '404.html');
    resposta.writeHead(achou ? 200 : 404, { 'content-type': TIPOS[extname(arquivo).toLowerCase()] ?? 'application/octet-stream' });
    createReadStream(arquivo).pipe(resposta);
  });
  await new Promise((ok) => servidor.listen(0, '127.0.0.1', ok));
  return { paginas, servidor, origem: `http://127.0.0.1:${servidor.address().port}` };
}
