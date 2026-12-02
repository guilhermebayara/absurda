// Conceito da família de ícones (ABS-15, GUI-206). Só da branch tst-icones-conceito-2: não vai
// para a homologação. A prévia /icones-conceito e o script scripts/icones-conceito.mjs leem daqui.
//
// A ordem vem da marca (Gui): primeiro o círculo do @, depois a escrita, por último os cortes.
// A tem círculo e escrita; B acrescenta os cortes.
// Tela 24 x 24, área útil 2 a 22, traço 2 com o centro no inteiro (as bordas caem no pixel).
// Cada ícone tem um esqueleto só, desenhado uma vez. O traço é o desenho com contorno; o cheio
// usa o mesmo esqueleto e preenche o miolo, com furos (máscara) onde a leitura pede vazado.
// A proposta B é a A mais um corte da logo por ícone (`corteB`), aplicado por máscara ao traço e
// ao cheio; ícone sem `corteB` fica como na A.

const P = 'fill="currentColor" stroke="none"';
const PT = 'fill="currentColor"';
const PRETO = 'fill="#000" stroke="none"';

/** Número com no máximo três casas, sem zero sobrando. @param {number} n */
const n = (n) => String(Math.round(n * 1000) / 1000);

/**
 * Traço diagonal com as pontas cortadas na horizontal, como as pernas do A da logo. A espessura
 * (2) é medida perpendicular ao traço, igual à dos traços retos.
 * @param {number} x1 @param {number} y1 @param {number} x2 @param {number} y2 @param {string} [atributos]
 */
export function perna(x1, y1, x2, y2, atributos = P) {
  const seno = Math.abs(y2 - y1) / Math.hypot(x2 - x1, y2 - y1);
  const meia = 1 / seno;
  return `<polygon ${atributos} points="${n(x1 - meia)},${n(y1)} ${n(x1 + meia)},${n(y1)} ${n(x2 + meia)},${n(y2)} ${n(x2 - meia)},${n(y2)}"/>`;
}

/**
 * Fatia da proposta B: faixa de 2 (medida perpendicular) na diagonal de 2 para 1 que sobe para a
 * direita ("/"), como as guias que cortam as letras da logo. Centro (cx, cy), meio comprimento m.
 * @param {number} cx @param {number} cy @param {number} [m]
 */
export function fatia(cx, cy, m = 2.5) {
  const ux = 1 / Math.sqrt(5), uy = -2 / Math.sqrt(5); // direção 2:1 subindo
  const nx = 2 / Math.sqrt(5), ny = 1 / Math.sqrt(5); // perpendicular, meia largura 1
  const a = [cx - ux * m, cy - uy * m], b = [cx + ux * m, cy + uy * m];
  const pts = [[a[0] + nx, a[1] + ny], [b[0] + nx, b[1] + ny], [b[0] - nx, b[1] - ny], [a[0] - nx, a[1] - ny]];
  return `<polygon ${PRETO} points="${pts.map(([x, y]) => `${n(x)},${n(y)}`).join(' ')}"/>`;
}

/**
 * Corte de ponta na proposta B: tira tudo o que fica do lado `lado` de uma reta 2:1 ("/") que passa
 * por (cx, cy), numa caixa de meia altura h. `lado` -1 tira à esquerda, 1 tira à direita.
 * @param {number} cx @param {number} cy @param {-1|1} lado @param {number} [h] @param {number} [largura]
 */
export function ponta(cx, cy, lado, h = 1.6, largura = 3) {
  // Na reta "/", x = cx - (y - cy) / 2.
  const x = (y) => cx - (y - cy) / 2;
  const y1 = cy - h, y2 = cy + h;
  const pts = lado < 0
    ? [[x(y1), y1], [x(y1) - largura, y1], [x(y2) - largura, y2], [x(y2), y2]]
    : [[x(y1), y1], [x(y1) + largura, y1], [x(y2) + largura, y2], [x(y2), y2]];
  return `<polygon ${PRETO} points="${pts.map(([a, b]) => `${n(a)},${n(b)}`).join(' ')}"/>`;
}

