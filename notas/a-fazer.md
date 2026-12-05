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

- **Família de ícones da @bsurda (Gui, 2 dez 2026).** Conceito em duas propostas e parada para a
  escolha (ABS-14); depois, a construção da família inteira. Brief em `notas/briefs/icones.md`.
- **Camarim como balcão de retirada (Gui, 5 dez 2026, crítica ABS-23).** Direção, regras do Gui, o que
  preservar, o que repensar e o defeito da tabela de contraste estão em `notas/briefs/camarim.md`, seção
  "Direção escolhida". Redesenho grande: conceito primeiro, duas propostas numa prévia, e parada até o
  Gui escolher. O PR #30 (ABS-20) não entra como está; a construção pode reaproveitar dele o que servir
  (rotas, pacote `.zip`, conferência).
- **Home: a festa que acabou sai do destaque no navegador (Gui, 5 dez 2026, ABS-22).** Hoje `jaAcabou`
  só roda no build, e a festa fica em destaque com o botão de ingresso até o build seguinte (até umas 4 h
  depois de uma festa que acaba às 5h). No navegador, o mesmo relógio que já esconde o selo troca o
  destaque na hora do fim: entra o próximo evento, ou o aviso de agenda vazia, nos desenhos que já existem
  (nada de layout novo). O HTML do próximo evento e do aviso vem no build; sem JavaScript, vale o build
  diário. Mede o peso a mais na Home com `npm run mede:leveza` e escreve o motivo em "Leveza".

Não fazer agora: **e-mail de contato.** O Gui pausou; ainda decide quais formas de contato o site
oferece. Não acrescentar e-mail nem o pix do trio ao site.

## Esperando o Gui

Estas perguntas estão na planilha "Pendências do site". Quando a
resposta chegar lá, o item vira trabalho:

- **Manual de marca completo (ideia do Gui, 26 nov 2026).** A parte Marca do `/camarim` vira o
  manual de marca da @bsurda, com todas as regras que a marca precisa. Dois formatos do mesmo
  conteúdo: um PDF bem institucional, para baixar (a criar), e a própria página como versão do manual
  no estilo do site. Depende das regras que o Gui vai definir (quando usar cada versão da logo, área de
  proteção, tamanho mínimo, o que não fazer, e o resto que entrar) e da parte Marca já no ar. Quando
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

## Engavetado

Nada engavetado agora.

## Manutenção recorrente

- **Depois do lançamento:** o Gui volta o repositório para privado (Settings, "Change
  visibility"). Antes disso, confira se o GitHub Actions enxuto (sessão F, 22 nov 2026) já está na
  `main`.

- **Todo janeiro:** criar `10_site/2_Agenda/<ano novo>` no Drive.
- **Sempre que o site ganhar projeto, pessoa, marca ou seção nova:** criar a pasta correspondente em
  `10_site` com o mesmo id e, se a estrutura mudar, atualizar o "00 Leia-me".
