# A família de ícones da @bsurda, na luz negra (ABS-18 desenhou, ABS-19 fechou e construiu): 62 ícones,
# cada um em traço e cheio (as cinco redes têm uma versão só, a oficial da marca). Lista fechada pelo Gui
# em 5/12/2026; regras em CLAUDE.md, "Ícones". Rodar da raiz: python3 -B scripts/icones/familia.py
# Precisa de shapely, cairosvg e pillow (pip install shapely cairosvg pillow). Grava os SVGs em
# public/marca/icones/ e o manifesto (manifesto.json, com versão e hash de cada arquivo) ao lado.
# Mudou um desenho? Suba VERSAO e rode de novo: o confere:icones falha se o manifesto não bater.
#
# Regras da luz negra (fechadas pelo Gui em 3/12):
# - traço de 2,5; ponta livre redonda, ponta cortada reta; canto redondo (a tinta enche o encontro);
# - vão do corte de 2,5, igual ao traço; nenhum vão entre peças abaixo de 2;
# - o corte nasce de uma linha do próprio ícone e sobe para a direita (/) onde fizer sentido;
# - nenhum círculo fecha inteiro: ele abre numa linha do próprio desenho, como o anel;
# - o cheio usa o mesmo esqueleto: peça só de linha engrossa para 4,5; forma fechada enche o miolo
#   e guarda os vazados que a leitura pede;
# - caixa (quadrado, retângulo) com raio de 3,75 no eixo (borda de fora em 5), como o link externo.
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import *
from shapely.geometry import LineString, Polygon, Point, box, MultiPolygon

PASTA = 'icones'
os.makedirs(os.path.join(SAI, PASTA), exist_ok=True)
# Começa da pasta vazia: ícone renomeado ou retirado não pode sobrar no download.
for velho in os.listdir(os.path.join(SAI, PASTA)):
    if velho.endswith('.svg') or velho == 'manifesto.json':
        os.remove(os.path.join(SAI, PASTA, velho))
VERSAO = '1.0.0'   # sobe a cada mudança de desenho (1.0.0: a família da ABS-19, 5/12/2026)
W, WC = W4, W4C           # 2,5 e 4,5
R = 3.75                  # raio de canto das caixas, no eixo
S2 = math.sqrt(2)

# ---------- peças ----------
def t(pts, w=W, ponta='redondo'):
    """Traço da luz negra: ponta redonda (ou reta) e canto redondo."""
    return tubo(pts, w, ponta=ponta, canto='redondo')

def caixa(x0, y0, x1, y1, r=R):
    """Eixo de uma caixa de cantos redondos (lista de pontos fechada)."""
    return caminho(arco(x0 + r, y0 + r, r, 180, 270), arco(x1 - r, y0 + r, r, 270, 360),
                   arco(x1 - r, y1 - r, r, 0, 90), arco(x0 + r, y1 - r, r, 90, 180), (x0, y0 + r))

def anel_eixo(cx, cy, r):
    return Point(cx, cy).buffer(r + W / 2, quad_segs=Q * 2).difference(Point(cx, cy).buffer(r - W / 2, quad_segs=Q * 2))

def furo(geom, a, b, larg):
    """Tira de geom a faixa de largura larg sobre a reta a-b (prolongada): o vão que uma linha abre."""
    return geom.difference(faixa(a, b, larg))

def lado(c, acima):
    """Semiplano x + y <= c (acima=True: o lado de cima e da esquerda de uma reta /) ou x + y >= c."""
    return lado_xy(c, not acima)

def vao_reto(inteiro, outros, a, b, w=W, vao=VAO, perto=None):
    """A linha a-b (traço w) fica inteira e passa; o que for outro e estiver na faixa de vão em volta
    dela sai, com face reta paralela a ela. perto: só corta dentro dessa região."""
    f = faixa(a, b, w + 2 * vao)
    if perto is not None:
        f = f.intersection(perto)
    return U([inteiro, outros.difference(f)])

def brilho(cx, cy, r, w=W, vao=VAO, ang=-45):
    """Abertura de um círculo no alto à direita: faixa de vão que sai do centro e sobe para a direita (/)."""
    a = math.radians(ang)
    return raio((cx, cy), (cx + math.cos(a) * (r + 5), cy + math.sin(a) * (r + 5)), vao)

def cheio_de(pts):
    return Polygon(pts).buffer(W / 2, join_style='round', quad_segs=Q)

# ---------- registro ----------
ICONES = []
GRUPOS = [
    ('navegacao', 'Navegação e ação'),
    ('festa', 'Festa e evento'),
    ('redes', 'Comunicação e redes'),
    ('gestao', 'Gestão'),
]

def vaos_entre_pecas(geom):
    """Menor distância entre peças separadas (deve ser 2 ou mais)."""
    ps = [geom] if geom.geom_type == 'Polygon' else list(geom.geoms)
    m = 99
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            m = min(m, ps[i].distance(ps[j]))
    return m

def icone(grupo, id, nome, traco, cheio, corte='', leitura='', nota='', busca=''):
    for v, g in (('traco', traco), ('cheio', cheio)):
        g = g.buffer(0)
        m = vaos_entre_pecas(g)
        if m < 1.99:
            print(f'  ! {id}-{v}: vão entre peças de {m:.2f}')
        grava(PASTA, f'{id}-{v}', g)
    ICONES.append(dict(grupo=grupo, id=id, nome=nome, rede=False, versoes=['traco', 'cheio'], corte=corte, leitura=leitura, nota=nota, busca=busca))

# =====================================================================================
# 1. Navegação e ação
# =====================================================================================
G = 'navegacao'

# Setas: as da ABS-17, sem mudança (corte do exemplo do Gui, sobe para a direita).
st, sc = seta_cortada(W, VAO), seta_cortada(WC, VAO, inicio=4.25)
icone(G, 'seta-direita', 'Seta para a direita', st, sc,
      corte='O braço de baixo fica inteiro e passa da ponta; o vão, paralelo a ele, corta o braço de cima e o fim da haste.',
      leitura='seta, avançar')
icone(G, 'seta-esquerda', 'Seta para a esquerda', gira(st, 2), gira(sc, 2),
      corte='O braço de cima, que sobe para a direita, fica inteiro; o vão corta o de baixo e o fim da haste.',
      leitura='seta, voltar')
icone(G, 'seta-cima', 'Seta para cima', espelha_barra(st), espelha_barra(sc),
      corte='O braço da esquerda fica inteiro; o vão corta o da direita e o fim da haste.',
      leitura='seta para cima, subir')
icone(G, 'seta-baixo', 'Seta para baixo', gira(espelha_barra(st), 2), gira(espelha_barra(sc), 2),
      corte='O braço da direita fica inteiro; o vão corta o da esquerda e o fim da haste.',
      leitura='seta para baixo, descer')

# Seta diagonal, corrigida: na ABS-17 o toco do braço em pé abaixo do vão tinha 3,9 de comprimento e
# virava um ponto em 16 e 24 px. Passo ótico: o braço em pé cresce para 11 (o deitado fica em 9), e o
# toco passa a ter 5,6. O braço em pé perde 3,5 para o vão; com 11, os dois braços leem do mesmo tamanho.
def seta_diagonal(w, vao, bh=9, bv=11, ponta=(18.5, 5.5), ini=(5.5, 18.5)):
    px, py = ponta
    seta = U([t([(px - bh, py), (px, py), (px, py + bv)], w), t([ini, (px, py)], w)])
    borda = px + py + w / 2 * S2
    corte = borda + vao * S2
    return U([seta.intersection(lado(borda, True)), seta.intersection(lado(corte, False))])
