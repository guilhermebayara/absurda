# Manutenção mensal

Checklist da tarefa agendada que olha o site uma vez por mês. Roda no primeiro domingo do mês, às
16h47 de Brasília, a partir de 3 jan 2027, na nuvem, com o Sonnet, **só leitura**, num clone novo da
`main`, sem os tokens do Shotgun e do Sympla e sem acesso à Cloudflare. Segue este arquivo na ordem e
devolve um relatório (formato no fim). Depois de 10/12 o repositório volta a ser privado.

## Regras da tarefa

- **Só lê e relata.** Não faz commit, não abre PR, não dispara workflow, não escreve em nenhum serviço,
  não muda nada no repositório. O build e os testes escrevem dentro do clone (`dist/`, `node_modules/`,
  `.guarda-producao.json`): o clone se joga fora no fim.
- **Não separa defeito de decisão e não propõe correção.** Diz o que viu, com a evidência. Quem decide
  o que fazer é a gestão (conversa do Gui).
- **Um passo que falha não interrompe os outros.** Anote e siga. Falha do ambiente (sem rede, pacote
  que não baixa, navegador que não abre, API que recusa) não é aviso do site: vai para "não deu para
  conferir", com o motivo.
- **Gravidade só em aviso e nota**, na escala do fim deste arquivo.
- Ferramentas usadas: `git`, `node` 22, `npm`, `curl`, `gh` (autenticado, com leitura do repositório e
  do Actions). Trabalhe numa pasta temporária. Duração: uns 20 minutos, dos quais 8 são dos testes de
  navegador.

## Preparação

```bash
gh repo clone guilhermebayara/absurda manutencao -- --branch main
cd manutencao
git log -1 --format='%h %cs %s'
npm ci
```

Clone inteiro, sem `--depth`: o `confere:arquivo` lê as mensagens dos commits. O hash e a data do último
commit abrem o relatório.

## 1. Testes da `main`

```bash
npm run build 2>&1 | tail -60
cat .guarda-producao.json
npm run confere:arquivo
```

O build já roda o `confere:icones` (manifesto da família de ícones contra os arquivos). Confira também
que o manifesto publicado é o do repositório (a versão e o hash têm de ser iguais):

```bash
curl -s https://festaabsurda.com/marca/icones/manifesto.json | head -c 300; echo
head -c 300 public/marca/icones/manifesto.json; echo
```

Os seis de navegador, um depois do outro (não em paralelo: o `confere:barra` mede quadros):

```bash
for t in calmo parede contraste foco barra pilha; do
  npm run -s confere:$t > $t.log 2>&1; echo "confere:$t exit=$?"; tail -3 $t.log
done
```

O código de saída (`exit=0`) decide; as três últimas linhas são a evidência. Se o Chromium não abrir,
`npx playwright install --with-deps chromium`. `confere:barra` e `confere:pilha` precisam também do
WebKit: `npx playwright install --with-deps webkit` (instala bibliotecas do sistema com apt, então
pede root). Se o navegador não instalar, os testes que dependem dele vão para "não deu para conferir".
Tempos de referência (ensaio de 5 dez 2026): build 45 s, calmo 2 min, contraste 3 min, foco 1 min,
barra 1 min, pilha 40 s, parede 2 s.

O estado do check "Workers Builds" do último commit da `main`:

```bash
gh api "repos/guilhermebayara/absurda/commits/main/check-runs?per_page=100" \
  --jq '.check_runs[]|select(.app.slug=="cloudflare-workers-and-pages")|[.name,.status,.conclusion,.completed_at]|@tsv'
```

Commit só de `notas/`, `CLAUDE.md` e `README.md` não gera build na Cloudflare (build watch paths), e
então o check não existe. Nesse caso volte nos commits (`gh api "repos/guilhermebayara/absurda/commits?sha=main&per_page=15" --jq '.[].sha'`)
e leia o check do primeiro que tiver um "Workers Builds".

As rodadas do mês do alarme e da agenda saem do item 6 (mesmo comando, mesma janela).

**Aviso** (gravidade entre parênteses):
- `npm run build` ou qualquer conferência rápida falhando (3).
- Qualquer teste de navegador falhando (3).
- `confere:arquivo` falhando (1: histórico de eventos alterado).
- `.guarda-producao.json` com `situacao` `aviso` ou `falha` (1, se a linha impressa diz que evento ou
  capa do ar sumiu ou mudou; 3 nos outros casos). `sem-referencia` não é aviso: vai para "não deu para
  conferir" (produção fora do ar ou sem rede).