/** Caixa com canto de raio 4 (o arco do D e do B), pelo centro do traço. @param {number} x1 @param {number} y1 @param {number} x2 @param {number} y2 */
const caixa = (x1, y1, x2, y2, r = 4) => `M${x1} ${y1 + r}A${r} ${r} 0 0 1 ${x1 + r} ${y1}H${x2 - r}A${r} ${r} 0 0 1 ${x2} ${y1 + r}V${y2 - r}A${r} ${r} 0 0 1 ${x2 - r} ${y2}H${x1 + r}A${r} ${r} 0 0 1 ${x1} ${y2 - r}Z`;

// Ingresso: cantos de raio 4 e os dois recortes de raio 2 no meio das laterais.
const INGRESSO = 'M7 6H17A4 4 0 0 1 21 10A2 2 0 0 0 21 14A4 4 0 0 1 17 18H7A4 4 0 0 1 3 14A2 2 0 0 0 3 10A4 4 0 0 1 7 6Z';

// Alfinete: cabeça de raio 5 em (12, 8) e lados tangentes na diagonal de 2 para 1 (a ponta é o
// vértice do A de cabeça para baixo). Ponta em y = 8 + 5 / sen(26,57°).
const raioAlfinete = 5, cAlf = 8;
const dAlf = raioAlfinete * Math.sqrt(5);
const tx = raioAlfinete * 2 / Math.sqrt(5), ty = raioAlfinete / Math.sqrt(5);
const alfinete = `M12 ${n(cAlf + dAlf)}L${n(12 - tx)} ${n(cAlf + ty)}A5 5 0 1 1 ${n(12 + tx)} ${n(cAlf + ty)}Z`;

// Cifrão: S de dois círculos de raio 3,5, terminais nas 3 e nas 9 horas.
const sCifrao = (r, cy1, cy2, cx = 12) => `M${n(cx + r)} ${n(cy1)}A${r} ${r} 0 1 0 ${n(cx)} ${n(cy1 + r)}A${r} ${r} 0 1 1 ${n(cx - r)} ${n(cy2)}`;

// ---------------------------------------------------------------------------------------------
// Proposta C (pedido do Gui, depois de ver A e B): mais ousada. O ângulo não precisa ser o da
// marca, só consistente dentro do ícone: como a marca tira os ângulos do @, cada ícone tira um
// ângulo de uma parte de si e usa esse ângulo nos terminais e no corte que abre a forma. Segue a
// lógica da logo (círculo, escrita, corte), não a literalidade.

const BRANCO = 'fill="#fff" stroke="none"';
const rad = (g) => (g * Math.PI) / 180;
const pts = (lista) => lista.map(([x, y]) => `${n(x)},${n(y)}`).join(' ');

/**
 * Talho: tira (ou devolve, com `cor` branca) o lado `lado` de uma reta que passa por (px, py) no
 * ângulo `graus` (y para baixo), numa caixa de raio r. É o terminal cortado no ângulo do ícone.
 * @param {number} px @param {number} py @param {number} graus @param {-1|1} lado @param {number} [r] @param {string} [cor]
 */
export function talho(px, py, graus, lado, r = 3, cor = PRETO) {
  const ux = Math.cos(rad(graus)), uy = Math.sin(rad(graus));
  const nx = -uy * lado, ny = ux * lado;
  return `<polygon ${cor} points="${pts([[px - ux * r, py - uy * r], [px + ux * r, py + uy * r], [px + ux * r + nx * r, py + uy * r + ny * r], [px - ux * r + nx * r, py - uy * r + ny * r]])}"/>`;
}

/** Faixa de meia largura `meia` em volta do segmento (x1, y1) a (x2, y2). @param {number} x1 @param {number} y1 @param {number} x2 @param {number} y2 @param {number} meia @param {string} [cor] */
export function faixa(x1, y1, x2, y2, meia, cor = PRETO) {
  const c = Math.hypot(x2 - x1, y2 - y1), nx = (-(y2 - y1) / c) * meia, ny = ((x2 - x1) / c) * meia;
  return `<polygon ${cor} points="${pts([[x1 + nx, y1 + ny], [x2 + nx, y2 + ny], [x2 - nx, y2 - ny], [x1 - nx, y1 - ny]])}"/>`;
}

