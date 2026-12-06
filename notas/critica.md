# Ficha de crítica e QA de design do site da @bsurda

Esta é a ficha do projeto no padrão da gestão geral (documento "Crítica de design e QA de design", do
projeto "Gestão de projetos" no claude.ai). A base do método vale para todos os produtos; a cópia dela está na
seção 0, e as outras seções são as personalizações da @bsurda. Quem escreve o prompt de uma sessão de crítica ou de QA lê esta ficha e
entrega à sessão o que ela pede. Escrita e confirmada pelo Gui em 27 nov 2026.

## 0. Base do método (cópia de leitura)

A base vale para todos os projetos do Gui e mora no documento "Crítica de design e QA de design" do
projeto "Gestão de projetos" no claude.ai, que as sessões não alcançam. Por isso a cópia fica aqui, e o
prompt de toda crítica ou QA também a leva (Gui, 5 dez 2026). Se as duas divergirem, vale o documento
da gestão, e o chat da @bsurda acerta esta cópia.

| | Crítica | QA de design |
|---|---|---|
| Pergunta | O que foi decidido faz sentido? | O que foi decidido foi bem feito? |
| Critério | Objetivos de uso e visuais, tarefa, momento de uso | Padrões, consistência, heurísticas, componentes, acessibilidade |
| Pode concluir | "esta tela não deveria existir", "a premissa está errada", "o conceito se perdeu aqui" | "o espaçamento foge do token", "o foco não passa de 3:1" |
| Entrada | Objetivos e decisões fechadas, escritos pelo chat | Gabarito fechado, escrito pelo chat |

São sessões separadas, só de leitura, e uma não lê o resultado da outra. A crítica não confere aplicação
de padrão: o que esbarrar disso vai numa linha no fim, para o QA.

**Crítica.**
- Critério é o objetivo, nunca gosto solto. Reação ("gostei") e direção ("põe o botão ali") não servem.
- Quatro perguntas por ponto: qual é o objetivo; que elementos se ligam a ele; eles cumprem; por quê,
  ou por que não. Para ir fundo, a escada de porquês chega na premissa e a examina.
- Apelo visual é objetivo: a sensação pedida, a direção escolhida e o gosto do Gui valem tanto quanto a
  tarefa. "Está correto mas sem graça" e "parece de outro produto" são críticas válidas.
- Primeira impressão entra como dado: o que o olho vê primeiro, comparado com o objetivo da tela.
- Evidência em toda afirmação (página, largura, ação); o que for só inferido fica marcado "hipótese" e
  fora da gravidade.
- Decisões fechadas (seção 5) não se questionam; dúvida sobre uma sai como pergunta ao Gui.
- Três tipos de resultado: defeito (vai para sessão), escolha (pergunta ao Gui) e conteúdo (depende do
  Gui ou de outra pessoa).
- Gravidade pelo objetivo. Alta: impede a tarefa na tela em que a pessoa está. Média: atrapalha ou expõe
  bastidor. Baixa: acabamento.
- Cada fluxo começa do cenário de chegada (seção 2) e conta toques e rolagens até a ação principal.
- Elogio só quando explica por que algo funciona e deve ser preservado.
- Entrega por fluxo: objetivos, as quatro perguntas, premissas questionadas, gravidade, alternativas
  (inclusive "não ter esta tela") com o custo de mudar agora e depois e esboço fora do app quando a
  alternativa é visual, o que preservar, a separação em defeito, escolha e conteúdo, e a tabela
  "O quê | Onde ver".
- Proposta nova é outra sessão. Quem propõe defende a própria solução, e o Gui antes escolhe quais
  pontos explorar. Ponto pequeno e claro vai direto para aplicação; ponto que pede solução nova abre
  exploração com duas propostas numa prévia, e para até o Gui escolher.
- Achado de crítica que mexe em estrutura ou direção volta ao Gui como direção, nunca como lista de
  ajustes para uma sessão aplicar. Área grande (como o camarim) tem crítica própria, não um fluxo entre
  vários (lição da ABS-20, 5 dez 2026).

**QA de design.**
- Gabarito fechado (seção 7): a sessão só marca o que foge da lista.
- Norma: WCAG 2.2 AA. Alvo de toque 24 px (44 px é recomendação). Foco visível e não encoberto,
  contraste de componente, reflow, espaçamento de texto.
- Passos que o automático não faz: teclado (ordem, Enter, Escape), nome anunciado pelo leitor de tela,
  zoom de 200%. VoiceOver de verdade só o Gui faz.
