// O que as três páginas do Camarim fazem no navegador: copiar em um toque, abrir a folha de um
// item e vestir um tema. Motivo de cada um em CLAUDE.md, "Leveza". Sem JavaScript, os códigos ficam
// na tela para selecionar, os downloads são links comuns e as fichas ficam à vista no fim da página.

type Tema = [id: string, nome: string, fundo: string, texto: string, destaque: string];
type Paleta = { nome: string; temas: Tema[] };

const raiz = document.documentElement;

function copiar() {
  if (!navigator.clipboard) return;
  raiz.classList.add('copia');
  let aviso: HTMLElement | undefined;
  let temporizador: number;
  function limparAviso() {
    clearTimeout(temporizador);
    aviso?.remove();
    aviso = undefined;
  }
  document.addEventListener('camarim:tema', limparAviso);
  document.addEventListener('click', async (evento) => {
    const botao = (evento.target as Element).closest<HTMLElement>('[data-copiar]');
    if (!botao) return;
    evento.preventDefault();
    limparAviso();
    const valor = botao.dataset.copiar!;
    const retorno = document.createElement('span');
    retorno.className = 'retorno-copia';
    retorno.setAttribute('role', 'status');
    botao.after(retorno);
    aviso = retorno;
    try {
      await navigator.clipboard.writeText(valor);
      if (aviso !== retorno) return;
      retorno.textContent = 'Copiado';
      temporizador = window.setTimeout(limparAviso, 1400);
    } catch {
      const codigo = document.createElement('code');
      codigo.textContent = valor;
      retorno.replaceChildren('Não foi possível copiar. Selecione o valor para copiar manualmente: ', codigo);
    }
  });
}

/** A folha: recebe o foco ao abrir, fecha com Esc e com toque fora e devolve o foco a quem abriu. */
function folha() {
  const dialogo = document.querySelector<HTMLDialogElement>('[data-folha]')!;
  const titulo = dialogo.querySelector<HTMLElement>('[data-folha-titulo]')!;
  const corpo = dialogo.querySelector<HTMLElement>('[data-folha-corpo]')!;
  let quemAbriu: HTMLElement | null = null;
  let devolver: (() => void) | null = null;

  function abrir(nome: string, conteudo: HTMLElement | DocumentFragment, origem: HTMLElement | null, endereco?: string) {
    if (dialogo.open) dialogo.close();
    titulo.textContent = nome;
    corpo.replaceChildren(conteudo);
    quemAbriu = origem;
    dialogo.showModal();
    titulo.focus();
    if (endereco) history.replaceState(null, '', endereco);
  }

  function abrirFicha(id: string, origem: HTMLElement | null) {
    const ficha = document.getElementById(id);
    if (!ficha?.classList.contains('ficha-item')) return false;
    const lugar = ficha.parentElement!;
    const depois = ficha.nextSibling;
    abrir(ficha.querySelector('h3')?.textContent ?? '', ficha as HTMLElement, origem, '#' + id);
    devolver = () => lugar.insertBefore(ficha, depois);
    return true;
  }

  dialogo.addEventListener('close', () => {
    devolver?.();
    devolver = null;
    corpo.replaceChildren();
    if (location.hash) history.replaceState(null, '', location.pathname + location.search);
    quemAbriu?.focus();
    quemAbriu = null;
  });
  dialogo.addEventListener('click', (evento) => {
    // Toque no fundo escurecido (fora do cartão) fecha.
    if (evento.target === dialogo) dialogo.close();
    if ((evento.target as Element).closest('[data-fecha]')) dialogo.close();
  });
  document.addEventListener('click', (evento) => {
    const link = (evento.target as Element).closest<HTMLAnchorElement>('a[data-ficha]');
    if (link && abrirFicha(link.dataset.ficha!, link)) evento.preventDefault();
  });
  // Endereço direto para uma ficha (#logo-completo, por exemplo): abre a folha.
  const pedido = location.hash.length > 1 ? decodeURIComponent(location.hash.slice(1)) : '';
  if (pedido) requestAnimationFrame(() => abrirFicha(pedido, null));

  return { abrir, dialogo };
}

function temas(abrir: ReturnType<typeof folha>['abrir']) {
  const paletas = JSON.parse(document.getElementById('camarim-temas')!.textContent!) as Paleta[];
  const porId = new Map(paletas.flatMap(({ temas }) => temas.map((tema) => [tema[0], tema] as const)));
  let atual = raiz.dataset.camarimTema ?? paletas[0].temas[0][0];

  function marcar() {
    const tema = porId.get(atual)!;
    for (const alvo of document.querySelectorAll('[data-tema-nome]')) alvo.textContent = tema[1];
    for (const botao of document.querySelectorAll<HTMLElement>('[data-vestir]')) botao.setAttribute('aria-pressed', String(botao.dataset.vestir === atual));
  }

  function vestir(id: string) {
    const tema = porId.get(id);
    if (!tema) return;
    const [, , fundo, texto, destaque] = tema;
    raiz.style.setProperty('--fundo', fundo);
    raiz.style.setProperty('--texto', texto);
    raiz.style.setProperty('--destaque', destaque);
    (window as any).__derivadas?.(fundo, texto, destaque);
    raiz.dataset.camarimTema = id;
    atual = id;
    try { sessionStorage.setItem('camarim-tema', id); } catch {}
    marcar();
    document.dispatchEvent(new CustomEvent('camarim:tema', { detail: id }));
  }

  // O seletor é montado só quando abre: sem JavaScript ele não serve, então não pesa no HTML.
  function seletor() {
    const lista = document.createElement('div');
    lista.className = 'temas-folha';
    const aviso = document.createElement('p');
    aviso.textContent = 'O camarim inteiro troca de cor, com as amostras. Vale nas três páginas até fechar a aba.';
    lista.append(aviso);
    for (const { nome, temas } of paletas) {
      const secao = document.createElement('section');
      const titulo = document.createElement('h3');
      titulo.textContent = `${nome} · ${temas.length}`;
      const ul = document.createElement('ul');
      for (const [id, nomeDoTema, fundo, texto, destaque] of temas) {
        const li = document.createElement('li');
        const botao = document.createElement('button');
        botao.type = 'button';
        botao.dataset.vestir = id;
        botao.title = nomeDoTema;
        botao.setAttribute('aria-pressed', String(id === atual));
        botao.innerHTML = `<i class="tom" aria-hidden="true" style="--f:${fundo};--t:${texto};--d:${destaque}"></i><span class="so-leitor"></span>`;
        botao.querySelector('.so-leitor')!.textContent = nomeDoTema;
        li.append(botao);
        ul.append(li);
      }
      secao.append(titulo, ul);
      lista.append(secao);
    }
    return lista;
  }

  document.addEventListener('click', (evento) => {
    const alvo = evento.target as Element;
    const botao = alvo.closest<HTMLElement>('[data-vestir]');
    if (botao) vestir(botao.dataset.vestir!);
    const abre = alvo.closest<HTMLElement>('[data-abre-temas]');
    if (abre) abrir('Vestir um tema', seletor(), abre);
  });
  for (const botao of document.querySelectorAll<HTMLElement>('[data-abre-temas]')) botao.hidden = false;
  marcar();
  return { vestir, atual: () => atual };
}

export function iniciarCamarim() {
  copiar();
  const { abrir } = folha();
  const tema = temas(abrir);
  (window as any).__camarim = { vestir: tema.vestir, atual: tema.atual };
}
