# A fazer

O que falta construir ou corrigir no site. É a lista de trabalho do Claude Code; o que só o Gui e o
Ed podem dar (textos, fotos, datas) fica na planilha "Pendências do site", no Drive.

Como usar:

- "A construir" é o que já foi decidido e ainda não existe, com detalhe para uma sessão construir sem
  a conversa. A sessão só constrói os itens nomeados no prompt dela.
- **Item pequeno fica inteiro aqui. Item grande ganha um brief à parte em `notas/briefs/`** (decisão
  do Gui, 18 nov 2026), e aqui fica só um parágrafo curto apontando para ele. Item grande é o que
  pede mais de uma sessão, conceito com parada ou muitas regras novas. Quando o item termina, as
  regras vão para o `CLAUDE.md` e o brief é apagado no mesmo PR (fica no histórico do git). Brief de
  item engavetado fica guardado.
- "Esperando" só anda quando a pessoa indicada responder.
- Ao terminar um item, a sessão o apaga daqui no mesmo PR e escreve a regra na seção do assunto no
  `CLAUDE.md`. Se houve decisão, registra em `notas/decisoes.md`.

## A construir

- **Ações sociais em construção (Gui, 5 dez 2026, [GUI-18](https://linear.app/gui-bayara/issue/GUI-18/acoes-sociais-ativo-sem-foto-e-sem-links)).** O cartão e a página de `acoes-sociais` ficam marcados como "em construção" até ter foto e links. Vai junto da próxima thread que mexer em projetos; a decisão entra em `notas/decisoes.md` nela. (Peso: espera.)
- **Conferência da capa que acompanha o cursor ([GUI-21](https://linear.app/gui-bayara/issue/GUI-21/conferir-capa-da-previa-nunca-maior-que-o-dobro-da-caixa)).** A regra já está no CLAUDE.md ("Capas que acompanham o cursor": a maior versão até o dobro da largura da caixa); falta a conferência automática que falha se a capa pedida passar disso. Veio da ABS-3. Entra quando o `EspiaCursor.astro` for mexido de novo. (Peso: espera.)
- `estado.json` com o hash do commit. Hoje traz só `commitNoAr: main`, e a rodada confirma a publicação pelo `situacao: ok` depois do push. Entra quando o `estado.json` ou a guarda forem mexidos de novo. (Peso: espera; achado da ABS-29.)

Não fazer agora: **e-mail de contato.** O Gui pausou; ainda decide quais formas de contato o site
oferece. Não acrescentar e-mail nem o pix do trio ao site.

## Esperando o Gui

Estas perguntas estão na planilha "Pendências do site". Quando a
resposta chegar lá, o item vira trabalho:

- **Ícones de rede na página de pessoa ([GUI-203](https://linear.app/gui-bayara/issue/GUI-203/icones-de-rede-na-pagina-de-pessoa)).** a) links em texto, sem ícone, como hoje; b) ícone ao lado do texto; c) só o ícone, com nome acessível.
- **Programação da Parada fora de 2020 e 2021 ([GUI-17](https://linear.app/gui-bayara/issue/GUI-17/parada-programacao-a-mao-so-em-2020-e-2021)).** a) a dos outros anos mora na Agenda e a página aponta para ela; b) escrever à mão, como em 2020 e 2021. Adiada pelo Gui em 5 dez 2026.
- **Regras da logo ([GUI-19](https://linear.app/gui-bayara/issue/GUI-19/regras-da-logo)).** Uso de cada desenho, área de proteção, tamanho mínimo, o que não fazer. Destrava o manual de marca, abaixo.
- **Manual de marca completo (ideia do Gui, 26 nov 2026).** A parte Marca do `/camarim` vira o
  manual de marca da @bsurda, com todas as regras que a marca precisa. Dois formatos do mesmo
  conteúdo: um PDF bem institucional, para baixar (a criar), e a própria página como versão do manual
  no estilo do site. Depende das regras que o Gui vai definir (quando usar cada versão da logo, área de
  proteção, tamanho mínimo, o que não fazer, CMYK e Pantone das duas cores se o PDF precisar, tipografia e tom de voz como partes do manual, e o resto que entrar) e da parte Marca já no ar. Também é do Gui a imagem de compartilhamento do link do camarim. Quando
  as regras chegarem, vira brief.

- **Parcerias: o que ainda falta da planilha.** Pessoas por edição, "Como uma marca entra" (as
  propostas novas), o caso Xeque Mate, fotos dos casos e logos.
- **Página do Gui: parte de baixo.** Depende do documento piloto "Sua página no site da @bsurda: Gui
  Bayara" preenchido. Montar numa branch de teste primeiro.
  A lista de sets sai da aba "Sets do Gui" da planilha, que já tem a IHR especial Rock in Rio
  (06/07/2017, Studio Bar).
- **WIG: WhatsApp de produção.** O Gui confirma com o Rafa se o número é público.
- **WIG: loja de merch.** Só entra se o Gui pedir.

## Esperando outras pessoas

- **WIG: o que falta do Rafa e da Charlotte.** O Rafa respondeu as partes 1, 2, 3 e quase toda a 5
  (19 nov 2026). Faltam: fotos de capa e dos projetos, Arraiá das Piranhas (se entra, edições,
  parceiros), edições com a @bsurda, eventos antes de 2023, e a leitura da Charlotte (crédito do
  CHRONUS, "filha da patroa" para a Joanna, balé). Documento no Drive: `10_site/3_Projetos/wig/Página da WIG no
  site da @bsurda: o que precisamos de você`.
- **WIG: Mariconight.** Espera a Charlotte dizer se é da WIG ou só dela (15 edições no doc).
- **WIG: datas de 19 a 24/11/2026.** Conferir com o Rafa se aconteceram, incluindo o Tela Tuck
  de 24/11. O documento é de 23/11.
- **WIG: fotos novas do elenco (2027).** Quando chegarem, tirar o adesivo "New Girl" da Guta (campo
  `adesivo` em `src/data/wig.json`) e rever o crédito das fotos.
- **WIG: crachás do balé.** Se a Charlotte quiser.
- **WIG: próximos eventos na página.** Depende de a Charlotte liberar um acesso ao Shotgun dela.
- **Agenda: sessão no painel do Sympla.** Com o Ed logado, para conferir eventos que a página pública
  não mostra.

## Do Linear (lido em 7 dez 2026)

O Linear está em teste desde 7 dez 2026: só leitura, sem issue nova e sem mover issue. Isto é o que
estava em Backlog e em Todo no projeto "@bsurda", uma linha por issue, com o estado conferido no
repositório. A fila de verdade são as seções acima.

- [GUI-376](https://linear.app/gui-bayara/issue/GUI-376/abs-32-rodada-da-homologa-para-a-main-arroba-e-anel), ABS-32, rodada da homologa para a main (Arroba e anel). Andando: o PR #37 já entrou na homologa (6 dez 2026); falta o confere-site.yml verde e o ok do Gui. Cuida a thread da rodada.
- [GUI-375](https://linear.app/gui-bayara/issue/GUI-375/juntar-o-pr-37-anel-e-disparar-o-confere-siteyml-na-homologa), juntar o PR #37 e disparar o confere-site.yml. Metade feita: o #37 entrou; o disparo na homologa segue com o Gui. O passo "avisar o chat da @bsurda" ficou velho.
- [GUI-23](https://linear.app/gui-bayara/issue/GUI-23/limpeza-da-bsurda), limpeza. Os itens ainda abertos estão em "Limpeza", abaixo.
- [GUI-203](https://linear.app/gui-bayara/issue/GUI-203/icones-de-rede-na-pagina-de-pessoa), ícones de rede na página de pessoa. Decisão do Gui; a família já existe, então dá para responder. O "como responder" da issue (chat, prévia da ABS-14) ficou velho.
- [GUI-17](https://linear.app/gui-bayara/issue/GUI-17/parada-programacao-a-mao-so-em-2020-e-2021), programação da Parada fora de 2020 e 2021. Decisão do Gui, adiada em 5 dez 2026.
- [GUI-19](https://linear.app/gui-bayara/issue/GUI-19/regras-da-logo), regras da logo. Decisão do Gui. Velhos na issue: o ponto "quando separar o camarim em duas páginas" (o camarim já tem três, aprovadas em 5 dez 2026) e o link para `notas/briefs/camarim.md`, que saiu.
- [GUI-20](https://linear.app/gui-bayara/issue/GUI-20/manual-de-marca-completo), manual de marca completo. Espera a GUI-19; o item está em "Esperando o Gui".
- [GUI-18](https://linear.app/gui-bayara/issue/GUI-18/acoes-sociais-ativo-sem-foto-e-sem-links), Ações sociais. Decidido ("em construção"); foi para "A construir".
- [GUI-21](https://linear.app/gui-bayara/issue/GUI-21/conferir-capa-da-previa-nunca-maior-que-o-dobro-da-caixa), conferência da capa da prévia. Foi para "A construir".
- [GUI-22](https://linear.app/gui-bayara/issue/GUI-22/conteudo-pendente-de-outras-pessoas), conteúdo pendente de outras pessoas. Espelha a planilha "Pendências do site" e as seções "Esperando o Gui" e "Esperando outras pessoas"; é o que falta para o go-live.

## Limpeza

Só o Gui faz (merge, fechar PR, apagar branch, arquivar sessão). Ao fazer, apague a linha.

- Fechar sem merge o PR #32 (conceito do camarim) e o PR #28 (luz negra, ABS-16 a ABS-18). Os dois estão com a thread da rodada.
- Apagar as branches `tst-camarim-balcao` e `tst-icones-ideias` depois de fechar os PRs, e a `tst-camarim-rotas` (o PR #30 já está fechado).
- Decidir se apaga a `tst-vazio-qa` (nunca juntada; serve de prévia do estado sem evento).
- Arquivar no Claude Code as sessões ABS-18, ABS-19, ABS-25, ABS-26, ABS-27, ABS-29 e ABS-30, e a da ABS-20 se ainda estiver aberta.
- Apagar do projeto "Gestão de projetos" o documento claude/painel-absurda.md: o painel mora em notas/painel.md.

A `tst-icones-familia` já não existe (feito).

## Engavetado

Nada engavetado agora.

## Manutenção recorrente

- **Depois do lançamento:** o Gui volta o repositório para privado (Settings, "Change
  visibility"). Antes disso, confira se o GitHub Actions enxuto (sessão F, 22 nov 2026) já está na
  `main`.

- **Todo janeiro:** criar `10_site/2_Agenda/<ano novo>` no Drive.
- **Sempre que o site ganhar projeto, pessoa, marca ou seção nova:** criar a pasta correspondente em
  `10_site` com o mesmo id e, se a estrutura mudar, atualizar o "00 Leia-me".