- Medição em vez de olhômetro. Achado que se repete vira conferência do repositório.
- As skills genéricas (design-critique, accessibility-review) servem de lista de passos do QA e não
  substituem a crítica.

## 1. Produto e estágio

Site da @bsurda (festaabsurda.com): agenda, projetos, equipe, parcerias, sobre e contato de uma festa
LGBTQIA+ de Belo Horizonte. Estágio: refinamento antes da divulgação. A produção ainda não foi
divulgada. Prévia para a crítica e o QA: https://homologa.festaabsurda.com (tem o token do Shotgun, então
mostra a agenda ao vivo). Prévias de `tst-...` mostram eventos de exemplo (ver CLAUDE.md, "Eventos de
exemplo nas prévias de teste").

## 2. Fluxos e cenários de chegada

**Escopo por sessão (Gui, 27 nov 2026):** cada prompt de crítica define o escopo. Pode ser dirigida (um
ou mais fluxos da lista) ou geral (o site inteiro, com a lista como ponto de partida). Cada fluxo leva a
medida de toques e rolagens até a ação principal.

| Fluxo | De onde a pessoa chega | Aparelho | Tarefa e ação principal |
|---|---|---|---|
| Home até o ingresso | Link do Instagram (bio ou post) | Celular, 390 px | Saber qual é a próxima festa e chegar ao ingresso |
| Agenda | Home ou link direto | Celular e desktop | Achar uma festa pela data ou pelo ano (barra de anos) |
| Equipe e página de pessoa | Link de uma pessoa da equipe | Celular | Ver quem é, abrir o Instagram dela |
| Projetos | Menu | Celular e desktop | Entender o que a @bsurda faz além da festa |
| Parcerias | Marca ou patrocinador, por indicação | Desktop e celular | Ver o que a @bsurda oferece e mandar mensagem pelo Instagram |
| Sobre | Menu | Celular, iPhone com WebKit | Conhecer a história (Marcos, Trio, Lugares Improváveis) |
| Camarim (Arara, Manual e Espelho) | Link direto mandado pelo Gui ou pelo Ed (fica oculto) | Desktop e celular | Na Arara, achar a versão da logo, a cor ou a fonte e baixar; no Manual, ler a regra; no Espelho, conferir o contraste e a peça do site |

Confirmado pelo Gui (27 nov 2026): o Instagram é a origem da maior parte das visitas, e o celular é o aparelho principal.

**Camarim (Gui, 4 dez 2026):** quem usa hoje é o Gui, o Ed e quem faz peça para a festa (equipe e
designers parceiros). A parte Marca vai ganhar o PDF do manual e virar a versão web do manual de marca
(GUI-20, depois das regras da logo, GUI-19). Passa a ser o link mandado a qualquer pessoa que precise de
assets da marca, inclusive de fora. A parte Site segue como referência de construção. O capítulo da
família de ícones entra com a ABS-19.

## 3. Objetivos visuais e onde estão escritos

- Voz e tom: `notas/tom.md` (perto, animado, humor de pista, sem tom de verbete; fichas, datas e
  rótulos continuam secos).
- Cor, contraste e objetos: CLAUDE.md, seções "Conferências do site" (regra de contraste, subtema
  "vivo") e "Cuidados que já custaram tempo".
- Direção de conceito e gosto visual do Gui para o site: não há documento próprio. A sessão infere o
  objetivo visual de cada fluxo a partir do site, do tom e das decisões, marca como inferido e o Gui
  corrige. O Gui confirmou esse caminho em 27 nov 2026.

## 4. Lentes extras do projeto

1. **Voz e tom.** Todo texto corrido contra `notas/tom.md`. Texto com cara de verbete, emoji, "nós" no
   lugar de "a gente" e ficha que ficou fria entram como achado. Em caso de dúvida, é pergunta.
2. **O crachá como objeto.** Crachá e pulseira são sólidos e imitam coisa física; a crítica olha se a
   Equipe e as páginas de pessoa mantêm esse idioma.
3. **Festa primeiro.** Quem chega pelo Instagram quer saber da próxima festa. O que atrasa esse
   caminho em mais de um toque ou uma rolagem é achado.
4. **Estados da agenda.** Com evento, sem evento próximo (entre o fim do ano e os primeiros anúncios)
   e com evento acontecendo agora. A prévia `tst-vazio` mostra o estado sem evento.

## 5. Decisões fechadas e premissas abertas

**Fechadas (a sessão não questiona; dúvida sai como pergunta ao Gui):**

| Decisão | Motivo |
|---|---|
| O tema de cores é sorteado a cada visita (a lista do sorteio está em `src/lib/temas.ts`) | Identidade do site: a festa muda de cara a cada vez (Gui, 27 nov 2026, ao questionar o relatório do Cursor) |
| Contato só pelo Instagram, sem e-mail e sem formulário | O contato está pausado (Gui, 22 nov 2026; CLAUDE.md, "Contato") |
| Regras de uso da logo ainda não existem no Manual (`/camarim/manual`) | Escolha do Gui; o que falta aparece na linha "Na próxima edição" de cada capítulo, e a ficha de cada versão na Arara mostra só os fatos do arquivo |
| `/camarim` é oculto (`noindex`, fora do sitemap, sem links) | Material de trabalho da marca e do site, não é página pública |
| Enfeite pode ousar no contraste (3:1), texto de leitura não (4,5:1) | Regra do Gui; a parede de palavras da Home depende disso |
| Recorte da capa do evento em 16:9 no cartão | O Gui aceitou o recorte (20 nov 2026) |
| Objetos físicos (crachá, pulseira) são sempre sólidos | Regra do Gui (subtema "vivo") |
| O local do evento sai como o Shotgun manda: só endereço, sem o nome do espaço, não é achado | Escolha de divulgação feita no Shotgun (Gui, 4 dez 2026) |

**Premissas abertas (a sessão pode cavar):**

- A altura do topo (hero) das páginas índice: Projetos, Equipe e Parcerias. O Gui liberou a crítica
  desse ponto em 27 nov 2026.
- A ordem e o peso dos blocos da Home dentro do caminho até o ingresso.
- A densidade de texto de Parcerias para quem decide por uma marca.

## 6. Larguras e estados

Matriz padrão da base: 320, 390, 768, 1024 e 1440 px. Acrescentar:

- **721 a 960 px:** faixa onde as páginas de pessoa descem o texto para baixo dos dois crachás (QA de
  produção de 22 nov 2026). Medir nela.
- **iPhone com WebKit** (375 x 667, 375 x 812 e 393 x 852) para Sobre, barras presas e pilha do Trio.
  Safari real no iPhone só o Gui confere.
- **Movimento reduzido:** o site tem versão própria (lista simples no Trio, sem animação).
- **Sem JavaScript:** o site é estático; conferir o que some sem script (sorteio de tema, prévia que
  segue o cursor).

## 7. Gabarito do QA

- Regras do repositório: CLAUDE.md inteiro, com atenção a "Conferências do site", "Fotos, ícones e prévia
  de compartilhamento", "Leveza" e "Cuidados que já custaram tempo".
- O que os testes já travam: `confere:temas`, `confere:links`, `confere:agenda`, `confere:atracoes`,
  `confere:exemplos`, `confere:camarim`, `confere:icones` (no build); `confere:calmo`, `confere:parede`, `confere:barra`,
  `confere:pilha` e `confere:contraste` (navegador, na máquina ou por `confere-site.yml`). A sessão de
  QA não repete o que eles já garantem.
- Norma de acessibilidade: WCAG 2.2 AA (alvo de toque de 24 px, 44 px como recomendação).
- Falta medir (candidatos a `confere:` novo): alvo de toque pequeno, foco visível e não encoberto,
  rolagem horizontal indevida, alt vazio em foto que carrega a cena, ordem de títulos, movimento
  automático acima de 5 segundos (2.2.2).
- **QA sempre completo (Gui, 27 nov 2026):** todas as páginas da homologa, nas larguras da matriz, sem
  amostra. O chat entrega a lista com os endereços completos.
- QA não decide conteúdo: texto, foto e estado de projeto vão como "conteúdo" para o Gui.

## 8. Prévia e dados de exemplo

- Crítica e QA de produção: https://homologa.festaabsurda.com, com a agenda ao vivo.
- Estado sem evento próximo: prévia de uma branch `tst-vazio-...`.
- Evento de exemplo (capa, nome longo, acontecendo agora): prévia de uma `tst-...`.
- Lista das páginas: Home, Agenda, Projetos (e cada projeto), Equipe (e cada pessoa), Parcerias, Sobre,
  Contato e as páginas de cada projeto da casa e da WIG. O chat da @bsurda guarda a lista com os
  endereços completos.
