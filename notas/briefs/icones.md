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
- **As duas propostas do conceito:** a mesma origem (a lógica da logo, como acima), uma em traço
  (linha) e outra cheia (preenchida).

## Etapas

1. **Conceito (ABS-14).** Duas propostas numa prévia, com a mesma amostra de ícones, e a sessão para
   até o Gui escolher. Nada vai para a homologação.
2. **Construção (sessão seguinte, depois da escolha).** A família inteira na proposta escolhida, a
   pasta e o capítulo do camarim, a troca dos ícones soltos do site, o script do Bastidores e a
   conferência. A lista final sai da proposta de lista da etapa 1, cortada pelo Gui.

## Amostra do conceito (12, igual nas duas propostas)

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