icone(G, 'seta-diagonal', 'Seta na diagonal', seta_diagonal(W, VAO), seta_diagonal(WC, VAO),
      corte='A haste sobe para a direita: fica inteira e passa da ponta, e o vão paralelo a ela corta o braço em pé. Corrigida: o braço em pé tem 11 e o deitado 9, e o toco abaixo do vão deixou de ser um ponto.',
      leitura='seta para fora, abrir')

icone(G, 'link-externo', 'Link externo', luz_link(), luz_link(True),
      corte='A haste prolongada abre o canto do quadrado (o exemplo do Gui). A cabeça fica sem o corte da seta: braços curtos demais.',
      leitura='abrir fora, link')

def mais(w):
    return U([t([(5, 12), (19, 12)], w), t([(12, 5), (12, 19)], w)])
icone(G, 'mais', 'Mais', mais(W), mais(WC), corte='Sem corte: nenhuma linha sobe para a direita, e o mais partido da ABS-14 lia como divisão.', leitura='mais, adicionar')

def menos(w):
    return t([(5, 12), (19, 12)], w)
icone(G, 'menos', 'Menos', menos(W), menos(WC), corte='Sem corte: é uma linha só.', leitura='menos, recolher')

def fechar(w):
    """A linha que sobe para a direita fica inteira e passa; a outra se abre só do lado de cima dela,
    como o braço de cima da seta. Aberta dos dois lados ela lia como %."""
    barra = t([(6, 18), (18, 6)], w)
    outra = t([(6, 6), (18, 18)], w)
    borda = 24 - w / 2 * S2
    return U([barra, outra.intersection(lado(borda, False)), outra.intersection(lado(borda - VAO * S2, True))])
icone(G, 'fechar', 'Fechar', fechar(W), fechar(WC),
      corte='A linha que sobe para a direita fica inteira; a outra se abre só do lado de cima dela, com o vão de 2,5, como o braço de cima da seta. Aberta dos dois lados, lia como %.',
      leitura='fechar, x')

def menu(w):
    ys = (6, 12, 18) if w == W else (5.25, 12, 18.75)
    return U([t([(4.5, y), (19.5, y)], w) for y in ys])
icone(G, 'menu', 'Menu', menu(W), menu(WC), corte='Sem corte: três linhas paralelas, nenhuma atravessa outra.', leitura='menu')

# Busca: a lupa (refeita do zero, 4/12). O cabo, prolongado, atravessa o vidro e abre o aro do outro
# lado, no alto à esquerda, como a haste prolongada do link externo abre o canto do quadrado. O cabo
# encosta no aro e a tinta enche o encontro. Cheio: o aro engrossa para 4,5 (o vidro cheio virava pirulito).
# Descartadas: o cabo abrindo o aro dos dois lados (lia como Q), um lado só (parecia cabo solto) e o
# brilho no alto à direita (não nascia de linha nenhuma).
def busca(cheio=False):
    cx, cy, r = 10.5, 10.5, 6.25
    w = WC if cheio else W
    cabo = t([(cx + r / S2, cy + r / S2), (19.5, 19.5)], w)
    aro = Point(cx, cy).buffer(r + w / 2, quad_segs=Q * 2).difference(Point(cx, cy).buffer(r - w / 2, quad_segs=Q * 2))
    abre = faixa((cx, cy), (19.5, 19.5), VAO).intersection(lado(cx + cy, True))
    return U([cabo, aro.difference(abre)])
icone(G, 'busca', 'Busca', busca(), busca(True),
      corte='O cabo, prolongado, atravessa o vidro e abre o aro do outro lado, no alto à esquerda, como a haste prolongada do link externo abre o quadrado. Refeita do zero: na versão anterior o cabo abria o aro dos dois lados e lia como Q.',
      leitura='busca, lupa')

# Filtro: o funil.
FUNIL = [(4.25, 5.25), (19.75, 5.25), (14.25, 12), (14.25, 18.75), (9.75, 18.75), (9.75, 12)]
icone(G, 'filtro', 'Filtro', tubo(FUNIL, W, canto='redondo', fechado=True), cheio_de(FUNIL),
      corte='Sem corte. Testado em dois lugares: o lado direito prolongado abrindo o canto do bico (o bico virava um Y torto) e o lado direito inteiro cortando a borda de cima, pela regra da seta (lia como Y).', leitura='filtro, funil')

# Ordenar: uma seta sobe, outra desce. Braços curtos: sem o corte da seta (como o link externo).
def ordenar(w):
    a = 3.5
    return U([t([(7, 19.5), (7, 4.5)], w), t([(7 - a, 4.5 + a), (7, 4.5), (7 + a, 4.5 + a)], w),
              t([(17, 4.5), (17, 19.5)], w), t([(17 - a, 19.5 - a), (17, 19.5), (17 + a, 19.5 - a)], w)])
icone(G, 'ordenar', 'Ordenar', ordenar(W), ordenar(WC), corte='Sem corte. Testado com as setas da família (o corte do Gui em cada cabeça): com braços de 4,5, as pontas viravam pedaços soltos.', leitura='ordenar, subir e descer')

# Editar: o lápis em /, a ponta embaixo à esquerda. O vão separa a ponteira (borracha) do corpo:
# nasce da linha da ponteira.
def lapis(cheio=False):
    u = (1 / S2, -1 / S2); n = (1 / S2, 1 / S2)
    T0 = (4.25, 19.75); L = 4.5; h = 2.75; comp = 18.5
    p = lambda s, k: (T0[0] + u[0] * s + n[0] * k, T0[1] + u[1] * s + n[1] * k)
    corpo = [T0, p(L, h), p(comp, h), p(comp, -h), p(L, -h)]
    ponteira = faixa(p(comp - 4.5, -10), p(comp - 4.5, 10), VAO)
    if not cheio:
        return tubo(corpo, W, canto='redondo', fechado=True).difference(ponteira)
    return cheio_de(corpo).difference(ponteira)
icone(G, 'editar', 'Editar', lapis(), lapis(True),
      corte='O vão separa a borracha do corpo, na linha da ponteira (em \\, perpendicular ao lápis).',
      leitura='editar, lápis')

