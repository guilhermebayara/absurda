// O mesmo relógio troca o selo e tira da Home a festa que acabou, com o HTML do build.
export function acompanharAgenda() {
  const agenda = document.querySelector<HTMLElement>('[data-agenda-home]');
  if (!agenda) return;

  const abertura = document.querySelector<HTMLElement>('.abertura')!;
  const paineis = agenda.querySelector<HTMLElement>('[data-paineis]')!;
  const aviso = agenda.querySelector<HTMLElement>('[data-agenda-vazia]')!;
  const atalho = agenda.querySelector<HTMLElement>('.ver-agenda')!;
  const seguintes = agenda.querySelector<HTMLElement>('.seguintes');
  const fila = seguintes?.querySelector<HTMLElement>('.seguintes-fila');
  const cartoes = [...fila?.querySelectorAll<HTMLElement>('.cartao') ?? []];
  const limite = cartoes.length;
  const iniciais = paineis.querySelectorAll<HTMLElement>('.ev-area');
  const reservas = [...agenda.querySelectorAll<HTMLTemplateElement>('template[data-painel]')];
  let eventos = [
    ...iniciais,
    ...reservas.map((reserva) => reserva.content.querySelector<HTMLElement>('.ev-area')!),
  ].map((painel, i) => {
    const selo = painel.querySelector<HTMLElement>('.ev-selo')!;
    const cartao = cartoes[i - 1] ?? reservas[i - iniciais.length]?.content.querySelector<HTMLElement>('.cartao');
    return { painel, selo, comeco: Number(selo.dataset.comeco), termino: Number(selo.dataset.termino), cartao };
  });
  let relogio: number | undefined;

  const acertar = () => {
    window.clearTimeout(relogio);
    if (document.hidden) return;

    const agora = Date.now();
    const destaqueAnterior = eventos[0];
    // Mesmo corte de jaAcabou: o instante do término ainda pertence à festa.
    const restantes = eventos.filter(({ termino }) => agora <= termino);
    const [destaque, ...outros] = restantes;
    if (restantes.length !== eventos.length) {
      const levarFoco = destaque !== destaqueAnterior && destaqueAnterior.painel.contains(document.activeElement);
      const grandes = restantes.slice(0, outros.length === 1 ? 2 : 1);
      const compactos = outros.length > 1 ? outros.slice(0, limite) : [];
      for (const evento of eventos) {
        if (evento.painel.parentElement === paineis && !grandes.includes(evento)) evento.painel.remove();
        if (evento.cartao && evento.cartao.parentElement === fila && !compactos.includes(evento)) evento.cartao.remove();
      }

      for (const evento of grandes) {
        const emDestaque = evento === destaque;
        evento.painel.classList.toggle('ev-destaque', emDestaque);
        evento.selo.hidden = !emDestaque;
        if (evento.painel.parentElement !== paineis) {
          // O painel entra pronto, sem repetir a animação da primeira visita.
          evento.painel.querySelectorAll('[data-anima]').forEach((el) => el.removeAttribute('data-anima'));
          paineis.append(evento.painel);
        }
      }
      for (const { cartao } of compactos) {
        if (cartao && cartao.parentElement !== fila) {
          cartao.removeAttribute('data-anima');
          fila?.append(cartao);
        }
      }
      fila?.style.setProperty('--n', String(compactos.length));
      if (seguintes) seguintes.hidden = compactos.length === 0;
      atalho.hidden = !destaque || compactos.length > 0;
      aviso.hidden = !!destaque;
      abertura.dataset.tema = destaque?.painel.dataset.tema ?? agenda.dataset.agendaHome;
      if (levarFoco) {
        const alvo = destaque?.painel.querySelector<HTMLElement>('.ev-nome') ?? aviso.querySelector('p');
        alvo?.focus({ preventScroll: true });
      }
      eventos = restantes;
      agenda.dispatchEvent(new Event('agenda:atualizada', { bubbles: true }));
    }

    if (!destaque) {
      document.removeEventListener('visibilitychange', acertar);
      return;
    }
    const acontecendo = agora >= destaque.comeco;
    const texto = destaque.selo.querySelector('span')!;
    const rotulo = acontecendo ? 'Acontecendo agora' : 'Próximo evento';
    if (texto.textContent !== rotulo) texto.textContent = rotulo;

    // Um timer só, com a cadência do selo e um despertar na próxima virada se ela cair antes.
    // Ao esconder a aba, ele para. Ao voltar, a lista é conferida de uma vez.
    const ateComeco = acontecendo ? Infinity : destaque.comeco - agora;
    const ateFim = Math.min(...eventos.map(({ termino }) => termino - agora + 1));
    relogio = window.setTimeout(acertar, Math.min(60000, ateComeco, ateFim));
  };

  document.addEventListener('visibilitychange', acertar);
  acertar();
}