/** Cunha em volta de (cx, cy), do raio r1 ao r2, entre os ângulos g1 e g2. @param {number} cx @param {number} cy @param {number} r1 @param {number} r2 @param {number} g1 @param {number} g2 @param {string} [cor] */
export function cunha(cx, cy, r1, r2, g1, g2, cor = PRETO) {
  const p = (r, g) => [cx + r * Math.cos(rad(g)), cy + r * Math.sin(rad(g))];
  return `<polygon ${cor} points="${pts([p(r1, g1), p(r2, g1), p(r2, (g1 + g2) / 2), p(r2, g2), p(r1, g2)])}"/>`;
}

/** Máscara de 24 x 24: branco tudo, depois o que vier (preto tira, branco devolve). @param {string} id @param {string} conteudo */
const mascara = (id, conteudo) => `<mask id="${id}" maskUnits="userSpaceOnUse" x="0" y="0" width="24" height="24"><rect width="24" height="24" fill="#fff"/><g stroke-width="2">${conteudo}</g></mask>`;
/** Grupo com máscara. @param {string} id @param {string} corpo @param {string} conteudo */
const comMascara = (id, corpo, conteudo) => `${mascara(id, conteudo)}<g mask="url(#${id})">${corpo}</g>`;

// Cata-vento do mais e do fechar: cada braço termina cortado a 45° (a diagonal do quadrado do
// próprio mais), sempre do mesmo lado, girando. O fechar é o mesmo mais, girado 45°.
const catavento = (ponta, cor = PRETO) => [0, 90, 180, 270].map((g) => `<g transform="rotate(${g} 12 12)">${talho(12, ponta, 45, -1, 3, cor)}</g>`).join('');
const braco = (meio) => `M12 ${12 - meio}V${12 + meio}M${12 - meio} 12H${12 + meio}`;

// Cifrão da C: o S em dois arcos, a barra de cima a baixo, e o S aberto onde a barra passa.
const sAberto = (r, cy1, cy2) => `M${n(12 + r * Math.cos(rad(-30)))} ${n(cy1 + r * Math.sin(rad(-30)))}A${r} ${r} 0 1 0 12 ${cy1 + r}A${r} ${r} 0 1 1 ${n(12 + r * Math.cos(rad(150)))} ${n(cy2 + r * Math.sin(rad(150)))}`;

// Ingresso da C: mordidas de raio 2 em cima e embaixo do picote (x = 15), e um furo de raio 1 no meio.
const ING_C = 'M7 6H13A2 2 0 0 0 17 6A4 4 0 0 1 21 10V14A4 4 0 0 1 17 18A2 2 0 0 0 13 18H7A4 4 0 0 1 3 14V10A4 4 0 0 1 7 6Z';

/**
 * @typedef {{ id: string, nome: string, guia: string, traco: string, cheio: string,
 *   furosCheio?: string, tracoB?: string, cheioB?: string, corteB?: string, semCorteNoCheio?: boolean, semFurosNaB?: boolean, notaB: string, alternativa?: boolean,
 *   leitura: string, c?: { angulo: string, nota: string, leitura: string, traco: (u: string) => string, cheio: (u: string) => string } }} Icone
 */