# Apagar: a lixeira. A tampa sobe para a direita e passa inteira, como se abrisse; o corpo se abre embaixo
# dela, com o vão paralelo a ela.
def lixeira(cheio=False):
    p0, p1 = (3.5, 7.5), (20.5, 4)
    tampa = t([p0, p1], W)
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); u = ((p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L); n = (-u[1], u[0])
    m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
    q = lambda s, k: (m[0] + u[0] * s - n[0] * k, m[1] + u[1] * s - n[1] * k)
    alca = t([q(-3, 0), q(-3, 2.5), q(3, 2.5), q(3, 0)], W)
    pts = caminho((5.75, 2), arco(8.75, 17, 3, 180, 90), arco(15.25, 17, 3, 90, 0), (18.25, 2))
    corpo = cheio_de(pts + [(18.25, 2)]) if cheio else t(pts, W)
    k = W / 2 + VAO
    corte = Polygon([(p0[0] - 40 * u[0] + k * n[0], p0[1] - 40 * u[1] + k * n[1]), (p0[0] + 40 * u[0] + k * n[0], p0[1] + 40 * u[1] + k * n[1]),
                     (p0[0] + 40 * u[0] - 40 * n[0], p0[1] + 40 * u[1] - 40 * n[1]), (p0[0] - 40 * u[0] - 40 * n[0], p0[1] - 40 * u[1] - 40 * n[1])])
    return U([tampa, alca, corpo.difference(corte)])
icone(G, 'apagar', 'Apagar', lixeira(), lixeira(True), corte='A tampa sobe para a direita e passa inteira; o corpo se abre embaixo dela, com a boca paralela à tampa e o vão de 2,5.', leitura='apagar, lixeira')

# Copiar: o papel de trás é cortado numa reta que sobe para a direita (/), como as letras da logo são
# cortadas no ângulo do @; fica só o canto dele, a 2 do da frente.
def copiar(cheio=False, c=17.25):
    frente = caixa(8.75, 8.75, 19.75, 19.75)
    tras = caixa(4.25, 4.25, 15.25, 15.25)
    f = cheio_de(frente) if cheio else tubo(frente, W, canto='redondo', fechado=True)
    return U([f, tubo(tras, W, canto='redondo', fechado=True).intersection(lado(c, True))])
icone(G, 'copiar', 'Copiar', copiar(), copiar(True), corte='O papel de trás é cortado numa reta que sobe para a direita, paralela à diagonal do da frente, como as letras da logo são cortadas no ângulo do @. As pontas cortadas são retas.', leitura='copiar')

# Baixar: seta para baixo sobre a bandeja. Braços curtos: sem o corte.
def baixar(cheio=False):
    """O braço da direita da seta sobe para a direita; prolongado, ele abre o canto de baixo da bandeja,
    como a haste do link externo abre o canto do quadrado."""
    w = WC if cheio else W
    pt = 13.5 if not cheio else 12.5
    a = 4.5
    seta = U([t([(12, 3.5), (12, pt)], w), t([(12 - a, pt - a), (12, pt), (12 + a, pt - a)], w)])
    bandeja = t(caminho((4.25, 14), arco(6.75, 17.25, 2.5, 180, 90), arco(17.25, 17.25, 2.5, 90, 0), (19.75, 14)), w)
    corte = faixa((12, pt), (12 + a, pt - a), VAO).intersection(box(0, 15.5, 24, 24))
    return U([seta, bandeja.difference(corte)])
icone(G, 'baixar', 'Baixar', baixar(), baixar(True), corte='O braço da direita da seta sobe para a direita; prolongado, ele abre o canto de baixo da bandeja, como a haste do link externo abre o quadrado. A cabeça fica sem o corte da seta: braços curtos demais.', leitura='baixar, download')

# Compartilhar: a caixa aberta em cima e a seta que sai por ela. A caixa se abre na linha da haste,
# como o quadrado do link externo se abre na haste prolongada.
def compartilhar(cheio=False):
    """A caixa aberta em cima e a seta que sai por ela. A caixa se abre na linha da haste, como o quadrado
    do link externo se abre na haste prolongada. Cheio (refeito do zero, 4/12): a caixa enche e continua
    aberta em volta da haste, e a seta fica com o traço, como a cabeça no cheio do link externo."""
    a = 3.5; topo = 3.25
    seta = U([t([(12, topo), (12, 14.5)], W), t([(12 - a, topo + a), (12, topo), (12 + a, topo + a)], W)])
    cx = caixa(4.25, 11.25, 19.75, 19.75, 3)
    abre = faixa((12, 0), (12, 30), W + 2 * VAO)
    if not cheio:
        return U([seta, tubo(cx, W, canto='redondo', fechado=True).difference(abre.intersection(box(0, 0, 24, 13)))])
    # A abertura leva canto redondo dentro e na boca, como a placa do link externo (arredonda 1).
    return U([seta, arredonda(cheio_de(cx).difference(abre.intersection(box(0, 0, 24, 14.5 + W / 2 + VAO))), 1)])
icone(G, 'compartilhar', 'Compartilhar', compartilhar(), compartilhar(True),
      corte='A caixa se abre na linha da haste, como o quadrado do link externo na haste prolongada. Cheio refeito do zero: a caixa enche e continua aberta em volta da haste, e a seta fica com o traço, como a cabeça no cheio do link externo (com a seta de 4,5, virava um bloco).',
      leitura='compartilhar, enviar')

# Confirmar: o visto. A perna longa sobe para a direita: fica inteira e passa do vértice, e a curta é
# cortada por um vão paralelo a ela. É a regra da seta.
def visto(w, vao=VAO, corte=False, ini=(4, 12)):
    v = (9.5, 17.5)
    longa = [(v[0], v[1]), (20, 7)]
    curta = [ini, v]
    if not corte:
        return t([curta[0], v, longa[1]], w)
    tudo = U([t([curta[0], v, longa[1]], w)])
    c = v[0] + v[1]
    borda = c - w / 2 * S2
    return U([tudo.intersection(lado(borda, False)), tudo.intersection(lado(borda - vao * S2, True))])
icone(G, 'confirmar', 'Confirmar', visto(W), visto(WC),
      corte='Sem corte. Testado duas vezes com a regra da seta (a perna longa inteira passa do vértice e o vão corta a curta), a segunda com a perna curta mais longa: em 16 px ela continuava um ponto.',
      leitura='confirmar, ok')

# =====================================================================================
# 2. Festa e evento
# =====================================================================================
G = 'festa'

def contorno(pts, w=W):
    return tubo(pts, w, canto='redondo', fechado=True)

def corta_canto(geom, c, vao=VAO):
    """Corte da @bsurda no canto de baixo à direita: uma reta / (x + y = c) separa o canto com um vão."""
    return U([geom.intersection(lado(c, True)), geom.intersection(lado(c + vao * S2, False))])

# Data: o calendário. O canto de baixo se dobra numa reta / e fica separado pelo vão, como o canto da
# bandeja no baixar.
def data(cheio=False):
    cx = caixa(3.5, 5.5, 20.5, 20.5)
    arg = U([t([(8, 2.75), (8, 6)]), t([(16, 2.75), (16, 6)])])
    if not cheio:
        corpo = U([contorno(cx), t([(3.5, 10.5), (20.5, 10.5)])])
        return U([arg, corta_canto(corpo, 34)])
    corpo = cheio_de(cx).difference(box(0, 9.25, 24, 9.25 + VAO))
    return U([arg, corta_canto(corpo, 34)])

# Hora: o relógio, com um ponteiro só (Gui, 5/12: com dois, lia como um visto dentro do círculo). O
# mostrador abre no alto à direita, numa reta / que sai do eixo do ponteiro, como a lente da câmera. O
# ponteiro fica em pé, longe da abertura: se apontasse para ela, lia como medidor ou botão de ligar.
# Cheio: o disco inteiro com o ponteiro vazado (como a cabeça da Pessoa; o entalhe no disco parecia erro).
def hora(cheio=False):
    cx, cy, r = 12, 12, 8.25
    if not cheio:
        return U([t([(cx, cy), (cx, cy - 3.75)]), anel_eixo(cx, cy, r).difference(raio((cx, cy), (cx + 1, cy - 1), VAO))])
    return Point(cx, cy).buffer(r + W / 2, quad_segs=Q * 2).difference(t([(cx, cy), (cx, cy - 4.25)]))

def ingresso_eixo():
    corpo = Polygon(caixa(2.5, 6.25, 21.5, 17.75, 2.5))
    for x in (2.5, 21.5):
        corpo = corpo.difference(Point(x, 12).buffer(2.25, quad_segs=Q))
    return corpo

# Ingresso: o canhoto se destaca numa reta / (o corte da @bsurda).
def ingresso(cheio=False):
    e = ingresso_eixo()
    g = e.buffer(W / 2, join_style='round', quad_segs=Q)
    if not cheio:
        g = g.difference(e.buffer(-W / 2, join_style='round', quad_segs=Q))
    f = faixa((15.5, 12), (16.5, 11), VAO)
    return g.difference(f)

def lista(cheio=False):
    if not cheio:
        return U([U([Point(5, y).buffer(1.75, quad_segs=Q), t([(10, y), (19.5, y)])]) for y in (6, 12, 18)])
    return U([U([Point(5, y).buffer(2.25, quad_segs=Q), t([(11.75, y), (19.25, y)], WC)]) for y in (5.25, 12, 18.75)])

# Aniversário: o bolo com a vela e o recheio.
def aniversario(cheio=False):
    chama = Point(12, 3.25).buffer(1.5, quad_segs=Q)
    vela = t([(12, 8), (12, 11.5)])
    cx = caixa(4, 11.5, 20, 20.5, 2.5)
    if not cheio:
        return U([chama, vela, contorno(cx), t([(4, 16), (20, 16)])])
    return U([chama, vela, cheio_de(cx).difference(box(0, 16 - VAO / 2, 24, 16 + VAO / 2))])

def fone(cheio=False):
    """No cheio, o arco fica com o traço (com 4,5, o fone virava um bloco) e as conchas enchem e crescem."""
    arco_ = t(caminho((4.5, 15), arco(12, 12.5, 7.5, 180, 360), (19.5, 15)), W)
    if not cheio:
        conchas = U([contorno(caixa(4.5, 14, 8.5, 20.5, 2)), contorno(caixa(15.5, 14, 19.5, 20.5, 2))])
    else:
        conchas = U([cheio_de(caixa(4.25, 13.5, 9, 20.75, 2.25)), cheio_de(caixa(15, 13.5, 19.75, 20.75, 2.25))])
    return U([arco_, conchas])

def microfone(cheio=False):
    cap = caixa(9, 2.75, 15, 13.25, 3)
    suporte = t(caminho(arco(12, 10.5, 7.5, 0, 180)))
    pe = U([t([(12, 18), (12, 20.75)]), t([(8.5, 20.75), (15.5, 20.75)])])
    corpo = contorno(cap) if not cheio else cheio_de(cap)
    return U([corpo, suporte, pe])

# Drag: o batom. A ponta cortada sobe para a direita: é a barra da marca.
def batom(cheio=False):
    ponta = [(9.5, 10.75), (9.5, 8), (14.5, 3), (14.5, 10.75)]
    tubo_ = caixa(6.5, 15.25, 17.5, 21, 2.5)
    if not cheio:
        return U([contorno(ponta), contorno(tubo_)])
    return U([cheio_de(ponta), cheio_de(tubo_)])

# Foto: a moldura com a montanha e o sol. A encosta / da montanha, prolongada, abre o canto de baixo.
def foto(cheio=False):
    cx = caixa(3.5, 4.5, 20.5, 19.5)
    mont = [(3.5, 19.5 - 0.0), (10, 13), (14, 17), (16.5, 14.5), (20.5, 18.5)]
    sol = Point(15.5, 9.25).buffer(1.5 if not cheio else 1.75, quad_segs=Q)
    if not cheio:
        return U([contorno(cx), t([(6.5, 16.5), (10, 13), (14, 17), (16.5, 14.5), (19, 17)]), sol])
    return cheio_de(cx).difference(sol).difference(t([(6.5, 16.5), (10, 13), (14, 17), (16.5, 14.5), (19, 17)]))

def video(cheio=False):
    corpo = caixa(2.5, 6.5, 15.5, 17.5, 2.75)
    lente = [(15.5, 10.25), (21.5, 7), (21.5, 17), (15.5, 13.75)]
    if not cheio:
        return U([contorno(corpo), t(lente)])
    return U([cheio_de(corpo), cheio_de(lente).difference(box(0, 0, 15.5 + W / 2 + VAO - 1.25, 24)).difference(cheio_de(corpo).buffer(VAO))])

def camera(cheio=False):
    corpo = caixa(3, 6.25, 21, 20.75, 3)
    topo = t([(8, 6.25), (9.5, 3.75), (14.5, 3.75), (16, 6.25)])
    cx, cy, r = 12, 13.5, 2.75
    if not cheio:
        return U([contorno(corpo), topo, anel_eixo(cx, cy, r).difference(brilho(cx, cy, r))])
    c = U([cheio_de(corpo), topo.buffer(0)]).union(cheio_de([(8, 6.25), (9.5, 3.75), (14.5, 3.75), (16, 6.25)]))
    return c.difference(anel_eixo(cx, cy, r).difference(brilho(cx, cy, r)))

# Crachá: o da @bsurda, em pé, com o furo em cima e a pessoa.
def cracha(cheio=False):
    cx = caixa(5, 2.5, 19, 22, 3)
    fenda = t([(10, 7), (14, 7)])
    cabeca = Point(12, 12.25).buffer(2, quad_segs=Q)
    ombro = caminho(arco(12, 22, 4.25, 180, 360))
    if not cheio:
        return U([contorno(cx), fenda, cabeca, t(ombro)])
    ombros = Polygon(ombro).buffer(W / 2, join_style='round', quad_segs=Q)
    return cheio_de(cx).difference(U([fenda, cabeca, ombros.intersection(box(0, 0, 24, 21.25))]))

# Bebida: a taça. O lado da direita sobe para a direita, fica inteiro e passa da borda; a borda é cortada
# pelo vão paralelo a ele, como na seta.
def bebida(cheio=False):
    w = WC if cheio else W
    v = (12, 13)
    lado_d = t([v, (21, 4)], w)
    if not cheio:
        resto = t([v, (3.5, 4.5), (20.5, 4.5)], w)
    else:
        resto = cheio_de([v, (4, 5), (20, 5)])
    c = v[0] + v[1]
    borda = c - w / 2 * S2
    resto = resto.intersection(lado(borda - VAO * S2, True))
    haste = U([t([v, (12, 20.25)], w), t([(7.5, 20.25), (16.5, 20.25)], w)])
    return U([lado_d, resto, haste])

icone(G, 'data', 'Data', data(), data(True),
      corte='O canto de baixo se dobra numa reta que sobe para a direita e fica separado pelo vão, como o canto da bandeja no baixar.',
      leitura='calendário, data')
icone(G, 'hora', 'Hora', hora(), hora(True),
      corte='Um ponteiro só, em pé. O mostrador abre no alto à direita, numa reta que sobe para a direita a partir do eixo, como a lente da câmera. No cheio, o disco fica inteiro e o ponteiro vazado.',
      leitura='relógio, hora', busca='horario relogio tempo')
icone(G, 'local', 'Local', luz_local(), luz_local(True),
      corte='O da ABS-16, sem mudança: o contorno se abre onde a perna da esquerda encontra a cabeça.',
      leitura='local, mapa')
icone(G, 'ingresso', 'Ingresso', ingresso(), ingresso(True),
      corte='O canhoto se destaca numa reta que sobe para a direita: o corte da @bsurda rasga o ingresso.',
      leitura='ingresso, entrada')
icone(G, 'lista', 'Lista', lista(), lista(True), corte='Sem corte, como o menu.', leitura='lista de nomes')
icone(G, 'aniversario', 'Aniversário', aniversario(), aniversario(True),
      corte='Sem corte. Com a vela abrindo a cobertura, o bolo lia como o botão de ligar.',
      leitura='bolo, aniversário')
icone(G, 'musica', 'Música ou DJ', fone(), fone(True),
      corte='Sem corte: o arco já é aberto. Cheio refeito: o arco fica com o traço e as conchas enchem (com o arco de 4,5, virava um bloco).', leitura='fone, música, DJ',
      nota='Fone no lugar da nota musical: a nota é de toda música; o fone é de quem toca.')
icone(G, 'palco', 'Palco', microfone(), microfone(True),
      corte='Sem corte: o suporte já é aberto.', leitura='microfone, palco')
icone(G, 'drag', 'Drag', batom(), batom(True),
      corte='A ponta do batom é cortada na reta que sobe para a direita: a barra da marca no próprio objeto.',
      leitura='batom, drag')
icone(G, 'foto', 'Foto', foto(), foto(True),
      corte='Sem corte: a moldura fechada é o que faz ler foto. No cheio, a montanha e o sol são vazados.',
      leitura='foto, imagem')
icone(G, 'video', 'Vídeo', video(), video(True),
      corte='Sem corte. Filmadora, e não o play numa caixa, que é o desenho do YouTube.',
      leitura='vídeo, filmar')
icone(G, 'camera', 'Câmera', camera(), camera(True),
      corte='A lente se abre no alto à direita, no brilho que sobe para a direita, e o círculo não fecha.',
      leitura='câmera, fotografia')
icone(G, 'cracha', 'Crachá', cracha(), cracha(True),
      corte='Sem corte. Em pé e com o furo em cima, como o crachá da @bsurda. Com o cordão em V, lia como TV.',
      leitura='crachá, equipe')
icone(G, 'bebida', 'Bebida', bebida(), bebida(True),
      corte='O lado da direita da taça sobe para a direita, fica inteiro e passa da borda; a borda é cortada pelo vão paralelo a ele, como na seta.',
      leitura='drink, bar')


# =====================================================================================
# 3. Comunicação e redes
# =====================================================================================
G = 'redes'

# Redes: o desenho oficial de cada marca (princípio 11), sem mudança. Os arquivos de origem ficam em
# oficiais/, tirados dos pacotes das marcas (o do YouTube foi convertido do PDF da marca com o pdftocairo).
import re, io
import cairosvg
from PIL import Image

OFICIAIS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oficiais')

def oficial(arquivo, alvo=20):
    """Põe o desenho oficial da marca na tela de 24, sem mudar nada nele: só escala e centraliza na área
    útil (alvo). A cor oficial entra depois, em rede()."""
    txt = open(os.path.join(OFICIAIS, arquivo)).read()
    vx, vy, vw, vh = [float(v) for v in re.search(r'viewBox="([^"]+)"', txt).group(1).replace(',', ' ').split()]
    k = 2000 / max(vw, vh)
    png = cairosvg.svg2png(bytestring=txt.encode(), output_width=round(vw * k), output_height=round(vh * k))
    x0, y0, x1, y1 = Image.open(io.BytesIO(png)).getchannel('A').getbbox()
    bx, by, bw, bh = vx + x0 / k, vy + y0 / k, (x1 - x0) / k, (y1 - y0) / k
    s = alvo / max(bw, bh)
    tx, ty = 12 - s * (bx + bw / 2), 12 - s * (by + bh / 2)
    caminhos = []
    for m in re.finditer(r'<path\b([^>]*?)/?>', txt):
        at = m.group(1)
        d = re.search(r'\sd="([^"]+)"', at).group(1)
        tr = re.search(r'transform="([^"]+)"', at)
        fr = re.search(r'fill-rule="([^"]+)"', at)
        extra = (f' transform="{tr.group(1)}"' if tr else '') + (f' fill-rule="{fr.group(1)}"' if fr else '')
        caminhos.append(f'<path{extra} d="{d}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
            f'<g transform="matrix({s:.6f} 0 0 {s:.6f} {tx:.4f} {ty:.4f})">{"".join(caminhos)}</g></svg>\n')

def rede(id_, nome, arq, cor, nota, busca=''):
    """Rede: o desenho oficial, numa versão só e na cor oficial da marca (Gui, 5/12). Fica fora do
    pacote da família e fora do traço e do cheio."""
    svg = oficial(arq).replace('fill="currentColor"', f'fill="{cor}"')
    if id_ == 'youtube':
        # Na versão vermelha, o triângulo é sempre branco (brand.youtube/youtube-icon); no arquivo da
        # marca ele é um vazado, então o branco entra por cima, no mesmo lugar.
        svg = svg.replace('</g>', '<path fill="#ffffff" d="M 261.203125 317.3125 L 261.203125 198.425781 L 363.890625 257.722656 Z"/></g>')
    open(os.path.join(SAI, PASTA, f'{id_}.svg'), 'w').write(svg)
    ICONES.append(dict(grupo=G, id=id_, nome=nome, rede=True, cor=cor, versoes=['oficial'],
                       corte='Sem corte: desenho e cor oficiais da marca, sem mudança.', leitura=nome, nota=nota, busca=busca))

# Cores e regras: conferidas nas páginas de marca de cada rede (ver o relatório da ABS-19).
rede('instagram', 'Instagram', 'instagram.svg', '#000000',
     'Glifo oficial em preto (ou branco no fundo escuro). Não se redesenha nem se recolore.', 'rede social insta')
rede('tiktok', 'TikTok', 'tiktok.svg', '#000000',
     'Nota oficial, só em preto ou branco. O uso pede a licença da marca.', 'rede social video')
rede('youtube', 'YouTube', 'youtube.svg', '#ff0000',
     'Ícone oficial, sempre com o retângulo e o triângulo branco na versão vermelha; também em preto ou branco. Sem outra cor.', 'rede social video')
rede('spotify', 'Spotify', 'spotify.svg', '#1ed760',
     'Ícone oficial em verde, preto ou branco; o verde só sobre preto, branco ou foto. Mínimo de 21 px.', 'musica playlist')
rede('whatsapp', 'WhatsApp', 'whatsapp.svg', '#111b21',
     'Glifo oficial, na cor do arquivo da marca. A marca não aceita mudança de cor.', 'mensagem zap conversa')

# E-mail: o envelope, com a aba solta dentro.
def email(cheio=False):
    cx = caixa(3, 5, 21, 19)
    aba = [(7.5, 9.5), (12, 13.25), (16.5, 9.5)]
    if not cheio:
        return U([contorno(cx), t(aba)])
    return cheio_de(cx).difference(t(aba))

# Mensagem: o balão com o bico.
def balao_eixo():
    return Polygon(caixa(3, 3.5, 21, 16.5)).union(Polygon([(5, 15), (5, 21), (11, 15)]))

def mensagem(cheio=False):
    e = balao_eixo()
    g = e.buffer(W / 2, join_style='round', quad_segs=Q)
    if not cheio:
        g = g.difference(e.buffer(-W / 2, join_style='round', quad_segs=Q))
    return g

# Site: o globo. O equador passa e abre o círculo dos dois lados, como o cabo abre o aro da busca.
# Cheio: o disco cheio com o globo em negativo; o equador vazado atravessa o disco, como abre o aro no traço.
def site(cheio=False):
    from shapely import affinity
    cx, cy, r = 12, 12, 8.75
    if not cheio:
        mer = affinity.scale(Point(cx, cy).buffer(1, quad_segs=Q * 2), 3.75, r)
        meridiano = mer.buffer(W / 2, quad_segs=Q).difference(mer.buffer(-W / 2, quad_segs=Q))
        aro = anel_eixo(cx, cy, r).difference(faixa((0, cy), (24, cy), W + 2 * VAO))
        return U([aro, meridiano, t([(cx - r, cy), (cx + r, cy)])])
    mer = affinity.scale(Point(cx, cy).buffer(1, quad_segs=Q * 2), 3.75, r - 2.25)
    meridiano = mer.buffer(W / 2, quad_segs=Q).difference(mer.buffer(-W / 2, quad_segs=Q))
    disco = Point(cx, cy).buffer(r + W / 2, quad_segs=Q * 2)
    return disco.difference(U([meridiano, faixa((0, cy), (24, cy), W)]))

icone(G, 'email', 'E-mail', email(), email(True), corte='Sem corte: nenhuma linha sobe para a direita. A aba fica solta dentro, e o cheio a guarda vazada.', leitura='e-mail, envelope')
icone(G, 'mensagem', 'Mensagem', mensagem(), mensagem(True), corte='Sem corte. Com o lado do bico abrindo a borda, o balão se desfazia em 16 px.', leitura='mensagem, conversa')
icone(G, 'site', 'Site', site(), site(True),
      corte='Refeito: o equador passa e abre o círculo dos dois lados, como o cabo abre o aro da busca (com o brilho no alto, ficava estranho). Cheio: o disco cheio com o globo em negativo, e o equador vazado atravessa o disco.',
      leitura='site, internet')

# =====================================================================================
# 4. Gestão (Bastidores). O chat do Bastidores confere esta parte antes da construção.
# =====================================================================================
G = 'gestao'

def corta_seta(inteiro_pts, outros, ext=0, w=W, perto=None):
    """A linha inteira (de a para b) passa da ponta b por ext; o resto que encosta nela é cortado por um
    vão paralelo a ela, de face reta (a regra da seta, em qualquer inclinação)."""
    (ax, ay), (bx, by) = inteiro_pts
    d = math.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / d, (by - ay) / d
    linha_ = t([(ax, ay), (bx + ux * ext, by + uy * ext)], w)
    f = faixa((ax, ay), (bx, by), w + 2 * VAO)
    if perto is not None:
        f = f.intersection(perto)
    return U([linha_, outros.difference(f)])

# Festa: o lança-confete. O cone aponta para baixo à esquerda e o confete sai para cima à direita (/).
def festa(cheio=False):
    cone = [(3.5, 20.5), (7, 9.5), (14.5, 17)]
    corpo = contorno(cone) if not cheio else cheio_de(cone)
    confete = U([t([(12.75, 8.75), (15.75, 5.75)]), Point(10, 4).buffer(1.5, quad_segs=Q), Point(20, 13).buffer(1.5, quad_segs=Q),
                 t([(15.5, 13), (19.5, 9)]) if False else Point(20, 3.5).buffer(1.25, quad_segs=Q)])
    return U([corpo, confete])

def moeda_seta(sai=True, cheio=False):
    cx, cy, r = 9.5, 14.5, 6
    w = WC if cheio else W
    aro = anel_eixo(cx, cy, r) if not cheio else Point(cx, cy).buffer(r + W / 2, quad_segs=Q * 2)
    if sai:
        ponta, ini = (20, 4), (cx, cy)
        seta = U([t([ini, ponta], w), t([(ponta[0] - 6, ponta[1]), ponta, (ponta[0], ponta[1] + 6)], w)])
    else:
        ponta, ini = (cx + 1.5, cy - 1.5), (20.5, 3.5)
        seta = U([t([ini, ponta], w), t([(ponta[0], ponta[1] - 5.5), ponta, (ponta[0] + 5.5, ponta[1])], w)])
    abre = U([seta.buffer(VAO, quad_segs=Q)])
    if cheio:
        return U([aro.difference(abre), seta])
    return U([aro.difference(abre), seta])

def despesa(cheio=False):
    return moeda_seta(True, cheio)

def recebido(cheio=False):
    return moeda_seta(False, cheio)

def pagamento(cheio=False):
    cx = caixa(2.5, 5, 21.5, 19, 3)
    faixa_ = t([(2.5, 9.75), (21.5, 9.75)])
    chip = t([(7, 14.5), (10.5, 14.5)])
    if not cheio:
        return U([contorno(cx), faixa_, chip])
    return cheio_de(cx).difference(box(0, 9.75 - VAO / 2, 24, 9.75 + VAO / 2)).difference(chip)

# Saldo: a balança. Refeita do zero (a carteira lia como um C).
def saldo(cheio=False):
    w = WC if cheio else W
    def prato(cx):
        e = caminho(arco(cx, 12, 3, 0, 180))
        return contorno(e) if not cheio else cheio_de(e)
    return U([t([(12, 4), (12, 20.5)]), t([(7.5, 20.5), (16.5, 20.5)], w), t([(4, 7), (20, 7)]), prato(4.5), prato(19.5)])

# Pessoa: a cabeça se abre no alto à direita (o brilho), como a lente da câmera. No cheio, a cabeça é
# inteira: o vão num disco cheio parecia erro.
def pessoa_g(cx=12, hy=7, hr=3.5, ry=21.75, rr=6.75, cheio=False):
    if not cheio:
        cab = anel_eixo(cx, hy, hr).difference(brilho(cx, hy, hr))
        omb = t(caminho(arco(cx, ry, rr, 180, 360)))
    else:
        cab = Point(cx, hy).buffer(hr + W / 2, quad_segs=Q * 2)
        omb = Polygon(caminho(arco(cx, ry, rr, 180, 360))).buffer(W / 2, join_style='round', quad_segs=Q)
    return U([cab, omb])

def pessoa(cheio=False):
    return pessoa_g(cheio=cheio)

def equipe(cheio=False):
    frente = pessoa_g(cx=8.5, hy=7.75, hr=3.25, ry=21.75, rr=6.25, cheio=cheio)
    if not cheio:
        tras = U([Point(17.25, 6.5).buffer(2.25, quad_segs=Q * 2), t(caminho(arco(17.25, 19.5, 5, 250, 360)))])
    else:
        tras = U([Point(17.25, 6.5).buffer(2.25, quad_segs=Q * 2),
                  Polygon(caminho(arco(17.25, 19.5, 5, 180, 360))).buffer(W / 2, join_style='round', quad_segs=Q)])
    return U([frente, tras.difference(frente.buffer(2, quad_segs=Q))])

# Aviso: o triângulo. O lado da esquerda sobe para a direita, fica inteiro e passa do vértice; o da
# direita é cortado pelo vão paralelo a ele, como na seta.
def aviso(cheio=False):
    a, bl, br = (12, 2), (1.5, 21.75), (22.5, 21.75)
    excl = U([t([(12, 11), (12, 13)]), Point(12, 17.25).buffer(1.25, quad_segs=Q)])
    if not cheio:
        tri = corta_seta([bl, a], t([a, br, bl]), ext=0, perto=box(0, 0, 24, 10))
        return U([tri, excl])
    return cheio_de([a, br, bl]).difference(excl)

# Plano: a lista de tarefas, com o visto no lugar do ponto. Refeito do zero (a prancheta lia como
# documento).
def plano(cheio=False):
    def visto_(y):
        return t([(4, y), (5.75, y + 1.5), (9, y - 1.75)])
    if not cheio:
        ys = (5.5, 12, 18.5)
        return U([visto_(ys[0]), visto_(ys[1]), Point(5.75, ys[2]).buffer(1.25, quad_segs=Q)] +
                 [t([(13.5, y), (20.5, y)]) for y in ys])
    ys = (5.25, 12, 18.75)
    return U([visto_(ys[0]), visto_(ys[1]), Point(5.75, ys[2]).buffer(1.75, quad_segs=Q)] +
             [t([(14.25, y), (20, y)], WC) for y in ys])

def negociacao(cheio=False):
    w = WC if cheio else W
    a = 3.5
    y1, y2 = (7.5, 16.5) if not cheio else (6.75, 17.25)
    return U([t([(4, y1), (20, y1)], w), t([(20 - a, y1 - a), (20, y1), (20 - a, y1 + a)], w),
              t([(20, y2), (4, y2)], w), t([(4 + a, y2 - a), (4, y2), (4 + a, y2 + a)], w)])

icone(G, 'festa', 'Festa', festa(), festa(True),
      corte='Sem vão: o confete sai na reta que sobe para a direita, a direção do corte.', leitura='festa, comemoração')
icone(G, 'despesa', 'Despesa', despesa(), despesa(True),
      corte='A seta sai da moeda subindo para a direita, e a moeda se abre onde ela passa, como o quadrado do link externo.',
      leitura='saída, despesa')
icone(G, 'pagamento', 'Pagamento', pagamento(), pagamento(True), corte='Sem corte.', leitura='cartão, pagamento')
icone(G, 'recebido', 'Recebido', recebido(), recebido(True),
      corte='A mesma seta da despesa, entrando: ela desce para a esquerda e a moeda se abre onde ela passa.',
      leitura='entrada, recebido')
icone(G, 'saldo', 'Saldo', saldo(), saldo(True),
      corte='Sem corte. Refeito do zero: a carteira lia como um C. No cheio, os pratos e a base enchem.',
      leitura='balança, saldo')
icone(G, 'pessoa', 'Pessoa', pessoa(), pessoa(True),
      corte='Refeita: no traço, a cabeça se abre no alto à direita, num vão reto (o brilho da lente da câmera), e o círculo não fecha. No cheio, a cabeça é inteira: o vão num disco cheio parecia erro.',
      leitura='pessoa, perfil')
icone(G, 'equipe', 'Equipe', equipe(), equipe(True),
      corte='A pessoa da frente é a de Pessoa; a de trás fica atrás dela, separada pelo vão. A cabeça de trás é um ponto: com o brilho nas duas, lia como %. No cheio, sem o brilho (parecia erro).',
      leitura='equipe, grupo')
icone(G, 'aviso', 'Aviso', aviso(), aviso(True),
      corte='No traço, o lado da esquerda sobe para a direita e fica inteiro até o vértice; o da direita é cortado pelo vão paralelo a ele, como na seta. No cheio, sem o corte (parecia uma rachadura).',
      leitura='aviso, atenção', nota='O ponto de exclamação fica a 1,7 dos lados (o mínimo é 2): o triângulo é estreito no alto.')
icone(G, 'plano', 'Plano', plano(), plano(True),
      corte='Sem corte, como o menu e a lista. Refeito do zero: a prancheta lia como documento.', leitura='plano, lista de tarefas')
icone(G, 'negociacao', 'Negociação', negociacao(), negociacao(True),
      corte='Sem corte, como o ordenar: com o corte da seta, as pontas viram pedaços soltos.', leitura='troca, negociação')

# =====================================================================================
# 5. Interface: os que a ABS-18 propôs (favorito, play, pausa) e os oito da conferência do Bastidores (5/12)
# =====================================================================================
G = 'navegacao'

# Favorito: o coração. O lado da direita do bico sobe para a direita, fica inteiro e passa do bico; o da
# esquerda é cortado pelo vão paralelo a ele, como na seta.
def coracao_eixo():
    return U([Point(7.75, 9.25).buffer(4.5, quad_segs=Q * 2), Point(16.25, 9.25).buffer(4.5, quad_segs=Q * 2),
              Polygon([(3.6, 11), (12, 20.25), (20.4, 11), (12, 8)])])

def favorito(cheio=False):
    e = coracao_eixo()
    g = e.buffer(W / 2, join_style='round', quad_segs=Q)
    if not cheio:
        g = g.difference(e.buffer(-W / 2, join_style='round', quad_segs=Q))
    return corta_seta([(12, 20.25), (20.4, 11)], g, ext=0, perto=box(0, 17, 24, 24)) if not cheio else \
        corta_seta([(12, 20.25), (20.4, 11)], g, ext=0, w=W, perto=box(0, 17, 24, 24))

def play(cheio=False):
    tri = [(7, 4.5), (19.5, 12), (7, 19.5)]
    if not cheio:
        g = contorno(tri)
    else:
        g = cheio_de(tri)
    return corta_seta([(7, 19.5), (19.5, 12)], g, ext=1.5, perto=box(13, 0, 24, 24))

def pausa(cheio=False):
    w = WC if cheio else W
    return U([t([(8.5, 5), (8.5, 19)], w), t([(15.5, 5), (15.5, 19)], w)])

icone(G, 'favorito', 'Favorito', favorito(), favorito(True),
      corte='O lado da direita do bico sobe para a direita e fica inteiro; perto do bico, o da esquerda é cortado pelo vão paralelo a ele, como na seta.',
      leitura='favorito, curtir', busca='coracao salvar curtir')
icone(G, 'play', 'Play', play(), play(True),
      corte='O lado de baixo sobe para a direita, fica inteiro e passa da ponta; o de cima é cortado pelo vão paralelo a ele, como na seta.',
      leitura='play, tocar', busca='tocar video set')
icone(G, 'pausa', 'Pausa', pausa(), pausa(True), corte='Sem corte.', leitura='pausa', busca='parar')

# Início: a casa de sempre das interfaces. O lado da esquerda do telhado sobe para a direita, fica inteiro
# até a cumeeira, e o da direita é cortado pelo vão paralelo a ele, como no Aviso. Paredes com o raio
# das caixas pequenas e a porta em pé.
def inicio(cheio=False):
    a, bl, br = (12, 3), (3.5, 11.5), (20.5, 11.5)
    paredes = caminho((6, 9.5), arco(8.5, 17.75, 2.5, 180, 90), arco(15.5, 17.75, 2.5, 90, 0), (18, 9.5))
    if not cheio:
        teto = corta_seta([bl, a], t([a, br]), ext=0, perto=box(0, 0, 24, 8.5))
        return U([teto, t(paredes), t([(12, 20.25), (12, 15.75)])])
    silhueta = U([Polygon([bl, a, br]), Polygon(paredes + [(18, 9.5)])]).buffer(W / 2, join_style='round', quad_segs=Q)
    silhueta = U([silhueta, t([bl, a, br])])
    return silhueta.difference(U([t([(12, 21), (12, 15.75)]), box(10.75, 15.75, 13.25, 24)]))

# Casa: o prédio da casa de festa, para separar de Início em 16 px. Teto reto, o letreiro solto em cima,
# a porta em arco e a calçada, que passa dos dois lados. Sem corte: nenhuma linha sobe para a direita.
def casa(cheio=False):
    fachada = caminho((4.25, 21.25), (4.25, 11.75), arco(6.75, 11.75, 2.5, 180, 270), arco(17.25, 11.75, 2.5, 270, 360), (19.75, 21.25))
    letreiro = t([(7.5, 4.5), (16.5, 4.5)])
    porta = caminho((9.5, 21.25), (9.5, 17.25), arco(12, 17.25, 2.5, 180, 360), (14.5, 21.25))
    calcada = t([(2.75, 21.25), (21.25, 21.25)])
    if not cheio:
        return U([t(fachada), letreiro, t(porta), calcada])
    corpo = U([Polygon(fachada).buffer(W / 2, join_style='round', quad_segs=Q), calcada])
    vao_porta = Polygon(caminho((9.5, 21.5), *porta[1:], (14.5, 21.5))).buffer(W / 2, join_style='round', quad_segs=Q)
    return U([corpo.difference(vao_porta), letreiro, t([(2.75, 21.25), (9.5, 21.25)]), t([(14.5, 21.25), (21.25, 21.25)])])

# Ajustes: a engrenagem de seis dentes. O miolo abre no alto à direita (o brilho da lente da câmera).
# Os dentes passam um pouco da forma-guia redonda (borda a 10,25 do centro): passo ótico, a ponta
# do dente pesa menos que a borda de um círculo.
def engrenagem(cheio=False, dentes=6, rp=9, rb=6.5, rf=2, larg=3.5):
    cx = cy = 12
    ds = []
    for k in range(dentes):
        a = math.radians(-90 + 360 / dentes * k)
        ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        h = larg / 2
        ds.append(Polygon([(cx + ux * (rb - 1) + nx * h * 1.2, cy + uy * (rb - 1) + ny * h * 1.2), (cx + ux * rp + nx * h, cy + uy * rp + ny * h),
                           (cx + ux * rp - nx * h, cy + uy * rp - ny * h), (cx + ux * (rb - 1) - nx * h * 1.2, cy + uy * (rb - 1) - ny * h * 1.2)]))
    eixo = arredonda(U([Point(cx, cy).buffer(rb, quad_segs=Q * 2)] + ds), 0.75)
    if not cheio:
        aro = eixo.buffer(W / 2, join_style='round', quad_segs=Q).difference(eixo.buffer(-W / 2, join_style='round', quad_segs=Q))
        return U([aro, anel_eixo(cx, cy, rf).difference(brilho(cx, cy, rf))])
    return eixo.buffer(W / 2, join_style='round', quad_segs=Q).difference(Point(cx, cy).buffer(3, quad_segs=Q * 2))

# Tema claro e tema escuro: o par sol e lua, com a mesma área de tinta (conferida no relatório). No
# sol, o raio que sobe para a direita, prolongado, abre o miolo. Cheio: o miolo enche e cresce; os
# raios ficam com o traço (com 4,5 viravam pétalas).
def sol(cheio=False):
    cx = cy = 12
    rc, r0, r1 = (3, 7.75, 9.25) if not cheio else (3.25, 7.75, 9.25)
    raios = U([t([(cx + r0 * math.cos(math.radians(a)), cy + r0 * math.sin(math.radians(a))),
                  (cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a)))]) for a in range(0, 360, 45)])
    if not cheio:
        return U([raios, anel_eixo(cx, cy, rc).difference(raio((cx, cy), (cx + 1, cy - 1), VAO))])
    return U([raios, Point(cx, cy).buffer(rc + W / 2, quad_segs=Q * 2)])

