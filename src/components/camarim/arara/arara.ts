// A busca da Arara e a folha de cada tema. Motivo em CLAUDE.md, "Leveza": a busca só filtra o que
// já está na página (nada vai à rede), e a folha de tema é montada só ao abrir, a partir de um
// JSON pequeno, para os 49 temas não pesarem no HTML.

type Tema = { nome: string; paleta: string; codigo: string; onde: string; fundo: string; texto: string; destaque: string };

const semAcento = (texto: string) => texto.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/\s+/g, ' ').trim();

function busca() {
  const caixa = document.querySelector<HTMLElement>('[data-busca-caixa]');
  const campo = caixa?.querySelector('input');
  if (!caixa || !campo) return;
  const conta = caixa.querySelector<HTMLElement>('[data-busca-conta]')!;
  const vazia = document.querySelector<HTMLElement>('[data-busca-vazia]')!;
  const itens = [...document.querySelectorAll<HTMLElement>('main [data-busca]')];
  const grupos = [...document.querySelectorAll<HTMLElement>('main [data-grupo-busca]')];
  const paletas = [...document.querySelectorAll<HTMLDetailsElement>('main details.paleta')];
  caixa.hidden = false;
  let espera = 0;

  function filtrar() {
    const termos = semAcento(campo!.value).split(' ').filter(Boolean);
    let achados = 0;
    for (const item of itens) {
      const acha = termos.every((termo) => item.dataset.busca!.includes(termo));
      item.hidden = !acha;
      if (acha) achados++;
    }
    for (const grupo of grupos) grupo.hidden = termos.length > 0 && !grupo.querySelector('[data-busca]:not([hidden])');
    // Com busca, a paleta que tem resultado abre; sem busca, todas voltam a fechar.
    // (Paletas com name abrem uma de cada vez; na busca o name sai para abrir várias.)
    for (const paleta of paletas) {
      if (termos.length) { paleta.removeAttribute('name'); paleta.open = !!paleta.querySelector('[data-busca]:not([hidden])'); }
      else { paleta.open = false; paleta.setAttribute('name', 'paleta'); }
    }
    vazia.hidden = termos.length === 0 || achados > 0;
    window.clearTimeout(espera);
    // O número sai depois de uma pausa na digitação, para o leitor de tela não ler cada letra.
    espera = window.setTimeout(() => {
      conta.textContent = termos.length === 0 ? '' : achados === 1 ? '1 item' : `${achados} itens`;
    }, 400);
  }
  campo.addEventListener('input', filtrar);
}

function folhaDosTemas() {
  const dados = JSON.parse(document.getElementById('arara-temas')!.textContent!) as Record<string, Tema>;
  const dialogo = document.querySelector<HTMLDialogElement>('[data-folha]')!;
  const titulo = dialogo.querySelector<HTMLElement>('[data-folha-titulo]')!;
  const corpo = dialogo.querySelector<HTMLElement>('[data-folha-corpo]')!;
  let quemAbriu: HTMLElement | null = null;

  const el = <K extends keyof HTMLElementTagNameMap>(tag: K, texto?: string, classe?: string) => {
    const no = document.createElement(tag);
    if (texto) no.textContent = texto;
    if (classe) no.className = classe;
    return no;
  };
  const parte = (nome: string, ...filhos: Node[]) => {
    const secao = el('div', undefined, 'parte');
    secao.append(el('h4', nome), ...filhos);
    return secao;
  };
  const linhaDeCor = (rotulo: string, cor: string) => {
    const botao = el('button', undefined, 'cor-linha');
    botao.type = 'button';
    botao.dataset.copiar = cor;
    const amostra = el('i');
    amostra.style.background = cor;
    amostra.setAttribute('aria-hidden', 'true');
    const nome = el('span');
    nome.append(el('b', rotulo), ' ', el('code', cor));
    const acao = el('span', 'Copiar', 'acao');
    acao.dataset.copiado = '';
    botao.append(amostra, nome, acao);
    return botao;
  };

  function abrir(id: string, origem: HTMLElement | null) {
    const tema = dados[id];
    if (!tema) return;
    const todas = el('button', 'Copiar as três', 'botao-p');
    todas.type = 'button';
    todas.dataset.copiar = `fundo ${tema.fundo}, texto ${tema.texto}, destaque ${tema.destaque}`;
    const vestir = el('button', 'Vestir o camarim', 'botao-p cheio');
    vestir.type = 'button';
    vestir.dataset.vestir = id;
    const botoes = el('p', undefined, 'botoes-folha');
    botoes.append(todas, ' ', vestir);
    const contraste = el('a', 'Ver o contraste de cada par');
    contraste.href = `/camarim/espelho?tema=${encodeURIComponent(id)}#contraste`;
    const regra = el('p', 'Texto sobre o fundo pede 4,5:1. O destaque é cor de enfeite e pede 3:1: texto pequeno em destaque usa a cor de destaque para texto, que o site calcula. ');
    regra.append(contraste, '.');
    const codigo = el('p');
    codigo.append(el('code', tema.codigo), ', em ', el('code', 'src/lib/temas.ts'), `. ${tema.onde}`);
    const conteudo = document.createDocumentFragment();
    conteudo.append(
      el('p', `Paleta ${tema.paleta}.`),
      parte('Pegar', linhaDeCor('Fundo', tema.fundo), linhaDeCor('Texto', tema.texto), linhaDeCor('Destaque', tema.destaque), botoes),
      parte('Regra', regra),
      parte('No código', codigo),
    );
    if (dialogo.open) dialogo.close();
    titulo.textContent = tema.nome;
    corpo.replaceChildren(conteudo);
    quemAbriu = origem;
    dialogo.showModal();
    titulo.focus();
  }
  dialogo.addEventListener('close', () => { quemAbriu?.focus(); quemAbriu = null; });

  for (const botao of document.querySelectorAll<HTMLButtonElement>('[data-tema-ficha]')) botao.hidden = false;
  document.addEventListener('click', (evento) => {
    const botao = (evento.target as Element).closest<HTMLElement>('[data-tema-ficha]');
    if (botao) abrir(botao.dataset.temaFicha!, botao);
  });

  // Endereço de um tema (#TEMAS_DO_SITE-3, como no Camarim antigo): abre a paleta e leva até ele.
  const alvo = location.hash.length > 1 ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null;
  if (alvo?.classList.contains('tema-cartao')) {
    const paleta = alvo.closest('details');
    if (paleta) paleta.open = true;
    alvo.scrollIntoView({ block: 'center' });
  }
}

export function iniciarArara() {
  busca();
  folhaDosTemas();
}
