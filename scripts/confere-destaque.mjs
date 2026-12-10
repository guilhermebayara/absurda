// A Home é estática: o relógio do selo precisa tirar os ingressos vencidos e deixar a abertura
// e a lista de próximos eventos como ficariam no build seguinte. Adianta só o relógio da página,
// para conferir a troca de verdade sem esperar as festas de exemplo acabarem.
// Uso: WORKERS_CI_BRANCH=tst-destaque-fim npm run build && npm run confere:destaque
// Também aceita a prévia de teste: npm run confere:destaque -- https://tst-destaque-fim.festaabsurda.com
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { chromium } from 'playwright';
import { abrirSiteMontado } from './site-montado.mjs';

const exemplos = JSON.parse(readFileSync(new URL('../src/data/eventos-exemplo.json', import.meta.url), 'utf8'))
  .sort((a, b) => a.comecaEmHoras - b.comecaEmHoras);
const telas = [
  { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true },
  { viewport: { width: 1440, height: 900 } },
];
const navegador = await chromium.launch();
let montado;

try {
  const previa = process.argv[2];
  if (!previa) montado = await abrirSiteMontado();
  const origem = previa ?? montado.origem;
  const resposta = await navegador.newPage();
  const status = await resposta.request.get(new URL('/estado.json', origem).href);
  assert.ok(status.ok(), `O estado da prévia respondeu HTTP ${status.status()}.`);
  const estado = await status.json();
  await resposta.close();
  assert.equal(estado.exemplos?.ligado, true, 'Monte o site com uma branch de teste e sem token para testar os exemplos.');
  const geradoEm = Date.parse(estado.geradoEm);

  for (const tela of telas) {
    const contexto = await navegador.newContext({ ...tela, reducedMotion: 'reduce' });
    const pagina = await contexto.newPage();
    const erros = [];
    pagina.on('pageerror', (erro) => erros.push(erro.message));
    await pagina.clock.install({ time: geradoEm });
    await pagina.clock.pauseAt(geradoEm + 1000);
    await pagina.goto(origem, { waitUntil: 'domcontentloaded' });

    const paginaAgenda = await contexto.newPage();
    await paginaAgenda.goto(origem + '/agenda');

    const agenda = pagina.locator('[data-agenda-home]');
    const destaque = agenda.locator('.ev-destaque');
    const aviso = agenda.locator('[data-agenda-vazia]');
    const abertura = pagina.locator('.abertura');
    const selo = destaque.locator('.ev-selo');
    const rotulo = selo.locator('span');
    const temaVazio = await pagina.locator('[data-tema="sorteio"][data-reserva]').getAttribute('data-reserva');
    const temas = await agenda.evaluate((el) => [
      ...el.querySelectorAll('.ev-area'),
      ...Array.from(el.querySelectorAll('template[data-painel]'), (t) => t.content.querySelector('.ev-area')),
    ].map((painel) => painel.dataset.tema));
    assert.equal(temas.length, exemplos.length, 'Cada evento de exemplo precisa de um painel pronto.');
    assert.notEqual(temas[0], temas[1], 'Os dois primeiros exemplos precisam de cores diferentes.');

    async function confereEstado(i) {
      const vivos = exemplos.slice(i);
      assert.deepEqual(await paginaAgenda.locator('.proximos-grade .cartao-nome').allTextContents(), vivos.map(e => e.nome));
      assert.equal(await paginaAgenda.locator('[data-sem-proximos]').isVisible(), vivos.length === 0);
      const contagem = vivos.length === 0 ? 'Nenhuma data anunciada no momento' : vivos.length === 1 ? '1 data pela frente' : `${vivos.length} datas pela frente`;
      assert.equal(await paginaAgenda.locator('[data-contagem]').textContent(), contagem);
      const seguintes = vivos.slice(1, 4);
      const grandes = vivos.slice(0, seguintes.length === 1 ? 2 : 1);
      const cartoes = seguintes.length > 1 ? seguintes : [];
      const tema = temas[i] ?? temaVazio;
      assert.deepEqual(await agenda.locator('.ev-area:visible .ev-nome').allTextContents(), grandes.map((e) => e.nome));
      assert.deepEqual(await agenda.locator('.cartao:visible .cartao-nome').allTextContents(), cartoes.map((e) => e.nome));
      assert.equal(await agenda.locator('.seguintes:visible').count(), Number(cartoes.length > 0));
      assert.equal(await agenda.locator('a[href="/agenda"]:visible').count(), Number(vivos.length > 0));
      assert.equal(await aviso.isVisible(), vivos.length === 0);
      assert.equal(await abertura.getAttribute('data-tema'), tema, 'Tema preparado na abertura.');
      assert.equal(await pagina.evaluate(() => ['--fundo', '--texto', '--destaque']
        .map((cor) => document.documentElement.style.getPropertyValue(cor)).join('|')), tema, 'Tema aplicado na página.');
      for (const exemplo of exemplos.slice(0, i)) {
        assert.equal(await agenda.locator(`a[href="${exemplo.url}"]:visible`).count(), 0, `Ingresso vencido: ${exemplo.nome}`);
      }
    }

    await confereEstado(0);
    assert.equal(await rotulo.textContent(), 'Acontecendo agora');
    for (let i = 0; i < exemplos.length; i++) {
      const fim = Number(await selo.getAttribute('data-termino'));
      await destaque.locator('.ev-botao').evaluate((botao) => botao.focus({ preventScroll: true }));
      const y = await pagina.evaluate(() => scrollY);
      await pagina.clock.fastForward(fim + 1 - await pagina.evaluate(() => Date.now()));
      await confereEstado(i + 1);
      const alvo = i + 1 < exemplos.length ? destaque.locator('.ev-nome') : aviso.locator('.t-grande');
      assert.equal(await alvo.evaluate((el) => el === document.activeElement), true, 'O foco acompanha o destaque.');
      assert.equal(await pagina.evaluate(() => scrollY), y, 'A troca de foco não rola a página.');

      if (i + 1 < exemplos.length) {
        assert.equal(await rotulo.textContent(), 'Próximo evento');
        const comeco = Number(await selo.getAttribute('data-comeco'));
        await pagina.clock.fastForward(comeco - await pagina.evaluate(() => Date.now()));
        assert.equal(await rotulo.textContent(), 'Acontecendo agora');
      }
    }

    // Uma aba que já abre depois das festas também precisa se acertar de saída.
    await pagina.reload({ waitUntil: 'domcontentloaded' });
    await paginaAgenda.reload();
    await confereEstado(exemplos.length);
    assert.deepEqual(erros, []);
    await contexto.close();
    console.log(`${tela.viewport.width} px: destaque, fila, painel único, aviso, cor e foco conferidos.`);
  }

  const semJs = await navegador.newPage({ javaScriptEnabled: false, reducedMotion: 'reduce' });
  await semJs.goto(origem, { waitUntil: 'domcontentloaded' });
  assert.equal(await semJs.locator('.ev-destaque .ev-nome').textContent(), exemplos[0].nome);
  assert.equal(await semJs.locator('.seguintes .cartao:visible').count(), 3);
  assert.equal(await semJs.locator('[data-agenda-vazia]').isVisible(), false);
  console.log('Sem JavaScript: fica a agenda do build.');
} finally {
  await navegador.close();
  montado?.servidor.close();
}
