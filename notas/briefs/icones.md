# Família de ícones da @bsurda

Brief de item grande (conceito com parada). Ideia e decisões do Gui em 2/12/2026; Linear GUI-202.
Quando a família estiver construída, as regras vão para o `CLAUDE.md` (seção "Camarim" e uma seção
"Ícones") e este brief sai no mesmo PR.

## O que é

Uma família de ícones própria da @bsurda, para o site, o Bastidores e os projetos futuros. Hoje o site
desenha à mão uns sete ícones soltos, cada um no seu componente: a seta do `Botao`, a seta de link
externo (`MenuCelular`, `Base`, `Pulseira`, e o caractere ↗ em `MarcaParceira` e `FichaPessoa`), o
mais da Agenda, o alfinete de local (`CartaoEvento`, `PainelEvento`), a câmera do `CreditoFoto` e as
setas dos Lugares Improváveis no Sobre. O anel (arco de 40 x 40) é peça do site, e a sessão diz se ele
entra na família ou fica como peça.

## Decisões do Gui (2/12)

- **Cobertura: conjunto amplo, uns 50 ícones.** O núcleo (os do site redesenhados e os que o
  Bastidores usa), mais ícones para projetos futuros e redes sociais. A regra da página de pessoa
  ("sem ícone de rede", CLAUDE.md, "Páginas de pessoa") pode ser revista; continua valendo até o Gui
  decidir, depois de ver a família.
- **Onde mora: no repositório absurda.** SVGs fonte numa pasta da marca e um capítulo novo na parte
  Marca do `/camarim`, para ver e baixar. O Bastidores copia por script, com conferência de versão. O
  desenho exato da pasta e do script sai da sessão de construção.
- **Relação com a logo:** a família nasce do desenho da logo e do fato de a @bsurda ser uma marca de
  festa. Os ícones vêm desse desenho e de todo o contexto e conceito da festa. Não espera as regras
  da logo (GUI-19); o manual de marca (GUI-20) incorpora a família quando sair.
- **Desenho, nas palavras do Gui:** os ícones trazem a lógica de construção da logo e podem usar
  pedaços e elementos dela, sem ser literais. São ícones para existir no universo @bsurda, com conexão
  com a marca, sem forçar o uso de pedaço da marca. Podem usar cortes, curvas, inclinações e pedaços,
  de um jeito que faça sentido e deixe tudo coeso. Nada de forçar ícone com a barra inclinada, por
  exemplo: ela entra só se fizer sentido.
- ~~As duas propostas do conceito: uma em traço e outra cheia.~~ Substituída em 2/12, 17h30 (abaixo).
- **Traço e cheio são versões do mesmo ícone (Gui, 2/12, depois da ABS-14).** Todo ícone tem as duas,
  com o mesmo esqueleto. O traço é o padrão; o cheio marca item ativo ou selecionado (aba, filtro,
  favorito) e os momentos que pedem mais peso.
- **O que separa as duas propostas do conceito: a dose de marca.** A, contida: a marca só nos detalhes
  (terminais, cantos, o ângulo da diagonal do A). B, mais expressiva: um corte ou uma curva da logo por
  ícone, sem nunca tirar peça de que a leitura precisa.

## O que a ABS-14 ensinou (três rodadas, Fable)

A prévia está no PR #26 (rascunho, só referência). O Gui gostou médio; os cheios ficaram ruins quase
todos. Conferido pelo chat em 16, 24 e 96 px:
- A marca entrou como mutilação: seta com meia farpa, X e mais partidos, pessoa de um ombro. Em 16 px
  isso some ou vira ruído, e o ícone deixa de ser reconhecido (o mais cheio lê como divisão).
- Metáforas trocadas: o lápis virou dois paralelogramos; o cheio de cada ícone saiu com outra
  construção, e não como versão do traço.
- Peso desigual: mais e seta muito mais leves que câmera e Instagram.
- Vãos de 1,2 a 1,8 entre peças (abaixo de 2) e coordenadas quebradas (14,38; 7,43), que borram em
  tela comum.
- Cantos e terminais sem regra: câmera arredondada, o resto vivo; cortes retos e diagonais misturados.

## Princípios da família (pesquisa do chat, 2/12)

Base: Material Design, Lucide, IBM Carbon, Apple (SF Symbols e ícones de interface) e Microsoft Fluent.
A regra que manda: **primeiro se reconhece, depois se reconhece como @bsurda.** Ícone de interface é
função; a personalidade da marca entra em poucos detalhes repetidos em todos, nunca tirando o que faz o
ícone ser lido. Ícone expressivo, de ilustração, é outra coisa (pictograma, no IBM) e não substitui
ícone de interface.

Construção:
1. Tela de 24 x 24, área útil de 20 x 20 (2 de respiro em volta). Só ícone muito alto ou muito largo
   encosta no respiro, e nada sai da tela.
2. Formas-guia (keylines): círculo de 20, quadrado de 18, retângulos de 20 x 16 e 16 x 20. Ícone
   redondo usa o círculo, quadrado usa o quadrado, para todos parecerem do mesmo tamanho.
