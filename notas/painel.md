# Painel: @bsurda

Estado atual do projeto, para o chat da @bsurda (projeto "Gestão de projetos" do Claude) e para o coordenador (projeto "@bsurda (coordenador)"). Quem escreve aqui é o chat da @bsurda. Ao atualizar, substitua o que ficou velho; o histórico fica no git, nos chats [D] e nas issues em Done do Linear. Regras comuns a todos os projetos: https://github.com/guilhermebayara/gestao. Antes de 6 dez 2026 este painel morava no projeto do Claude (claude/painel-absurda.md).
Atualizado: 6 dez 2026, 19h (chat 15: painel trazido para o repositório; trabalho de Claude Code passa a sair como meta para o coordenador).

Prioridade: Alta, fora do foco atual da gestão (24/11); o camarim entrou por escolha do Gui em 26/11. Go-live: falta conteúdo (parcerias, leitura da Charlotte na WIG); código pronto.

## Situação

Produção na main em 758e15b (ABS-29, GUI-345, 5/12). A homologa está à frente: recebeu o PR #36 em 6/12 (família Arroba, camarim de ícones, confere:icones, Aro, manifesto 1.0.0). Ordem do Gui (6/12): o anel vem antes da rodada para a main, e uma rodada só leva os dois. Antes dela, o confere-site.yml roda na homologa (disparo do Gui). Próximo número de sessão: ABS-32.

Anel dos botões (6/12): o Gui escolheu a proposta B, boca do @ refeita na Arroba (aro com traço de 2, igual à seta, aberto entre a haste e o braço de baixo da seta prolongados). Prévia: https://claude.ai/artifact/3sFc62v6RqZRQs6wTgwnsh. A ABS-31 (GUI-359) leva a meta e o código; ela não sobe a versão da família, que fica em 1.0.0, porque o anel está fora do manifesto.

Família de ícones (6/12): a Arroba está na homologa (ABS-30, GUI-347, e ABS-19, GUI-216, em Done): 114 de 114 SVGs iguais aos do chat. O Espelho fica só com a grade de 24. A troca dentro do repo bastidor é do chat do Bastidores. Ícone de rede na página de pessoa é a GUI-203. Branches e sessões da família vão para a limpeza (GUI-23).

Manutenção mensal (gestão, 5/12): primeira rodada no domingo 3/1/2027, 16h47, tarefa agendada na nuvem, só leitura, seguindo notas/manutencao.md. Ponto para a gestão: a tarefa precisa de rede para festaabsurda.com e para os hosts dos links externos, além de `gh` com leitura de Actions e checks e root para o WebKit.

Sympla (Gui, 5/12): na produção o Sympla está ligado e responde 403. Fica como está; a manutenção registra como nota.

Camarim (Gui, 5/12): Arara (`/camarim`), Manual e Espelho no ar e aprovados. As regras moram neste CLAUDE.md, seção "Camarim". O que faltava do brief (CMYK e Pantone das duas cores, tipografia e tom de voz no manual, imagem de compartilhamento do link do camarim) entrou no manual de marca (GUI-20). PR #32 e PR #30 não entram (limpeza na GUI-23).

Espera (achado da ABS-29): o estado.json sem o hash do commit; a linha está em notas/a-fazer.md.

