# Camarim

A ABS-2 e a ABS-4 (Codex) montaram os dados: arquivos da logo, PNGs no build, a conta do contraste e o
`confere:camarim`. A ABS-5 refez a apresentação do zero, no idioma do site, para a crítica de design.
A manutenção está em `CLAUDE.md`, na seção Camarim.

## Como a página está

- Abertura das páginas internas e índice em dois cartões sólidos: Marca (nas cores da marca) e Site
  (superfície invertida).
- **Marca:** 01 Logo (seis versões, cada uma com a ficha de fatos e as duas pranchas com os downloads),
  02 Cores da marca (dois objetos sólidos, HEX e RGB para copiar, a razão entre as duas), 03 O que falta
  definir.
- **Site:** 01 Cor e contraste (a régua 4,5:1 e 3:1, os níveis WCAG, Provar um tema, Comparar um uso e
  as seis paletas), 02 Tipo, 03 Espaço e forma, 04 Movimento, 05 Peças.

## O que ainda é do Gui

- Quando usar cada desenho; se a escura e a branca têm usos próprios.
- Área de proteção e como se mede.
- Tamanho mínimo de cada desenho, na tela e no papel.
- O que não fazer com a logo.
- CMYK e Pantone das duas cores, se o manual em PDF precisar.

## Direção escolhida: balcão de retirada (Gui, 5 dez 2026, crítica ABS-23)

A crítica ABS-23 mediu que o camarim se organiza por quem é dono do conteúdo (Marca, Site), e não pelo
que a pessoa veio fazer. Daí os cartões soltos do índice, a volta que não existe e o "separou sem
repensar" da ABS-20 (PR #30, sem merge). Das três direções, o Gui escolheu a C, o balcão de retirada: o
camarim se divide pelo que a pessoa veio fazer (pegar, ler a regra, construir).

O que o Gui disse ao escolher, e que vale como regra:
- O manual oficial mora no camarim.
- A divisão entre marca e site é menos marcada e rígida do que parecia: é nebulosa. O conceito não deve
  forçar uma fronteira dura entre as duas.
- O manual não tem cores próprias: a marca assume muitas cores, e as cores do site são as recomendadas
  para uso. As duas leituras convivem: quem faz uma peça vê a paleta dos temas com nome e código; quem
  constrói vê os tokens e o contraste.
- O camarim segue oculto: `noindex`, fora do sitemap, sem link no site, compartilhado por link.
- Os ícones de rede (Instagram, TikTok) seguem o desenho oficial de cada rede e não entram no download
  da família de ícones da @bsurda.

Ponto de partida da direção C no esboço da ABS-23, com os nomes que o Gui escolheu depois da ABS-24:
`/camarim` abre na **Arara** (pegar a logo, as cores, a fonte e, com a ABS-19, os ícones), o **Manual**
em `/camarim/manual` (as regras) e o **Espelho** em `/camarim/espelho` (tokens, contraste, peças), com
uma barra comum às três. Ícones na Arara, com busca, os grupos do brief dos ícones, traço e cheio como
uma chave só para a grade, e download numa folha que abre no toque.

O que a crítica mandou preservar: os cartões de cor sólidos com copiar em um toque; o rótulo de download
que diz formato, tamanho e uso; o pacote `.zip`; Provar um tema; Comparar um uso; Peças no tema com o
componente real e o caminho no código; a amostra de Tipo com palavra da festa.

O que a crítica mandou tirar ou repensar: a página da marca que abre sem a logo na primeira tela; a
etiqueta "Camarim" como única navegação; "Voltar ao índice" que não leva ao índice; o nome da versão da
logo depois dos downloads no celular; seis "a definir" e a proporção na ficha da logo; "O que falta
definir" como capítulo; o capítulo "Arquivos da marca"; os dois seletores de tema; os cartões de cor dos
temas com 28 telas no celular; a ficha da tabela de contraste que repete Provar um tema.

Defeito já medido, que entra na construção: a tabela de contraste no desktop não forma colunas, porque
`td { display: grid }` em `src/components/camarim/site/Cor.astro` tira a célula do layout de tabela. Está
na homologação e na produção.

Ainda é do Gui: a imagem de compartilhamento do link do camarim; tipografia e tom de voz como partes do
manual; os usos de cada versão da logo (GUI-19).

## Conceito escolhido (Gui, 5/12, depois da ABS-24)

A ABS-24 (PR #32, rascunho, só referência) mostrou duas propostas na prévia
https://tst-camarim-balcao.festaabsurda.com/camarim-conceito. A construção é a ABS-26 (GUI-322). Este
brief fica até o Gui aprovar a prévia da construção.

O que o Gui escolheu:
- **Estrutura da proposta A:** três páginas com link próprio e uma barra comum a todas, que diz onde a
  pessoa está e leva às outras duas sem rolar até o topo. Um seletor de tema só, que veste o camarim
  inteiro.
- **Da proposta B:** a folha por item (abre no toque, com o que pegar, a regra e o nome no código), a
  busca e a peça que abre uma por vez.
- **Nomes na lógica do camarim:** Arara (pegar: logo, cores, fonte; os ícones chegam na ABS-19), Manual
  (as regras) e Espelho (construir: tokens, contraste, Provar um tema, Comparar um uso, tipo, espaço,
  movimento, peças). "Marca", "Site", "Oficina", "Balcão", "Pegar", "Regras" e "Construir" saem como
  nomes de lugar. Texto novo segue `notas/tom.md`.
- **"Na próxima edição":** o que falta no manual aparece numa linha com esse rótulo no fim de cada
  capítulo. Sai o capítulo "O que falta definir" e saem os "a definir" espalhados pela ficha da logo; a
  ficha mostra só fatos do arquivo.
- **Contraste:** a tabela completa continua no Espelho, uma por paleta, fechada por padrão, com o defeito
  do desktop corrigido.

Continuam valendo as regras de 5/12 acima: o manual oficial mora no camarim; a divisão entre marca e site
é nebulosa; o manual não tem cores próprias e as cores do site são as recomendadas; o camarim segue
oculto (`noindex` nas três páginas, fora do sitemap, sem link no site); as duas versões principais da
logo vêm antes das alternativas; os usos de cada versão seguem para o Gui (GUI-19).