3. Traço de espessura única em todo o conjunto (2, ou o valor que a proposta justificar), igual em
   curva, ângulo, contorno de fora e de dentro.
4. No mínimo 2 entre peças separadas e dentro de formas fechadas.
5. Coordenadas na grade de pixel (inteiro ou meio, conforme a espessura), centros de arco e pontas de
   seta também. A diagonal de 2 para 1 do A (63,4°) cai bem na grade.
6. Um raio de canto e um tipo de terminal para o conjunto inteiro, decididos pela proposta.
7. Pouco detalhe: só o que a leitura pede. Teste do borrão: borrado lado a lado, nenhum ícone pesa mais
   que o outro.
8. Centro ótico: o ícone simétrico fica no centro geométrico; o assimétrico, no centro visual.
9. Metáfora estabelecida: seta, mais, X, lápis, alfinete, calendário e pessoa são convenções que o
   público já lê; a família muda a voz delas, não o que elas são.
10. Versões: o cheio usa o mesmo esqueleto do traço, preenche o miolo e mantém os vazados que a leitura
    precisa. Peça acrescentada (um mais, um risco) fica sempre no mesmo canto e do mesmo tamanho.
11. Ícone de rede (Instagram e outras) segue o desenho oficial da rede, só com peso e cor nossos;
    conferir as regras de marca de cada uma.

Conferência obrigatória, na prévia e no relatório:
- Cada ícone em 16 e 24 px no tamanho real, sem ampliar, no tema claro e no escuro.
- A grade com as formas-guia por cima, ampliada.
- A fileira borrada do conjunto, para comparar peso.
- Traço e cheio lado a lado.
- No relatório, uma tabela ícone por princípio (1 a 11), com o que fugiu e por quê.
- Teste de leitura: a sessão diz o nome que um desconhecido daria a cada ícone em 24 px. Se não for o
  nome certo, o ícone volta para a prancheta.

## Etapas

1. **Conceito.** ABS-14 fez três rodadas sem princípios (ver acima). ABS-15 refaz do zero com os
   princípios, duas propostas pela dose de marca, cada uma em traço e cheio, e para até o Gui escolher.
   Nada vai para a homologação.
2. **Família inteira na prévia (ABS-18).** Os uns 50 da lista de partida desenhados na luz negra, em
   traço e cheio, na prévia `/icones-conceito`, com a proposta de corte da lista. O Gui corta e confere.
3. **Construção no site (ABS-19).** A pasta da marca, o capítulo do camarim, a troca dos ícones soltos
   do site (com o anel novo no `Botao.astro`), o script do Bastidores e a conferência. A parte de
   gestão da lista passa pelo chat do Bastidores antes.

## Virada de 2/12, noite: a ideia vem da festa, e a logo aparece nas oportunidades (Gui)