Fica para o aparelho, da ABS-10: Safari no iPhone e VoiceOver. O texto da Oficina Drag foi para produção como rascunho; o Gui aprova ou pede troca (https://festaabsurda.com/projetos/wig).

Fora das sessões: textos alternativos das fotos informativas (conteúdo, Gui); Mariconight da WIG fora até a Charlotte dizer se é da WIG; leitura da Charlotte (crédito do CHRONUS, balé, o que a página não deve dizer); datas de 19 a 24/11/2026 da WIG a confirmar com o Rafa.

Antes de qualquer rodada para a main, o confere-site.yml roda na homologa. Quando o Playwright muda de versão, o primeiro disparo em cada branch baixa os navegadores de novo e pode passar do limite; o segundo acha o cache.

Achado da ABS-2 para depois: o recorte do crachá vivo em dois (decisão de aparência, fica para o Claude).

## Decisões que pesam agora

- Sorteio de tema fica como está (Gui, 27/11). A altura do hero dos índices (Projetos, Equipe, Parcerias) pode ser criticada numa rodada futura.
- Método: o critica-design.md do repo gestao é a fonte; a cópia de leitura fica na seção 0 de notas/critica.md, e toda meta de crítica ou QA a leva (Gui, 5/12). QA sempre completo, 33 páginas.
- Local do evento (Gui, 4/12): sai como o Shotgun manda. Só endereço, sem o nome do espaço, é escolha de divulgação e não é achado.
- Camarim (Gui, 5/12): balcão de retirada em três lugares, Arara, Manual e Espelho; nomes sempre na lógica do camarim; manual oficial no camarim; marca e site com fronteira nebulosa; cores do site como as recomendadas; oculto, compartilhado por link; principais da logo são as de uso real, as outras são alternativas.
- Home (Gui, 4 e 5/12): a abertura fica; a capa do destaque fica só clicável, sem sinal; a festa que acabou sai do destaque no navegador (ABS-28). Sobre: narrativa contínua, sem atalhos; bloco de posição fala "a gente".
- Contato: "só Instagram" é pausa, não regra fixa (Gui, 2/12). A página da WIG tem o e-mail dela; o WhatsApp do Rafa fica fora até o Gui reforçar com ele.
- Acessibilidade (Gui, 2/12): foco na cor do texto, roda vertical move a fila de anos, sem botão de pausa nos letreiros e na parede.
- Ícones (Gui, 5/12): família Arroba, 62 ícones, regras na seção "Ícones" do CLAUDE.md. Versão: correção sobe o terceiro número, ícone novo o segundo, troca de nome ou retirada o primeiro; a Arroba sai como 1.0.0.
- Anel dos botões (Gui, 6/12): boca do @ na Arroba, traço de 2, aberto entre a haste e o braço de baixo da seta prolongados. É peça do site, fora do manifesto: mudar o anel não sobe a versão da família.
- Ações sociais (Gui, 5/12): fica como "em construção" até ter foto e links (GUI-18); vai na próxima meta que mexer em projetos.
- Depende de resposta do Gui: Parada (GUI-17, adiada em 5/12), regras da logo (GUI-19), que destrava o manual de marca (GUI-20).

## Regras do chat

- Fila, sessões, decisões abertas e o que só o Gui faz moram no Linear, projeto "@bsurda". Ler as issues antes de responder sobre fila.
- Coordenador (gestão, 6/12): trabalho de Claude Code sai como meta curta na issue (o que entregar, o que não mexer, como conferir, Closes GUI-n em texto puro), com a linha de ferramenta, modelo e esforço acima, fora da meta. O Gui cola no coordenador, que divide em threads. O chat confere o PR contra a meta.
- Limpeza é a GUI-23, permanente: ao pôr item, tirar os já marcados e passar para Todo.
- Toda issue leva uma etiqueta de Tipo (Sessão, Decisão, Gui faz, Esperando outros).
- Peso de cada achado: regra na seção "Peso de cada achado" do CLAUDE.md. O chat separa os achados nos três grupos antes de escrever correção, com o porquê de cada um em uma linha para o Gui.
- O "Closes GUI-n" do PR em link do Linear não fechou a GUI-317 no merge (5/12): as metas pedem a linha em texto puro; conferir depois de cada merge e passar para Done à mão se preciso.
- Relatório de revisão externa, de crítica ou de QA: conferir cada achado no código e na tela antes de aceitar, e também contra a seção 5 da ficha. Achado que bate em decisão fechada não vira issue.
- Crítica rasa não vira construção (lição da ABS-20): achado que mexe em estrutura ou direção volta ao Gui como direção.
- Desenho gráfico (Gui, 5/12): redesenho de ícone e conceito visual se fazem no chat, com script Python (shapely e cairosvg), prévia publicada como artefato e o código guardado no projeto do Claude (claude/icones-arroba.py; o anel em claude/icones-arroba-anel.py); a thread só aplica. O código vai na própria issue, numa seção recolhível "Código".
- Estudo conceitual: segue a seção "Estudos conceituais" do painel-gestao.md no repo gestao. O chat diz ao Gui por que escolheu o caminho.
- Prévia de desenho (ícones, conceito): o chat confere renderizando os SVGs em tamanho real (16 e 24 px) e ampliado, nos dois temas; o Gui comenta direto na prévia.
- Prévias navegáveis: o chat abre pelo navegador embutido em 390 e 1440 px; para testar a troca do destaque, sobrescreve `Date.now` na página e dispara `visibilitychange`.
- Linear: o número GUI-n de issue nova só se sabe depois de criar. Cancelar issue pelo chat foi barrado (4/12): fica com o Gui.
- GitHub pelo chat: leitura pelo conector e por clone. Disparar workflow pelo chat foi barrado em 6/12: o disparo do confere-site.yml vira item "Gui faz". Thread de nuvem sem WebKit não roda calmo, barra, pilha e destaque; quando a meta pedir essas, o Gui dispara o workflow na branch.

## Onde

festaabsurda.com · homologa.festaabsurda.com · camarim https://festaabsurda.com/camarim · ícones na homologa https://homologa.festaabsurda.com/camarim#icones · prévias da Arroba: navegação https://claude.ai/artifact/13GGiPDDousjSf3yCtG5YJ, festa https://claude.ai/artifact/KpeMN62dTTn7h5x8YbFXks, comunicação https://claude.ai/artifact/D4vWUjh67oCrLNmW6hjDQQ, gestão https://claude.ai/artifact/JhFaG2xXVcoNMb7ZczGWbE, anel https://claude.ai/artifact/3sFc62v6RqZRQs6wTgwnsh · ficha notas/critica.md · checklist da manutenção notas/manutencao.md · prévia sem evento https://tst-vazio-qa.festaabsurda.com · conta Cloudflare "absurda" · Linear: projeto "@bsurda" · regras comuns: https://github.com/guilhermebayara/gestao