/** @type {Icone[]} */
export const icones = [
  {
    id: 'seta', nome: 'Seta (botão)', guia: 'ret-h',
    // Ponta = vértice do A deitado: pernas a 26,57° do eixo (8 para 4).
    traco: '<path d="M3 12H19M11 8l8 4-8 4"/>',
    cheio: `<path d="M3 12H12"/><path ${PT} d="M11 8l8 4-8 4Z"/>`,
    corteB: ponta(4, 12, -1),
    notaB: 'Ponta de trás cortada na diagonal de 2 para 1.',
    leitura: 'seta, ir',
  },
  {
    id: 'externo', nome: 'Link externo', guia: 'quadrado',
    // Caixa aberta no canto e seta a 45°, com a ponta no ângulo do A girado (pernas 1:3 e 3:1).
    traco: '<path d="M10 4H8A4 4 0 0 0 4 8V16A4 4 0 0 0 8 20H16A4 4 0 0 0 20 16V14"/><path d="M11 13L20 4M14 6l6-2-2 6"/>',
    cheio: `<path d="M10 4H8A4 4 0 0 0 4 8V16A4 4 0 0 0 8 20H16A4 4 0 0 0 20 16V14"/><path d="M11 13L17 7"/><path ${PT} d="M14 6l6-2-2 6Z"/>`,
    corteB: `${ponta(10, 4, 1)}${ponta(20, 14, -1, 2.2)}`,
    notaB: 'Os dois terminais da abertura cortados na diagonal de 2 para 1, como as letras da logo.',
    leitura: 'abrir fora, link externo',
  },
  {
    id: 'mais', nome: 'Mais', guia: 'quadrado',
    traco: '<path d="M12 4V20M4 12H20"/>',
    cheio: `<circle ${P} cx="12" cy="12" r="10"/>`,
    furosCheio: '<path stroke="#000" d="M12 7V17M7 12H17"/>',
    notaB: 'Fica como na A: um corte tiraria peça.',
    leitura: 'mais, adicionar',
  },
  {
    id: 'fechar', nome: 'Fechar', guia: 'quadrado',
    // X a 45°, terminal reto.
    traco: '<path d="M5 5L19 19M19 5L5 19"/>',
    cheio: `<circle ${P} cx="12" cy="12" r="10"/>`,
    furosCheio: '<path stroke="#000" d="M8 8L16 16M16 8L8 16"/>',
    notaB: 'Fica como na A: um corte tiraria peça.',
    leitura: 'fechar, X',
  },
  {
    id: 'local', nome: 'Local', guia: 'ret-v',
    // Anel e vértice do A: o @ da logo, na metáfora do alfinete.
    traco: `<path d="${alfinete}"/><circle ${P} cx="12" cy="8" r="2"/>`,
    cheio: `<path ${PT} d="${alfinete}"/>`,
    furosCheio: `<circle ${PRETO} cx="12" cy="8" r="2"/>`,
    corteB: fatia(9.9, 15.2, 2.4),
    notaB: 'Fatia 2:1 no lado esquerdo, perto da ponta: o anel aberto embaixo, à esquerda, como o @.',
    leitura: 'local, endereço, mapa',
  },
  {
    id: 'camera', nome: 'Câmera (crédito)', guia: 'ret-h',
    traco: `<path d="${caixa(3, 6, 21, 20)}"/><path d="M8 6L9 4H15L16 6"/><circle cx="12" cy="13" r="3"/>`,
    cheio: `<path ${PT} d="${caixa(3, 6, 21, 20)}"/><path ${PT} d="M8 6L9 4H15L16 6Z"/>`,
    furosCheio: '<circle stroke="#000" cx="12" cy="13" r="3"/>',
    corteB: `<polygon ${PRETO} points="6,14.1 12.6,14.1 15,18.9 6,18.9"/>`, semCorteNoCheio: true,
    notaB: 'A lente abre como o anel do @: embaixo, à esquerda, com corte horizontal de um lado e 2:1 do outro. No cheio a lente é vazada e fica como na A.',
    leitura: 'câmera, foto',
  },
  {
    id: 'data', nome: 'Data', guia: 'quadrado',
    traco: `<path d="${caixa(4, 6, 20, 21)}"/><path d="M4 11H20M8 3V8M16 3V8"/>`,
    cheio: `<path d="${caixa(4, 6, 20, 21)}"/><path ${PT} d="M4 11V10A4 4 0 0 1 8 6H16A4 4 0 0 1 20 10V11Z"/><path d="M8 3V8M16 3V8"/>`,
    corteB: fatia(12, 11, 1.5),
    notaB: 'Fatia 2:1 no meio da linha do cabeçalho. Na borda de fora, o corte fazia a data ler como balão de conversa.',
    leitura: 'calendário, data',
  },
  {
    id: 'ingresso', nome: 'Ingresso', guia: 'ret-h',
    traco: `<path d="${INGRESSO}"/><path d="M15 9V11M15 13V15"/>`,
    cheio: `<path ${PT} d="${INGRESSO}"/>`,
    furosCheio: '<path stroke="#000" d="M15 9V11M15 13V15"/>',
    tracoB: `<path d="${INGRESSO}"/>`, semFurosNaB: true,
    corteB: fatia(15, 12, 8),
    notaB: 'O picote vira a fatia 2:1, de cima a baixo: o canhoto destacado. Na borda de fora, o corte lia como balão.',
    leitura: 'ingresso, tíquete',
  },
  {
    id: 'instagram', nome: 'Instagram', guia: 'quadrado',
    // Desenho oficial da rede (princípio 11): só o peso e a cor são da família.
    traco: `<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle ${P} cx="17.5" cy="6.5" r="1.25"/>`,
    cheio: `<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle ${P} cx="17.5" cy="6.5" r="1.25"/>`,
    notaB: 'Desenho oficial da rede; nenhum corte (princípio 11).',
    leitura: 'Instagram',
  },
  {
    id: 'pessoa', nome: 'Pessoa', guia: 'circulo',
    traco: '<circle cx="12" cy="7" r="4"/><path d="M5 22A7 7 0 0 1 19 22"/>',
    cheio: `<circle ${P} cx="12" cy="7" r="5"/><path ${P} d="M4 22A8 8 0 0 1 20 22Z"/>`,
    notaB: 'Fica como na A: o corte no ombro lia como pessoa partida (o erro da ABS-14).',
    leitura: 'pessoa, perfil',
  },
  {
    id: 'despesa', nome: 'Despesa (cifrão)', guia: 'ret-v',
    traco: `<path d="${sCifrao(3.5, 8.5, 15.5)}"/><path d="M12 2V6M12 18V22"/>`,
    cheio: `<circle ${P} cx="12" cy="12" r="10"/>`,
    furosCheio: `<g stroke="#000"><path d="${sCifrao(2.5, 9.5, 14.5)}"/><path d="M12 5V8M12 16V19"/></g>`,
    corteB: `${ponta(15.5, 8.6, 1, 2, 2)}${ponta(8.5, 15.4, -1, 2, 2)}`, semCorteNoCheio: true,
    notaB: 'Terminais do S cortados na diagonal de 2 para 1, como o S da logo. No cheio (moeda) fica como na A: o S é vazado e o corte some.',
    leitura: 'dinheiro, valor',
  },
  {
    id: 'despesa-rs', nome: 'Despesa (R$)', guia: 'ret-h', alternativa: true,
    // R da logo (perna em 2:1) e o mesmo cifrão, menor.
    traco: `<path d="M4 19V5H7A3 3 0 0 1 7 11H4"/>${perna(7, 11, 11, 19)}<path d="${sCifrao(3, 8, 14, 17.5)}"/><path d="M17.5 3V6M17.5 17V20"/>`,
    cheio: `<path ${PT} d="M4 19V5H7A3 3 0 0 1 7 11H4Z"/>${perna(7, 11, 11, 19)}<path d="${sCifrao(3, 8, 14, 17.5)}"/><path d="M17.5 3V6M17.5 17V20"/>`,
    corteB: ponta(20.5, 8.1, 1, 2, 2),
    notaB: 'Terminal de cima do S cortado em 2:1.',
    leitura: 'R$, reais',
  },
  {
    id: 'editar', nome: 'Editar', guia: 'quadrado',
    // Lápis a 45°: ponta no ângulo do vértice do A (53°), fundo redondo como o U.
    traco: '<path d="M4 20L6 14L17 3A2.828 2.828 0 0 1 21 7L10 18Z"/><path d="M14 6L18 10"/>',
    cheio: `<path ${PT} d="M4 20L6 14L17 3A2.828 2.828 0 0 1 21 7L10 18Z"/>`,
    furosCheio: '<path stroke="#000" d="M12.5 4.5L19.5 11.5"/>',
    notaB: 'Fica como na A: a fatia em 2:1 atravessaria o lápis torta, e a ponta é a peça que lê.',
    leitura: 'editar, lápis',
  },
];