- "Workers Builds" com conclusão diferente de `success` (3).
- `Alarme do histórico` com rodada `failure` no mês (1). Se tocou, o histórico mudou na `main` sem a
  marca `[arquivo-editado]`.
- `Atualiza a agenda` sem rodar ou falhando por mais de três dias seguidos (3). O item 6 calcula o
  maior intervalo.

**Como o build se comporta sem os tokens, e o que isso muda na leitura:**
- Sem `SHOTGUN_TOKEN`, `SHOTGUN_ORGANIZER_ID` e `SYMPLA_TOKEN`, o site monta só com o histórico
  arquivado. O `dist/estado.json` sai com `shotgun.ligado: false`, `sympla.ligado: false` e
  `total.proximos: 0`. É o esperado aqui, não é aviso. O estado do Shotgun na produção se lê no
  item 4.
- Sem variável de branch (`WORKERS_CI_BRANCH`), a guarda da produção fica em modo **aviso**: nunca
  falha o build, só escreve o resultado. Por isso o build verde não basta: leia `situacao` em
  `.guarda-producao.json`. A trava de verdade (falhar) só existe no build da Cloudflare, na `main` e
  na homologação, e esta tarefa não a vê.
- Sem variável de branch também não entram eventos de exemplo, e o `confere:exemplos` confirma isso.
- Os testes de navegador exercitam as páginas **sem evento futuro**: o estado da Agenda e da Home
  vazias, as capas do histórico. Cartão de evento futuro, selo "acontecendo agora" e capa remota do
  Shotgun não passam por eles. O que acontece com o evento futuro de verdade se lê pelo item 4, na
  produção.
- `confere:agenda` diz "os N eventos do arquivo aparecem na página" com N um a menos que a guarda
  (os de `FORA_DA_AGENDA` ficam de fora de propósito).

## 2. Dependências

```bash
npm outdated
npm audit --audit-level=high; echo "audit exit=$?"
```

- **Aviso:** `npm audit` com falha conhecida alta ou crítica (`exit=1`). Gravidade 2.
- **Nota:** versão principal nova do Astro, do Playwright ou do sharp (`Latest` com o número principal
  maior que o `Current`; em versão 0.x, a mudança do segundo número vale como principal). Gravidade 4,
  sem pressa. Atualização de patch ou minor não é nota. As demais dependências só aparecem na evidência.
- O Playwright está fixo em `1.63.0` no `package.json` (a chave do cache dos navegadores no
  `confere-site.yml` usa a versão). Diga a versão nova que o `npm outdated` mostra, e nada além.

## 3. Links quebrados

Os links internos (endereços, âncoras e imagens do próprio site) já estão no `confere:links`, dentro do
build do item 1. Os externos, das páginas publicadas (parcerias, equipe, projetos, agenda, sobre,
redes), saem do sitemap da produção:

```bash
mkdir paginas
curl -s https://festaabsurda.com/sitemap.xml | grep -o '<loc>[^<]*' | sed 's/<loc>//' > urls.txt
i=0; while read u; do i=$((i+1)); curl -s -m 30 "$u" -o paginas/$i.html; done < urls.txt
cat paginas/*.html | grep -o 'href="https\?://[^"]*"' | sed 's/href="//;s/"$//' \
  | grep -v '^https\?://festaabsurda.com' | sort -u > externos.txt
wc -l urls.txt externos.txt
cat externos.txt | xargs -P 6 -I{} sh -c 'c=$(curl -s -o /dev/null -m 20 -L -A "Mozilla/5.0 (verificador mensal)" -w "%{http_code}" "{}"); h=$(echo "{}" | sed -E "s#https?://([^/]+).*#\1#"); echo "$c $h {}"' > status.txt
awk '{print $1,$2}' status.txt | sort | uniq -c | sort -rn
grep -vE '^(200|429|403) ' status.txt        # o que precisa de atenção
grep -E '^(429|403) ' status.txt | awk '{print $2}' | sort | uniq -c   # sem verificação, por host
```

Em torno de 480 endereços e uns 50 segundos. Hosts que **recusam visita automática**: `shotgun.live`
(429), `www.instagram.com`, `instagram.com` e `ig.me` (429), `*.pixieset.com` (403). A resposta 429 ou
403 desses hosts não diz nada sobre o link.

- **Aviso:** 404, 410 ou domínio que não responde (`curl` com `000`, ou erro de DNS ou de conexão) em
  qualquer host. Gravidade 3.
