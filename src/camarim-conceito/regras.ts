// O que o manual já pode dizer hoje, sem inventar regra: só fatos dos arquivos, decisões do Gui
// (notas/decisoes.md) e regras do CLAUDE.md. O que falta fica em "pendentes" e nunca vira capítulo.
export const manual = [
  {
    id: 'logo', titulo: 'Logo', pegar: 'Pegar a logo',
    abre: 'A logo de 2024 tem seis desenhos. Dois resolvem quase tudo.',
    regras: [
      ['Duas principais', 'Completo e Arroba são as versões de uso real. Na dúvida, é uma delas.'],
      ['Quatro alternativas', 'Vertical, Sílabas e as duas composições existem para cenários específicos e nunca substituem as principais.'],
      ['Duas cores de arquivo', 'Cada versão vem escura (#231f20) e branca (#f5f5f5). O branco da marca é #f5f5f5, e não o branco puro.'],
      ['PNG sem fundo', 'Os PNGs têm fundo transparente e saem direto do SVG oficial, em 1000 px para tela e 3000 px para impressão.'],
    ],
    pendentes: ['Quando usar cada versão', 'Área de proteção', 'Tamanho mínimo', 'O que não fazer'],
  },
  {
    id: 'cores', titulo: 'Cores', pegar: 'Pegar uma cor',
    abre: 'A marca não tem cor fixa: ela veste a cor da peça. As combinações recomendadas são os temas do site.',
    regras: [
      ['Um tema por peça', 'Cada tema tem três cores: fundo, texto e destaque. Escolha um tema e fique nele até o fim da peça.'],
      ['Texto que se lê', 'Precisa de contraste 4,5:1 com o fundo, em qualquer tamanho.'],
      ['Enfeite pode ousar', 'A barra inclinada, o @ da faixa e texto usado como enfeite pedem 3:1. Pode ousar, só não pode sumir.'],
      ['Objeto é sólido', 'Crachá, pulseira e adesivo imitam coisa física: são sempre sólidos, nunca vazados na cor da página.'],
    ],
    pendentes: ['CMYK e Pantone'],
  },
  {
    id: 'icones', titulo: 'Ícones', pegar: 'Pegar um ícone',
    abre: 'A família nasceu do carimbo de luz negra, aquele que brilha no pulso na pista.',
    regras: [
      ['Traço é o padrão', 'O cheio marca o item ativo ou selecionado e os momentos que pedem mais peso.'],
      ['A cor vem do texto', 'O ícone herda a cor do texto em volta. Nunca tem cor fixa no arquivo.'],
      ['Sozinho, precisa aparecer', 'Ícone que carrega o sentido sem texto ao lado pede contraste 3:1 e um nome para quem usa leitor de tela.'],
      ['Rede social é da rede', 'Instagram, TikTok e as outras seguem o desenho oficial de cada uma e não entram no download da família.'],
    ],
    pendentes: [],
  },
];
export const capitulosPendentes = ['Tipografia', 'Tom de voz'];