# Lua: o crescente aberto para o alto à direita. É duas curvas, sem círculo fechado, então fica sem
# corte. O traço corre por dentro da silhueta, e o cheio enche a mesma silhueta.
def lua(cheio=False):
    cres = arredonda(Point(11.5, 12.5).buffer(7.5, quad_segs=Q * 2).difference(Point(16.25, 7.75).buffer(5.75, quad_segs=Q * 2)), 0.6)
    fora = cres.buffer(W / 4, join_style='round', quad_segs=Q)
    if not cheio:
        return fora.difference(cres.buffer(-W * 3 / 4, join_style='round', quad_segs=Q))
    return fora

# Recolher: a seta para a esquerda da família contra a barra do menu lateral. O vão entre a ponta e a
# barra é o do corte (2,5 no traço, 2 no cheio).
def recolher(cheio=False):
    w = WC if cheio else W
    seta = gira(seta_cortada(w, VAO, ponta=(14.75, 12) if not cheio else (13.25, 12), braco=6, inicio=4 if not cheio else 4.25), 2)
    return U([seta, t([(4.25, 4.5), (4.25, 19.5)], w)])

# Pasta: a do Drive, com a aba à esquerda. Sem corte: a quina da aba desce para a direita, e com a aba
# do outro lado (para a quina subir) lia como etiqueta.
def pasta(cheio=False):
    eixo = caminho(arco(6.25, 6.75, 2.5, 180, 270), (9.25, 4.25), (11.75, 6.75), (17.25, 6.75), arco(17.25, 9.25, 2.5, 270, 360),
                   arco(17.25, 17.25, 2.5, 0, 90), arco(6.25, 17.25, 2.5, 90, 180), (3.75, 6.75))
    return tubo(eixo[:-1], W, canto='redondo', fechado=True) if not cheio else cheio_de(eixo)