- **Nota:** 429 ou 403 de host que recusa visita automática, contando quantos endereços ficaram sem
  verificação. Gravidade 4.
- Outros códigos (5xx, 401, redirecionamento que termina em página de erro): nota, com o código.

## 4. Links de ingresso

Pela produção: `/estado.json` (estado do Shotgun e campo `guarda`) e os cartões de "Próximos" da
`/agenda`. Salve como `ingresso.mjs` e rode com `TZ=America/Sao_Paulo node ingresso.mjs`:

```js
const BASE = 'https://festaabsurda.com';
const meses = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'];
const agora = new Date();
const estado = await (await fetch(`${BASE}/estado.json`)).json();
console.log('estado.json:', JSON.stringify({ shotgun: { ligado: estado.shotgun?.ligado, erro: estado.shotgun?.erro, futuros: estado.shotgun?.futuros }, sympla: { ligado: estado.sympla?.ligado, erro: estado.sympla?.erro }, total: estado.total, guarda: estado.guarda?.situacao, geradoEm: estado.geradoEm }));
const html = await (await fetch(`${BASE}/agenda`)).text();
const cartoes = [...html.matchAll(/<article class="cartao".*?<\/article>/gs)].map((m) => m[0]);
console.log(`cartões em Próximos: ${cartoes.length} (o estado diz ${estado.total?.proximos})`);
for (const c of cartoes) {
  const nome = c.match(/cartao-nome[^>]*>(.*?)<\/h/s)?.[1].replace(/<[^>]+>/g, '').trim();
  const quando = c.match(/cartao-quando[^>]*>(.*?)<\/p>/s)?.[1].trim();
  const link = c.match(/href="([^"]+)"/)?.[1];
  const obs = [];
  if (!link) obs.push('SEM LINK');
  else if (!/^https:\/\/(shotgun\.live|www\.sympla\.com\.br)\//.test(link)) obs.push('LINK FORA DO SHOTGUN E DO SYMPLA');
  const p = quando?.match(/(\d+) (\w{3}), (\d+)h(\d*)/);
  if (p) {
    const [, dia, mes, h, m] = p;
    const datas = [-1, 0, 1].map((d) => new Date(agora.getFullYear() + d, meses.indexOf(mes), +dia, +h, +(m || 0)));
    const inicio = datas.sort((a, b) => Math.abs(a - agora) - Math.abs(b - agora))[0];
    if (inicio.getTime() + 8 * 3600e3 < agora.getTime()) obs.push('JÁ PASSOU');
  } else obs.push('DATA ILEGÍVEL');
  let status = '-';
  if (link) { try { status = (await fetch(link, { headers: { 'user-agent': 'Mozilla/5.0 (verificador mensal)' } })).status; } catch { status = 'sem resposta'; } }
  console.log(`${nome} | ${quando} | ${link} | HTTP ${status}${obs.length ? ' | ' + obs.join('; ') : ''}`);
}
```

"JÁ PASSOU" segue a regra de `jaAcabou` sem hora de término na página: oito horas depois do começo. O
Shotgun responde 429 a visita automática: não é problema do link, e o relatório diz que o endereço
não pôde ser aberto (a forma `https://shotgun.live/events/<nome>` é o que se confere).

- **Aviso:** `shotgun.ligado` falso ou com `erro` (3); cartão sem link (3); link fora do Shotgun e do
  Sympla (3); festa que já passou ainda em "Próximos" (4); `guarda.situacao` diferente de `ok` (1, se
  a guarda acusa evento ou capa do histórico alterado; 3 nos outros casos); número de cartões diferente
  de `total.proximos` (3); `estado.json` ou `/agenda` sem resposta (3).
- Cartão cujo link responde 404 ou 410 também é aviso (3).
- **Nota (4):** `sympla.erro` preenchido (o token do Sympla está fora de uso e o site segue com o
  histórico arquivado; o campo diz o que a plataforma respondeu); "Próximos" vazio com `shotgun.ligado`
  verdadeiro (pode ser entressafra, só relate); `geradoEm` com mais de 7 dias (o robô diário deveria
  ter pedido um build).

## 5. Peso das páginas

```bash
npm run mede:leveza -- paginas > paginas.log 2>&1
sed -n '/^Peso (KB/,/^$/p' paginas.log
```

