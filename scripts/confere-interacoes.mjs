// Regressões da rodada de QA de 9 dez 2026. Roda sobre o HTML do build.
import assert from 'node:assert/strict';
import { chromium } from 'playwright';
import { abrirSiteMontado } from './site-montado.mjs';

const { origem, servidor } = await abrirSiteMontado();
const navegador = await chromium.launch();
try {
  const contexto = await navegador.newContext({ viewport: { width: 320, height: 700 }, reducedMotion: 'reduce' });
  const pagina = await contexto.newPage();
  await pagina.goto(origem + '/agenda');
  const atalho = pagina.locator('.anos-nav a[href="#ano-2018"]');
  const evento = pagina.locator('#ano-2018 .linhas li').first();
  await atalho.click();
  assert(await evento.isVisible());
  await pagina.reload();
  assert(await evento.isVisible(), 'O ano precisa reabrir após recarregar.');
  assert.equal(await atalho.getAttribute('aria-current'), 'true');
  const nova = await contexto.newPage();
  await nova.goto(pagina.url());
  assert(await nova.locator('#ano-2018 .linhas li').first().isVisible(), 'O link compartilhado também abre o ano.');
  await nova.goto(origem + '/agenda#ano-2019');
  await nova.locator('#ano-2019[open]').waitFor();
  await nova.goBack();
  assert.equal(await nova.locator('.anos-nav [aria-current]').getAttribute('href'), '#ano-2018');
  await nova.close();

  await pagina.goto(origem + '/privacidade');
  await pagina.evaluate(() => document.fonts.ready);
  assert(await pagina.locator('h1').evaluate((titulo) => {
    const texto = document.createRange();
    texto.selectNodeContents(titulo);
    const { left, right } = texto.getBoundingClientRect();
    return left >= 0 && right <= document.documentElement.clientWidth;
  }), 'O título deve caber em 320 px.');

  for (const rota of ['/camarim', '/camarim/manual', '/camarim/espelho']) {
    await pagina.goto(origem + rota);
    assert(await pagina.getByRole('button', { name: /^Tema do camarim: .+/ }).isVisible(), rota);
  }

  await pagina.goto(origem + '/camarim');
  const seletor = pagina.getByRole('button', { name: /^Tema do camarim:/ });
  await seletor.click();
  const outroTema = pagina.locator('dialog[open] [data-vestir][aria-pressed="false"]').first();
  const nome = (await outroTema.textContent()).trim();
  await outroTema.click();
  await pagina.keyboard.press('Escape');
  assert(await pagina.getByRole('button', { name: 'Tema do camarim: ' + nome, exact: true }).isVisible());
  const cor = pagina.locator('button[data-copiar="#231f20"]:visible').first();
  // Só a área de transferência isolada desse contexto é usada.
  await contexto.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: origem });
  await cor.click();
  await pagina.getByRole('status').filter({ hasText: 'Copiado' }).waitFor();
  assert.equal(await pagina.evaluate(() => navigator.clipboard.readText()), '#231f20');
  await pagina.evaluate(() => navigator.clipboard.writeText('anterior'));
  const cdp = await contexto.newCDPSession(pagina);
  const { targetInfo } = await cdp.send('Target.getTargetInfo');
  for (const allowWithoutSanitization of [true, false]) {
    await cdp.send('Browser.setPermission', {
      origin: origem, browserContextId: targetInfo.browserContextId,
      permission: { name: 'clipboard-write', allowWithoutSanitization }, setting: 'denied',
    });
  }
  await cor.click();
  const falha = pagina.getByRole('status').filter({ hasText: 'Não foi possível copiar' });
  await falha.waitFor();
  assert.equal(await falha.locator('code').textContent(), '#231f20');
  await contexto.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: origem });
  assert.equal(await pagina.evaluate(() => navigator.clipboard.readText()), 'anterior');

  const projeto = origem + '/projetos/i-hate-remix';
  await pagina.goto(projeto);
  await pagina.locator('button[data-ano="2011"]').click();
  assert.equal(await pagina.locator('[data-painel]:visible').getAttribute('data-painel'), '2011');

  const semJs = await navegador.newPage({ javaScriptEnabled: false });
  await semJs.goto(projeto);
  const paineis = semJs.locator('[data-painel]');
  assert(await paineis.count() > 1);
  assert.equal(await semJs.locator('[data-painel]:visible').count(), await paineis.count());
  assert.equal(await semJs.locator('[data-filtro-anos]:visible').count(), 0);
  console.log('Ano da Agenda, Camarim, título e histórico com e sem JavaScript conferidos.');
} finally {
  await navegador.close();
  servidor.close();
}