# Séries: a festa que se repete. O cartaz da frente e as bordas dos de trás, cada vez mais curtas.
# Desenho diferente do Copiar (dois papéis cortados) de propósito.
def series(cheio=False):
    cartao = caixa(4.25, 12.25, 19.75, 20.75, 2.5)
    atras = U([t([(6.75, 7.75), (17.25, 7.75)]), t([(9.25, 3.25), (14.75, 3.25)])])
    return U([contorno(cartao) if not cheio else cheio_de(cartao), atras])

icone(G, 'inicio', 'Início', inicio(), inicio(True),
      corte='O lado da esquerda do telhado sobe para a direita e fica inteiro até a cumeeira; o da direita é cortado pelo vão paralelo a ele, como no Aviso.',
      leitura='início, casa', busca='home casa pagina inicial')
icone(G, 'ajustes', 'Ajustes', engrenagem(), engrenagem(True),
      corte='O miolo abre no alto à direita, no brilho que sobe para a direita, como a lente da câmera. No cheio, o miolo é um furo inteiro.',
      leitura='ajustes, configurações', busca='engrenagem configuracoes preferencias')
icone(G, 'tema-claro', 'Tema claro', sol(), sol(True),
      corte='O raio que sobe para a direita, prolongado, abre o miolo do sol. No cheio, o miolo enche e os raios ficam com o traço.',
      leitura='sol, claro', busca='sol dia luz modo')