Mede as vinte combinações de página e tela na produção, com o Chromium (uns 90 s). A tabela sai em
KB transferidos, "abertura / depois de rolar". Compare a coluna **Total** com a seção 2 de
`notas/leveza-auditoria.md` (mesmas páginas, mesmas telas: celular 390 x 844 a 3x e desktop 1440 x 900),
na abertura e, onde a referência tem dois números, também depois de rolar. Se `mede:leveza` não
rodar, diga que não rodou (item "não deu para conferir"). O comando equivalente à mão é
`curl -s -o /dev/null -H 'accept-encoding: gzip, br' -w '%{size_download}' <endereço>` para cada arquivo
da página, mas ele não conta o que o navegador pede depois da abertura.

Script de terceiro em qualquer página (o `static.cloudflareinsights.com` saiu em 23 nov):

```bash
grep -ho '<script[^>]*src="[^"]*"' paginas/*.html | grep -E 'src="(https?:)?//'
grep -l 'cloudflareinsights' paginas/*.html
```

(Usa a pasta `paginas/` do item 3.) Sem saída nas duas linhas é o esperado. A coluna "Outros domínios" da
tabela lista só imagens (`assets.shotgun.live`, `images.sympla.com.br`).

Os limites da conta ("Leveza" no CLAUDE.md) valem também aqui: nada pode fazer uma requisição cair no
Worker.

```bash
grep -nE '"main"|run_worker_first' wrangler.jsonc; ls public | grep -i worker
```

- **Aviso:** página com Total mais de 20% acima da referência, em qualquer tela e momento (4), dizendo
  os dois números. Script de terceiro em qualquer página (2). `main` ou `run_worker_first` no
  `wrangler.jsonc`, ou `_worker.js` em `public/` (4).
- **Nota:** página 20% abaixo da referência ou mais (o que ficou mais leve também se registra),
  gravidade 4. A referência é a de 23 nov 2026: o peso muda com o número de eventos futuros e com as
  correções de leveza que vieram depois dela, e quem atualiza a referência é a gestão.

## 6. Minutos do Actions

Soma a duração das rodadas do **mês anterior** pelo histórico do Actions (os minutos do Workers Builds
na Cloudflare ficam fora: a tarefa não alcança a conta). Cada rodada conta no mínimo um minuto, e o
GitHub arredonda cada trabalho para cima.

```bash
INI=$(date -d "$(date +%Y-%m-01) -1 month" +%F); FIM=$(date +%Y-%m-01)   # mês anterior, UTC
REPO=guilhermebayara/absurda
for p in 1 2 3 4 5 6 7 8 9 10; do
  gh api "repos/$REPO/actions/runs?per_page=100&page=$p&created=$INI..$FIM" \
    --jq '.workflow_runs[]|[.name,.event,.conclusion//"em andamento",.run_started_at,.updated_at]|@tsv'
done > runs.tsv
wc -l runs.tsv
node analisa.mjs "$INI" "$FIM"
```

`analisa.mjs`, na mesma pasta (lê `runs.tsv`):

```js
import { readFileSync } from 'node:fs';
const [ini, fim] = process.argv.slice(2);
const rodadas = readFileSync('runs.tsv', 'utf8').trim().split('\n').filter(Boolean).map((l) => l.split('\t'));
const por = {};
for (const [nome, , , a, b] of rodadas) {
  const min = Math.max(1, Math.ceil((Date.parse(b) - Date.parse(a)) / 60000));
  por[nome] ??= { n: 0, min: 0 }; por[nome].n++; por[nome].min += min;
}
let total = 0;
for (const [k, v] of Object.entries(por)) { total += v.min; console.log(`${k.padEnd(26)} ${String(v.n).padStart(4)} rodadas ${String(v.min).padStart(5)} min`); }
console.log(`${'TOTAL'.padEnd(26)} ${String(rodadas.length).padStart(4)} rodadas ${String(total).padStart(5)} min  (metade do plano: 1000)`);
console.log('\nRodadas que não terminaram em success:');
for (const r of rodadas.filter((r) => r[2] !== 'success')) console.log(' ', r.slice(0, 4).join(' | '));
const dia = (s) => Date.parse(s.slice(0, 10)) / 86400000;
const dias = [...new Set(rodadas.filter((r) => r[0] === 'Atualiza a agenda' && r[2] === 'success').map((r) => dia(r[3])))].sort((x, y) => x - y);
let maior = 0, ant = dia(ini) - 1;
for (const d of [...dias, dia(fim)]) { maior = Math.max(maior, d - ant); ant = d; }
console.log(`\nAtualiza a agenda: ${dias.length} dias com rodada em sucesso; maior intervalo entre uma e outra: ${maior} dias (aviso se passar de 3)`);
const ESPERADO = { 'Atualiza a agenda': ['schedule', 'workflow_dispatch'], 'Alarme do histórico': ['push'], 'Confere o site': ['workflow_dispatch'], 'Escalações dos eventos': ['workflow_dispatch', 'push'] };
const dd = (Date.parse(fim) - Date.parse(ini)) / 86400000;
console.log('\nFluxo x gatilho (fora do esperado em "Leveza" = aviso):');
const cont = {};
for (const [nome, ev] of rodadas) cont[`${nome} | ${ev}`] = (cont[`${nome} | ${ev}`] ?? 0) + 1;
for (const [k, n] of Object.entries(cont).sort()) {
  const [nome, ev] = k.split(' | ');
  const fora = !ESPERADO[nome] ? 'FLUXO FORA DA LISTA' : !ESPERADO[nome].includes(ev) ? 'GATILHO FORA DO ESPERADO' : (nome === 'Atualiza a agenda' && ev === 'schedule' && n > dd) ? `MAIS DE UMA POR DIA (${dd} dias)` : '';
  console.log(`  ${k}: ${n} ${fora}`);
}
```

