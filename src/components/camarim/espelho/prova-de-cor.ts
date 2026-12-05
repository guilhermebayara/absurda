// Provar um tema e Comparar um uso. As medidas são lidas das células da tabela de contraste, que o
// confere:camarim confere contra o confere:temas. Nada é calculado aqui. O tema provado é o que
// veste o camarim (o seletor da barra); comparar leva a um tema com um toque.

const celula = (tema: string, par: string) =>
  document.querySelector<HTMLTableCellElement>(`tr[data-camarim-tema="${tema}"] td[data-par="${par}"]`);

const temaAtual = () => document.documentElement.dataset.camarimTema ?? document.querySelector<HTMLElement>('tr[data-camarim-tema]')!.dataset.camarimTema!;

// Amostra de um par: a mesma da célula da tabela ("Aa" para leitura, barra para enfeite).
const amostra = (medida: HTMLTableCellElement) => medida.querySelector('.par')!.cloneNode(true) as HTMLElement;

export function iniciarProva(raiz: HTMLElement) {
  const lista = raiz.querySelector<HTMLUListElement>('[data-pares]')!;
  const usos = [...document.querySelectorAll<HTMLTableCellElement>('thead th[data-par]')].slice(0, 10);

  function mostrar() {
    const tema = temaAtual();
    for (const linha of document.querySelectorAll('tr[data-camarim-tema]')) {
      if (linha.getAttribute('data-camarim-tema') === tema) linha.setAttribute('aria-current', 'true');
      else linha.removeAttribute('aria-current');
    }
    lista.replaceChildren(...usos.map(th => {
      const par = th.dataset.par!;
      const medida = celula(tema, par)!;
      const li = document.createElement('li');
      const nome = document.createElement('span');
      nome.textContent = th.querySelector('.uso')!.textContent;
      const razao = document.createElement('strong');
      razao.textContent = medida.querySelector('strong')!.textContent;
      const nivel = document.createElement('small');
      const niveis = [...medida.querySelectorAll<HTMLElement>('.nivel')].map(n => n.textContent!.trim());
      const regra = medida.dataset.cumpre === 'info' ? th.querySelector('.etiqueta')!.textContent!.trim()
        : medida.dataset.cumpre === 'sim' ? 'Dentro da regra' : 'Abaixo da regra do site';
      nivel.textContent = `${niveis.join(' · ')}. ${regra}.`;
      li.append(amostra(medida), nome, razao, nivel);
      return li;
    }));
  }

  document.addEventListener('camarim:tema', mostrar);
  mostrar();
  raiz.hidden = false;
}

export function iniciarComparacao(raiz: HTMLElement) {
  const paleta = raiz.querySelector<HTMLSelectElement>('[data-paleta]')!;
  const uso = raiz.querySelector<HTMLSelectElement>('[data-uso]')!;
  const dentro = raiz.querySelector<HTMLElement>('[data-dentro]')!;
  const abaixo = raiz.querySelector<HTMLElement>('[data-abaixo]')!;

  function mostrar() {
    const par = uso.value;
    const opcao = uso.selectedOptions[0];
    const enfeite = opcao.hasAttribute('data-enfeite');
    const informativo = opcao.dataset.informativo;
    raiz.querySelector('[data-regra]')!.textContent = informativo ? `${informativo}.` : enfeite
      ? 'Enfeite: a regra do site pede 3:1. Toque num tema para vestir o camarim com ele.'
      : 'Leitura: a regra do site pede 4,5:1. Toque num tema para vestir o camarim com ele.';
    const grupos = { sim: [] as HTMLLIElement[], nao: [] as HTMLLIElement[], info: [] as HTMLLIElement[] };
    for (const linha of document.querySelectorAll<HTMLTableRowElement>(`table[data-paleta="${paleta.value}"] tr[data-camarim-tema]`)) {
      const tema = linha.dataset.camarimTema!;
      const medida = celula(tema, par)!;
      const li = document.createElement('li');
      const botao = document.createElement('button');
      botao.type = 'button';
      botao.dataset.vestir = tema;
      botao.textContent = linha.querySelector('th')!.textContent!.trim();
      const razao = document.createElement('span');
      razao.textContent = `${medida.querySelector('strong')!.textContent} · ${medida.querySelector('.nivel')!.textContent!.trim()}`;
      li.append(amostra(medida), botao, razao);
      const estado = medida.dataset.cumpre;
      if (estado === 'sim' || estado === 'nao' || estado === 'info') grupos[estado].push(li);
    }
    for (const [bloco, itens, rotulo] of [
      [dentro, informativo ? grupos.info : grupos.sim, informativo ? 'Informativo' : 'Dentro da regra'],
      [abaixo, grupos.nao, 'Abaixo da regra'],
    ] as const) {
      bloco.hidden = itens.length === 0;
      bloco.querySelector('[data-conta]')!.textContent = `${rotulo} · ${itens.length}`;
      bloco.querySelector('ul')!.replaceChildren(...itens);
    }
  }

  raiz.addEventListener('change', mostrar);
  mostrar();
  raiz.hidden = false;
}