// O desenho da C de cada ícone: funções que recebem o id único das máscaras.
const ALF_ABRE = 215; // onde o alfinete abre: em cima, à esquerda, pelo raio que sai do furo
const pAlf = (r) => [12 + r * Math.cos(rad(ALF_ABRE)), 8 + r * Math.sin(rad(ALF_ABRE))];
const LENTE = (r) => [12 + r * Math.cos(rad(-45)), 13 + r * Math.sin(rad(-45))];
const DATA_C = 'M8 6H16A4 4 0 0 1 20 10V16L15 21H8A4 4 0 0 1 4 17V10A4 4 0 0 1 8 6Z';
const LAPIS_C = 'M4 20L5 15L16 4L20 8L9 19Z';
const sC = (r, cy1, cy2, g = 20) => `M${n(12 + r * Math.cos(rad(-g)))} ${n(cy1 - r * Math.sin(rad(g)))}A${r} ${r} 0 1 0 12 ${cy1 + r}A${r} ${r} 0 1 1 ${n(12 - r * Math.cos(rad(g)))} ${n(cy2 + r * Math.sin(rad(g)))}`;
const pontasS = (r, cy1, cy2, cor = PRETO, g = 20, x = 12 + r * Math.cos(rad(g)) - 0.3) => `${talho(x, cy1 - r * Math.sin(rad(g)), 90, -1, 3, cor)}${talho(24 - x, cy2 + r * Math.sin(rad(g)), 90, 1, 3, cor)}`;