O que cada fluxo deve fazer (motivos em "Leveza" no CLAUDE.md): `atualiza-agenda.yml` uma vez por dia
(agendamento) mais botão; `alarme-arquivo.yml` só em push na `main` (e fora de commit de documentação);
`confere-site.yml` só pelo botão; `escalacoes.yml` só pelo botão ou quando o próprio script muda. As
rodadas de `Atualiza a agenda` que o GitHub atrasa ou pula são normais (o intervalo máximo é a medida).

- **Aviso:** total acima de **1.000 minutos** no mês, metade dos uns 2.000 do plano privado (4);
  fluxo ou gatilho fora do esperado, ou mais de uma rodada agendada por dia (4); mais de três dias sem
  rodada de `Atualiza a agenda` com sucesso (3, e conta também no item 1).
- Rodadas `cancelled` do `Confere o site` (botão apertado de novo cancela a anterior) são nota (4), com
  quantas foram.

## 7. Documentos coerentes com o código

`CLAUDE.md`, `notas/decisoes.md` e `notas/a-fazer.md` contra o código. Salve como `docs.mjs` e rode na
raiz do clone:

```js
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { execSync } from 'node:child_process';
const docs = ['CLAUDE.md', 'notas/decisoes.md', 'notas/a-fazer.md'];
const texto = Object.fromEntries(docs.map((d) => [d, readFileSync(d, 'utf8')]));
const scripts = JSON.parse(readFileSync('package.json', 'utf8')).scripts;
const citado = new Set();
for (const d of docs) {
  for (const m of texto[d].matchAll(/npm run ([a-z:\-]+)/g)) if (!scripts[m[1]]) citado.add(`${d}: npm run ${m[1]}`);
  for (const m of texto[d].matchAll(/\b((?:scripts|src\/[a-z\/\-]+|\.github\/workflows)\/[A-Za-z0-9_.\-\/]+\.(?:mjs|yml|ts|astro|json|md))\b/g)) if (!existsSync(m[1])) citado.add(`${d}: ${m[1]}`);
}
console.log('Citado nos documentos e não existe:', citado.size ? '\n  ' + [...citado].join('\n  ') : 'nada');
const claude = texto['CLAUDE.md'];
const semDoc = [...Object.keys(scripts).filter((k) => !['dev', 'preview', 'check', 'build'].includes(k) && !claude.includes(k)),
  ...readdirSync('.github/workflows').filter((w) => !claude.includes(w))];
console.log('Script do package.json ou fluxo sem menção no CLAUDE.md:', semDoc.length ? semDoc.join(', ') : 'nada');
const fontes = 'package.json astro.config.mjs .github scripts src CLAUDE.md notas';
const orfaos = readdirSync('scripts').filter((f) => f.endsWith('.mjs')).filter((f) => {
  const n = execSync(`grep -rl --exclude-dir=node_modules -F "${f}" ${fontes} || true`, { encoding: 'utf8' }).split('\n').filter((x) => x && x !== `scripts/${f}`);
  return n.length === 0;
});
console.log('scripts/*.mjs que ninguém chama nem cita:', orfaos.length ? orfaos.join(', ') : 'nada');
const briefs = readdirSync('notas/briefs').filter((f) => f.endsWith('.md')).filter((f) => !(texto['notas/a-fazer.md'] + claude).includes(f));
console.log('Briefs que nem a-fazer.md nem CLAUDE.md citam:', briefs.length ? briefs.join(', ') : 'nada');
const aConstruir = texto['notas/a-fazer.md'].split(/^## A construir$/m)[1]?.split(/^## /m)[0] ?? '';
console.log('\nItens de "A construir" (leia cada um e procure no código se já existe):');
for (const l of aConstruir.split('\n').filter((l) => l.startsWith('- '))) console.log('  ' + l.slice(0, 110));
```

