# Painel: @bsurda

Estado atual do projeto. Quem escreve aqui é o coordenador da @bsurda (projeto "@bsurda" do Claude), a cada merge ou decisão. Ao atualizar, substitua o que ficou velho; o histórico fica no git e nas threads. A fila mora em notas/a-fazer.md. Regras comuns a todos os projetos: https://github.com/guilhermebayara/gestao (painel-gestao.md, "Três lugares, três papéis").
Atualizado: 8 dez 2026 (selo da versão juntado; antes: 7 dez 2026, formato novo: o coordenador planeja, executa em threads e registra aqui; o Linear fica só para leitura).

Prioridade: Alta, fora do foco atual da gestão (24/11); o camarim entrou por escolha do Gui em 26/11. Go-live: falta conteúdo (parcerias, leitura da Charlotte na WIG); código pronto.

## Situação

Versões (Gui, 8/12): site 0.9.0, camarim ainda sem versão e começa em 0.1.0 na próxima rodada (ABS-32 leva o site para 0.10.0). Regra e temas das séries (cartazes e lambes; objetos de camarim) no CLAUDE.md, seção "Versões".

Selo da versão (PR #44, juntado em 8/12): selo no rodapé e na barra do camarim, cartão Sobre e página /versoes com versão e changelog juntos. As versões moram em `src/data/versoes.json` (campo `icone` por versão, barra inclinada enquanto não houver; SVG em `src/assets/versoes/`) e em notas/changelog.md. A rodada para a main põe a entrada nova nos dois (o build falha se faltar). Não conferido no WebKit: disparar o confere-site.yml na homologa antes da rodada.

Produção na main em 758e15b (ABS-29, 5/12). A homologa está à frente com a família Arroba (PR #36), o anel dos botões (PR #37, ABS-31, juntado em 6/12) e este painel. A rodada para a main (ABS-32) leva os dois numa vez só; antes dela, o confere-site.yml roda na homologa (disparo do Gui). Próximo número de sessão: ABS-33.

Família de ícones: a Arroba está na homologa, 114 de 114 SVGs iguais aos do desenho escolhido, versão 1.0.0. O anel é peça do site, fora do manifesto. O Espelho fica só com a grade de 24. A troca dentro do repo bastidor é do coordenador do Bastidores.

Manutenção mensal: primeira rodada no domingo 3/1/2027, 16h47, tarefa agendada na nuvem, só leitura, seguindo notas/manutencao.md. A tarefa precisa de rede para festaabsurda.com e para os hosts dos links externos, além de `gh` com leitura de Actions e checks e root para o WebKit.

Sympla (Gui, 5/12): na produção o Sympla está ligado e responde 403. Fica como está; a manutenção registra como nota.

Camarim (Gui, 5/12): Arara (`/camarim`), Manual e Espelho no ar e aprovados. As regras moram no CLAUDE.md, seção "Camarim". O manual de marca completo espera as regras da logo (ver notas/a-fazer.md).

Fica para o aparelho, da ABS-10: Safari no iPhone e VoiceOver. O texto da Oficina Drag foi para produção como rascunho; o Gui aprova ou pede troca (https://festaabsurda.com/projetos/wig).

Fora das sessões: textos alternativos das fotos informativas (conteúdo, Gui); Mariconight da WIG fora até a Charlotte dizer se é da WIG; leitura da Charlotte (crédito do CHRONUS, balé, o que a página não deve dizer); datas de 19 a 24/11/2026 da WIG a confirmar com o Rafa.

Quando o Playwright muda de versão, o primeiro disparo do confere-site.yml em cada branch baixa os navegadores de novo e pode passar do limite; o segundo acha o cache.

Achado da ABS-2 para depois: o recorte do crachá vivo em dois (decisão de aparência, fica para o coordenador propor).

## O que espera o Gui

- Disparar o confere-site.yml na homologa e dar o ok da rodada ABS-32 (thread própria).
- Decisões: ícones de rede na página de pessoa (GUI-203), Parada (GUI-17, adiada em 5/12), regras da logo (GUI-19), que destravam o manual de marca (GUI-20). Detalhe e links em notas/a-fazer.md.
- Limpeza (branches, PRs e sessões): lista em notas/a-fazer.md, "Limpeza".

## Decisões que pesam agora

- Sorteio de tema fica como está (Gui, 27/11). A altura do hero dos índices (Projetos, Equipe, Parcerias) pode ser criticada numa rodada futura.
- Método: o critica-design.md do repo gestao é a fonte; a cópia de leitura fica na seção 0 de notas/critica.md, e todo prompt de crítica ou QA a leva (Gui, 5/12). QA sempre completo, 33 páginas.
- Local do evento (Gui, 4/12): sai como o Shotgun manda. Só endereço, sem o nome do espaço, é escolha de divulgação e não é achado.
- Camarim (Gui, 5/12): balcão de retirada em três lugares, Arara, Manual e Espelho; nomes sempre na lógica do camarim; manual oficial no camarim; marca e site com fronteira nebulosa; cores do site como as recomendadas; oculto, compartilhado por link; principais da logo são as de uso real, as outras são alternativas.
- Home (Gui, 4 e 5/12): a abertura fica; a capa do destaque fica só clicável, sem sinal; a festa que acabou sai do destaque no navegador (ABS-28). Sobre: narrativa contínua, sem atalhos; bloco de posição fala "a gente".
- Contato: "só Instagram" é pausa, não regra fixa (Gui, 2/12). A página da WIG tem o e-mail dela; o WhatsApp do Rafa fica fora até o Gui reforçar com ele.
- Acessibilidade (Gui, 2/12): foco na cor do texto, roda vertical move a fila de anos, sem botão de pausa nos letreiros e na parede.
- Ícones (Gui, 5/12): família Arroba, regras na seção "Ícones" do CLAUDE.md. Versão: correção sobe o terceiro número, ícone novo o segundo, troca de nome ou retirada o primeiro.
- Anel dos botões (Gui, 6/12): boca do @ na Arroba, traço de 2, aberto entre a haste e o braço de baixo da seta prolongados. Fora do manifesto: mudar o anel não sobe a versão da família.
- Ações sociais (Gui, 5/12): fica como "em construção" até ter foto e links; vai na próxima thread que mexer em projetos.

## Como o coordenador trabalha aqui

- Fila em notas/a-fazer.md; decisões em notas/decisoes.md; item grande ganha brief em notas/briefs/. O Linear está em teste desde 7/12: só leitura, sem issue nova e sem mover issue.
- Cada thread nasce da homologa em tst-<assunto>, abre PR com squash para a homologa e para. O coordenador faz o merge com squash pela linha de comando de todo PR liberado (checagens verdes, sem pendência do Gui) e avisa o Gui com o link; se achar que ele deve olhar antes, avisa e espera. Nunca force push. Só do Gui: apagar branch, senha, conta, escolher o modelo no seletor e `claude rc`.
- Peso de cada achado: regra no CLAUDE.md. O coordenador separa os achados nos três grupos antes de corrigir, com o porquê de cada um em uma linha para o Gui.
- Relatório de revisão externa, de crítica ou de QA: conferir cada achado no código e na tela antes de aceitar, e também contra a seção 5 da ficha (notas/critica.md). Achado que bate em decisão fechada não vira trabalho.
- Crítica rasa não vira construção (lição da ABS-20): achado que mexe em estrutura ou direção volta ao Gui como direção.
- Desenho gráfico (ícones, conceito visual) nasce no projeto de chats. O Gui traz o link do artefato escolhido e o código; o coordenador aplica numa thread, sem redesenhar. Se faltar conceito para algo novo de interface, o coordenador pede antes de construir.
- Prévias navegáveis: conferir em 390 e 1440 px; para testar a troca do destaque, sobrescrever `Date.now` na página e disparar `visibilitychange`.
- GitHub: disparar workflow pelo Claude foi barrado em 6/12, então o disparo do confere-site.yml é do Gui. Thread de nuvem sem WebKit não roda calmo, barra, pilha e destaque; quando o trabalho pedir essas, o Gui dispara o workflow na branch.

## Onde

festaabsurda.com · homologa.festaabsurda.com · camarim https://festaabsurda.com/camarim · ícones na homologa https://homologa.festaabsurda.com/camarim#icones · prévias da Arroba: navegação https://claude.ai/artifact/13GGiPDDousjSf3yCtG5YJ, festa https://claude.ai/artifact/KpeMN62dTTn7h5x8YbFXks, comunicação https://claude.ai/artifact/D4vWUjh67oCrLNmW6hjDQQ, gestão https://claude.ai/artifact/JhFaG2xXVcoNMb7ZczGWbE, anel https://claude.ai/artifact/3sFc62v6RqZRQs6wTgwnsh · ficha notas/critica.md · checklist da manutenção notas/manutencao.md · prévia sem evento https://tst-vazio-qa.festaabsurda.com · conta Cloudflare "absurda" · regras comuns https://github.com/guilhermebayara/gestao