/** @type {Record<string, { angulo: string, nota: string, leitura: string, traco: (u: string) => string, cheio: (u: string) => string }>} */
const C = {
  seta: {
    angulo: '45°, das farpas da ponta.',
    nota: 'Tudo termina em 45°: a cauda cortada em diagonal e as farpas, que já são 45°.',
    leitura: 'seta, ir',
    traco: (u) => comMascara(`c-${u}`, '<path d="M1 12H18"/><path d="M12 5L19 12L12 19"/>', talho(3, 12, -45, -1)),
    cheio: (u) => comMascara(`c-${u}`, `<path d="M1 12H13"/><path ${PT} d="M12 5L19 12L12 19Z"/>`, talho(3, 12, -45, -1)),
  },
  externo: {
    angulo: '45°, da seta.',
    nota: 'A seta sai da caixa por um corte do próprio ângulo dela: o canto da caixa some na passagem. Pontas e cauda em 45°.',
    leitura: 'abrir fora, link externo',
    traco: (u) => comMascara(`c-${u}`, `<path d="${caixa(3, 7, 17, 21)}"/>`, faixa(8.6, 15.4, 22, 2, 3)) +
      `<path d="M10 14L20.5 3.5"/><polygon ${P} points="13,4 15,2 22,2 22,9 20,11 20,4"/>`,
    cheio: (u) => comMascara(`c-${u}`, `<path ${PT} d="${caixa(3, 7, 17, 21)}"/>`, faixa(8.6, 15.4, 22, 2, 3)) +
      `<path d="M10 14L17 7"/><polygon ${P} points="13,4 15,2 22,2 22,9 20,11"/>`,
  },
  mais: {
    angulo: '45°, da diagonal do quadrado do próprio mais.',
    nota: 'Cata-vento: cada braço termina cortado em 45°, sempre do mesmo lado, girando. Nenhuma peça a menos.',
    leitura: 'mais, adicionar',
    traco: (u) => comMascara(`c-${u}`, `<path d="${braco(10)}"/>`, catavento(3)),
    cheio: (u) => comMascara(`c-${u}`, `<circle ${P} cx="12" cy="12" r="10"/>`, `<path stroke="#000" d="${braco(6)}"/>${catavento(7, BRANCO)}`),
  },
  fechar: {
    angulo: 'O do mais: o fechar é o mais girado 45°.',
    nota: 'O mesmo cata-vento do mais, girado: os cortes caem na horizontal e na vertical.',
    leitura: 'fechar, X',
    traco: (u) => `<g transform="rotate(45 12 12)">${comMascara(`c-${u}`, `<path d="${braco(10)}"/>`, catavento(3))}</g>`,
    cheio: (u) => `<g transform="rotate(45 12 12)">${comMascara(`c-${u}`, `<circle ${P} cx="12" cy="12" r="10"/>`, `<path stroke="#000" d="${braco(6)}"/>${catavento(7, BRANCO)}`)}</g>`,
  },
  local: {
    angulo: 'O raio que sai do furo (215°).',
    nota: 'O alfinete abre como o anel do @, em cima, à esquerda, num corte que sai do furo. No cheio o furo vaza para fora pelo mesmo corte.',
    leitura: 'local, endereço, mapa',
    traco: (u) => comMascara(`c-${u}`, `<path d="${alfinete}"/><circle ${P} cx="12" cy="8" r="2"/>`, faixa(...pAlf(3.2), ...pAlf(9), 1.2)),
    cheio: (u) => comMascara(`c-${u}`, `<path ${PT} d="${alfinete}"/>`, `<circle ${PRETO} cx="12" cy="8" r="2"/>${faixa(...pAlf(1), ...pAlf(9), 1.2)}`),
  },
  camera: {
    angulo: '45°, dos lados do visor.',
    nota: 'O visor sobe em 45°, e a lente abre na mesma diagonal, na direção dele.',
    leitura: 'câmera, foto',
    traco: (u) => `<path d="${caixa(3, 6, 21, 20)}"/><path d="M8 6L10 4H14L16 6"/>` + comMascara(`c-${u}`, '<circle cx="12" cy="13" r="3"/>', faixa(12, 13, ...LENTE(6), 1.2)),
    cheio: (u) => comMascara(`c-${u}`, `<path ${PT} d="${caixa(3, 6, 21, 20)}"/><path ${PT} d="M8 6L10 4H14L16 6Z"/>`, `<circle stroke="#000" cx="12" cy="13" r="3"/>${faixa(12, 13, ...LENTE(6), 1.2, BRANCO)}`),
  },
  data: {
    angulo: '45°, da folha dobrada.',
    nota: 'A folha vira no canto de baixo, em 45°, e as argolas terminam cortadas no mesmo ângulo.',
    leitura: 'calendário, data',
    traco: (u) => comMascara(`c-${u}`, `<path d="${DATA_C}"/><path d="M4 11H20M15 21V16H20M8 2V8M16 2V8"/>`, talho(8, 3, -45, -1) + talho(16, 3, -45, -1)),
    cheio: (u) => comMascara(`c-${u}`, `<path d="${DATA_C}"/><path ${PT} d="M4 11V10A4 4 0 0 1 8 6H16A4 4 0 0 1 20 10V11Z"/><polygon ${P} points="14,15 21,15 14,22"/><path d="M8 2V8M16 2V8"/>`, talho(8, 3, -45, -1) + talho(16, 3, -45, -1)),
  },
  ingresso: {
    angulo: 'O círculo: o picote é feito de círculos.',
    nota: 'As mordidas saem das laterais e vão para as pontas do picote, em cima e embaixo, com um furo no meio: tudo círculo, como o anel do @. O canhoto rasgado (primeira tentativa) lia como duas peças soltas.',
    leitura: 'ingresso, tíquete',
    traco: () => `<path d="${ING_C}"/><circle ${P} cx="15" cy="12" r="1"/>`,
    cheio: (u) => comMascara(`c-${u}`, `<path ${PT} d="${ING_C}"/>`, `<circle ${PRETO} cx="15" cy="12" r="1"/>`),
  },
  pessoa: {
    angulo: 'A curva da cabeça.',
    nota: 'A cabeça entra nos ombros, e os ombros abrem em volta dela, cortados por um círculo do mesmo centro.',
    leitura: 'pessoa, perfil',
    traco: (u) => '<circle cx="12" cy="8" r="4"/>' + comMascara(`c-${u}`, '<path d="M3 22A9 9 0 0 1 21 22"/>', `<circle ${PRETO} cx="12" cy="8" r="7"/>`),
    cheio: (u) => `<circle ${P} cx="12" cy="8" r="5"/>` + comMascara(`c-${u}`, `<path ${P} d="M2 22A10 10 0 0 1 22 22Z"/>`, `<circle ${PRETO} cx="12" cy="8" r="7"/>`),
  },
  despesa: {
    angulo: 'A vertical da barra.',
    nota: 'Os terminais do S são cortados na vertical, o ângulo da barra. A barra atravessando a espinha do S (primeira tentativa) lia como setas.',
    leitura: 'dinheiro, valor',
    traco: (u) => comMascara(`c-${u}`, `<path d="${sC(3.5, 8.5, 15.5)}"/>`, pontasS(3.5, 8.5, 15.5)) + '<path d="M12 2V6M12 18V22"/>',
    cheio: (u) => comMascara(`c-${u}`, `<circle ${P} cx="12" cy="12" r="10"/>`, `<path stroke="#000" d="${sC(2.6, 9.4, 14.6)}"/>${pontasS(2.6, 9.4, 14.6, BRANCO)}<path stroke="#000" d="M12 5V7.5M12 16.5V19"/>`),
  },
  editar: {
    angulo: '45°, do corpo do lápis.',
    nota: 'Lápis de fundo reto, a 45°, e a linha que ele escreve, com as pontas no mesmo ângulo: a escrita da logo.',
    leitura: 'editar, escrever',
    traco: (u) => `<path d="${LAPIS_C}"/><path d="M13 7L17 11"/>` + comMascara(`c-${u}`, '<path d="M13 21H21"/>', talho(14, 21, -45, -1) + talho(20, 21, -45, 1)),
    cheio: (u) => comMascara(`c-${u}-l`, `<path ${PT} d="${LAPIS_C}"/>`, '<path stroke="#000" d="M12.5 6.5L17.5 11.5"/>') + comMascara(`c-${u}`, '<path d="M13 21H21"/>', talho(14, 21, -45, -1) + talho(20, 21, -45, 1)),
  },
};
for (const i of icones) if (C[i.id]) i.c = C[i.id];