icone(G, 'tema-escuro', 'Tema escuro', lua(), lua(True),
      corte='Sem corte: o crescente já é aberto e sem círculo fechado. O par do sol, com a mesma área de tinta.',
      leitura='lua, escuro', busca='lua noite modo')
icone(G, 'recolher', 'Recolher', recolher(), recolher(True),
      corte='A seta para a esquerda da família, com o mesmo corte, contra a barra do menu lateral.',
      leitura='recolher, fechar painel', busca='menu lateral fechar painel')
icone(G, 'pasta', 'Pasta', pasta(), pasta(True),
      corte='Sem corte: a quina da aba desce para a direita. Com a aba à direita, para a quina subir, lia como etiqueta.',
      leitura='pasta, arquivos', busca='drive arquivos documentos')

G = 'festa'
icone(G, 'casa', 'Casa', casa(), casa(True),
      corte='Sem corte. Teto reto, letreiro, porta em arco e calçada: o prédio da casa de festa, que não se confunde com Início em 16 px.',
      leitura='casa de show, prédio', busca='local predio balada clube')

G = 'gestao'
icone(G, 'series', 'Séries', series(), series(True),
      corte='Sem corte. O cartaz da frente e as bordas dos de trás; desenho diferente do Copiar de propósito.',
      leitura='pilha, coleção', busca='serie recorrente edicoes colecao')