Os itens de "A construir" a script só lista: para cada um, leia o texto (e o brief, se citar um) e
procure no código o que ele pede (arquivo, função, classe ou comportamento citado). Item cujo resultado
já está no código é "feito mas ainda na lista". Também leia, nas seções citadas nos três documentos,
cada `npm run` e cada caminho que o script não pegou (nomes de conferência escritos por extenso, regras
de `Base.astro`) e veja se existem no código.

A `main` pode estar atrás da `homologa` na documentação (a documentação vai direto para a
`homologa` e chega à `main` em rodadas). O que a `homologa` tem a mais e a `main` ainda não tem não é
divergência: `git fetch -q origin homologa && git diff --stat origin/main origin/homologa -- notas CLAUDE.md`
mostra o tamanho da diferença. Registre como nota, e só trate como aviso o que faria uma sessão errar
mesmo com a rodada feita.

- **Aviso:** script, conferência, fluxo ou caminho citado que não existe (4); item de "A construir"
  que o código já entrega, ou regra do CLAUDE.md que o código contradiz, de um jeito que levaria uma
  sessão a refazer ou desfazer trabalho (4).
- **Nota:** conferência ou fluxo que existe sem estar descrito; brief sem item vivo; divergência de
  detalhe (número, data, nome) que não induz a erro. Gravidade 4.

## Gravidade

Escala de quatro níveis, a mesma dos outros projetos do Gui:

1. **Perda ou vazamento de dado.** Histórico de eventos ou capa alterado ou apagado; dado pessoal
   exposto.
2. **Segurança.** Falha conhecida alta ou crítica em dependência; script de terceiro no site.
3. **Quebra visível.** O site, o build ou a agenda deixam de funcionar para quem usa ou para quem
   publica: build vermelho, teste de navegador falhando, link de ingresso ou de página quebrado, agenda
   parada.
4. **Cosmético e dívida.** Peso acima da referência, documento defasado, versão nova sem pressa,
   fluxo rodando mais do que o motivo pede.

## Formato do relatório

A resposta da tarefa. Abre com o hash e a data do commit da `main` que foi conferido e a data da
rodada. Depois, uma tabela, uma linha por item (e uma por aviso ou nota que mereça linha própria):

| Item | Estado (ok, aviso, nota) | Gravidade | Evidência |
| --- | --- | --- | --- |

- **Estado:** `ok`, `aviso` ou `nota` (o que o item define). Gravidade `-` quando o estado é `ok`.
- **Evidência:** o comando exato e a linha de saída que decide, ou o endereço completo e clicável
  (por exemplo `https://festaabsurda.com/estado.json`, `https://github.com/guilhermebayara/absurda/actions`).
  Aviso sem evidência não vale.

Depois da tabela, a seção **"Não deu para conferir"**: cada passo que não rodou, com o motivo (rede,
instalação, navegador, permissão da API). Termina aí. A tarefa não separa defeito de decisão e não
propõe correção.

## Antes de cada festa (fora da rodada mensal)

Conferir a agenda e os links de ingresso como no item 4, com a mesma saída e o mesmo relatório (só
essa linha). Pela produção, sem clone: basta o `ingresso.mjs`.

## Acesso que a tarefa precisa

- Rede para `github.com`, `registry.npmjs.org`, `festaabsurda.com` (produção), `shotgun.live`,
  `www.sympla.com.br`, `www.flickr.com`, `www.instagram.com` e os outros hosts dos links externos,
  e para o download dos navegadores do Playwright (`cdn.playwright.dev` e espelhos) e dos pacotes
  do sistema (apt) para o WebKit.
- `gh` autenticado com leitura do repositório `guilhermebayara/absurda` (privado depois de 10/12)
  e do Actions (`actions: read`, para `actions/runs`) e dos check runs (`checks: read`).
- Nenhum segredo de escrita. Sem Cloudflare, sem Shotgun, sem Sympla.