/** Os 12 da amostra, na ordem do brief; a alternativa da despesa vem depois. */
export const amostra = icones.filter((i) => !i.alternativa);
export const alternativas = icones.filter((i) => i.alternativa);

/**
 * @typedef {'a' | 'b' | 'c'} Proposta
 * @typedef {'traco' | 'cheio'} Versao
 */

/**
 * O SVG de um ícone. `uid` separa os ids das máscaras quando o mesmo ícone aparece várias vezes
 * na página. `extra` entra no <svg> (classe, tamanho).
 * @param {Icone} icone @param {Proposta} proposta @param {Versao} versao @param {string} [uid] @param {string} [extra]
 */
export function svg(icone, proposta, versao, uid = '', extra = '') {
  const abre = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="4"${extra ? ' ' + extra : ''}>`;
  // C: desenho próprio quando o ícone tem um; sem ele (Instagram, R$), fica como na A.
  if (proposta === 'c') {
    if (icone.c) return `${abre}${icone.c[versao](`${icone.id}-${versao}${uid ? '-' + uid : ''}`)}</svg>`;
    return svg(icone, 'a', versao, uid ? 'c' + uid : 'c', extra);
  }
  const corte = proposta === 'b' && !(versao === 'cheio' && icone.semCorteNoCheio) ? icone.corteB ?? '' : '';
  const furos = versao === 'cheio' && !(proposta === 'b' && icone.semFurosNaB) ? icone.furosCheio ?? '' : '';
  const corpo = (proposta === 'b' && icone[versao === 'traco' ? 'tracoB' : 'cheioB']) || icone[versao];
  const base = `${icone.id}-${proposta}-${versao}${uid ? '-' + uid : ''}`;
  const defs = [];
  let miolo = corpo;
  if (furos || corte) {
    defs.push(`<mask id="m-${base}" maskUnits="userSpaceOnUse" x="0" y="0" width="24" height="24"><rect width="24" height="24" fill="#fff"/><g stroke-width="2">${furos}${corte}</g></mask>`);
    miolo = `<g mask="url(#m-${base})">${corpo}</g>`;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="4"${extra ? ' ' + extra : ''}>${defs.length ? `<defs>${defs.join('')}</defs>` : ''}${miolo}</svg>`;
}

/** Formas-guia (keylines) e grade de pixel, para a prancheta ampliada. */
export const guias = {
  circulo: '<circle cx="12" cy="12" r="10"/>',
  quadrado: '<rect x="3" y="3" width="18" height="18"/>',
  'ret-h': '<rect x="2" y="4" width="20" height="16"/>',
  'ret-v': '<rect x="4" y="2" width="16" height="20"/>',
};