A ABS-15 (três propostas, PR #27, só referência) melhorou, mas o Gui achou os ícones amadores. O
motivo: "lógica da logo" é abstrato e não diz como o ícone se parece. O Memórias acerta porque tem uma
ideia concreta ("rabisco de caneta no verso da foto"). Daqui em diante:
- **O visual vem de uma ideia da festa.** Candidatas para a exploração: letreiro de neon, fita e
  adesivo (a fita da Sharon, o crachá, a pulseira), carimbo de entrada.
- **A logo aparece onde houver oportunidade, sem ser literal.** As letras da logo são cortadas no
  ângulo do @; nos ícones, o corte também vem de dentro do próprio desenho.
- **O exemplo do Gui** (`icones-exemplo-link-externo.png`, ao lado deste brief): à esquerda, um link
  externo comum; à direita, a versão dele. O corte no quadrado é o prolongamento do corpo da seta, e a
  cabeça da seta completa o canto do quadrado que se abriu. O exemplo mostra a ideia, não o desenho
  final.
- **A regra que sai do exemplo:** as peças de um ícone conversam. Um corte continua a direção de outra
  peça (o corpo da seta atravessa o quadrado), e uma peça completa a outra (a seta fecha o canto). Nada
  é cortado sem uma linha do próprio ícone que justifique, e a forma de sempre continua lida.
- O próximo passo é só conceito (ABS-16): as três ideias, quatro ícones cada, com a regra acima.

## Escolha do Gui depois da ABS-16 (2/12, 23h30)

A ABS-16 (PR #28, rascunho, só referência) mostrou quatro ideias: neon, fita e adesivo, carimbo e uma
quarta, pedida pelo Gui durante a sessão, o **carimbo de luz negra** (a tinta UV do carimbo no pulso,
que brilha na luz negra da pista). Prévia: https://tst-icones-ideias.festaabsurda.com/icones-conceito
- **A família segue a luz negra**, com pequenos ajustes. O primeiro é um corte na seta; o Gui desenha o
  exemplo, como fez no link externo, e o ajuste parte dele.
- **Traço de 2,5**, como está. As bordas em .25 e .75 são aceitas como exceção ao princípio 5.
- **Cheio do link externo:** a placa com o canto chanfrado e a haste vazada, como está.
- **Sem mistura com a fita.**
- **O anel do site continua** (o círculo cortado, inspirado no @) e é recriado na lógica da família:
  mesmo traço e mesma ponta da luz negra, com o corte nascendo de uma linha do próprio desenho. O anel
  nunca vira círculo inteiro. O anel é o do `Botao.astro`: o anel aberto do @, com a seta no lugar do A.

**Seta (Gui, 3/12, 7h30).** Exemplo em `icones-exemplo-seta.png`, ao lado deste brief: a seta de
referência à esquerda (o rótulo diz "neon", mas é a seta atual da luz negra; Gui, 3/12) e dois
conceitos, cada um em traço e cheio. Segue o de cima. O braço de baixo da
cabeça fica inteiro e passa da ponta; ele corta o braço de cima e o fim da haste com um vão paralelo a
ele. Esse braço sobe para a direita, na direção da barra do @ e da haste do link externo, então os
cortes da família seguem a mesma direção. Nas setas em outras direções (cima, baixo, esquerda,
diagonais), o corte pode mudar de posição, desde que nasça de uma linha da própria seta.

## Amostra do conceito (12, igual nas duas propostas, cada um em traço e cheio)

Seta (botão), link externo, mais, fechar, local, câmera (crédito de foto), data, ingresso, Instagram,
pessoa, despesa (Bastidores), editar (Bastidores).

## Lista de partida para os uns 50 (a sessão propõe a final)

- Navegação e ação: setas, link externo, mais, menos, fechar, menu, busca, filtro, ordenar, editar,
  apagar, copiar, baixar, compartilhar, confirmar, voltar.
- Festa e evento: data, hora, local, ingresso, lista, aniversário, música ou DJ, palco, drag, foto,
  vídeo, câmera, crachá, pulseira, bebida.
- Comunicação e redes: Instagram, TikTok, YouTube, Spotify, WhatsApp, e-mail, mensagem, site.
- Gestão (Bastidores): festa, despesa, pagamento, recebido, saldo, pessoa, equipe, aviso, plano,
  negociação. O chat do Bastidores confere esta parte antes da construção.

## Regras que já valem para os ícones

- Contraste: ícone que carrega sentido sozinho (sem texto ao lado) segue a regra de elemento gráfico
  do site (3:1); enfeite segue a regra de enfeite. Ver "Regra de contraste" no CLAUDE.md.
- Ícone ao lado de texto que já diz a mesma coisa leva `aria-hidden="true"`; ícone sozinho em botão
  leva nome acessível no botão.
- Cor vem do tema (`currentColor`), nunca fixa no SVG.
- Leveza: SVG inline ou sprite sem peso que não se usa; a sessão de construção mede o antes e o
  depois das páginas.

## Luz negra fechada como família (Gui, 3/12, depois da ABS-17)

A ABS-17 (PR #28, só referência) refez a seta com o corte do exemplo e o anel. O Gui fechou a luz negra
como a família de ícones e aceitou as recomendações:
- **Seta:** vão do corte de 2,5, igual ao traço. No traço, o V entre a haste e o braço de cima fecha
  com o fundo redondo (raio 1); haste e braço de cima viram uma peça. O cheio usa o mesmo esqueleto,
  com traço de 4,5. O corte sobe para a direita (/) nas cinco direções; na diagonal, a haste fica
  inteira e corta o braço em pé.
- **Terminais:** redondo na ponta livre, reto na ponta cortada.
- **Link externo:** a cabeça fica como na ABS-16, sem o corte da seta (braços curtos demais).
- **Anel:** traço de 2,5 e a seta no tamanho dela (60% do anel). Abre pelas linhas da própria seta:
  na seta da direita, na linha de baixo da haste e na do braço inteiro; no link externo, nas linhas
  da seta diagonal. O botão principal usa o mesmo anel do secundário. O giro do hover continua.
- **Defeito visto pelo chat:** na seta diagonal, o toco do braço em pé que fica abaixo do vão vira um
  ponto solto em 16 e 24 px. A ABS-18 corrige.


## Lista fechada (Gui, 5/12, depois da ABS-18)

A ABS-18 (PR #28, só referência, sem merge) desenhou os 56 ícones: os 53 da lista de partida mais favorito, play e pausa. SVGs e `familia.json` em `src/icones-conceito/svg/luz-negra-familia/` na branch `tst-icones-ideias`. O Gui fechou a lista com a proposta da sessão e estas escolhas:

- **Ficam 54.** Saem a pulseira (em 16 e 24 px lê como "CO") e o voltar (a seta para a esquerda faz o papel dele).
- **Hora:** um ponteiro só, no traço e no cheio. Com dois ponteiros o desenho lê como um visto dentro do círculo, nos dois. A ABS-19 redesenha e confere em 16 e 24 px antes de construir.
- **Redes:** desenho e cor oficiais de cada marca (TikTok só em preto ou branco, YouTube com o retângulo). Vale sobre o princípio 11, pela decisão de 5/12 de que as redes seguem o desenho oficial e ficam fora do download da família.