# ---------- manifesto ----------
# O Bastidores copia a pasta e confere cada arquivo pelo hash (CLAUDE.md, "Ícones"). A ordem é a da
# família: grupo, depois a ordem de desenho.
import hashlib
ordem = [g for g, _ in GRUPOS]
ICONES.sort(key=lambda i: ordem.index(i['grupo']))
# Hash da família: sha256 das linhas "arquivo:sha256\n", em ordem alfabética do arquivo. O
# confere:icones e o Bastidores refazem a mesma conta.
linhas = []
for i in ICONES:
    i['arquivos'] = {}
    for v in i['versoes']:
        nome = f"{i['id']}.svg" if i['rede'] else f"{i['id']}-{v}.svg"
        h = hashlib.sha256(open(os.path.join(SAI, PASTA, nome), 'rb').read()).hexdigest()
        i['arquivos'][v] = dict(arquivo=nome, sha256=h)
        linhas.append(f'{nome}:{h}\n')
conjunto = hashlib.sha256(''.join(sorted(linhas)).encode())
manifesto = dict(familia='@bsurda, luz negra', versao=VERSAO, total=len(ICONES), hash=conjunto.hexdigest(),
                 regras='https://festaabsurda.com/camarim/manual#icones', grupos=[dict(id=g, nome=n) for g, n in GRUPOS], icones=ICONES)
json.dump(manifesto, open(os.path.join(SAI, PASTA, 'manifesto.json'), 'w'), ensure_ascii=False, indent=1)
open(os.path.join(SAI, PASTA, 'manifesto.json'), 'a').write('\n')
print(len(ICONES), 'ícones, versão', VERSAO, conjunto.hexdigest()[:12])
