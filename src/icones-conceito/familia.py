# Gera a família inteira na luz negra (ABS-18): os uns 50 da lista de partida do brief
# (notas/briefs/icones.md), cada um em traço e cheio, mais a proposta de lista (fica, sai, falta).
# Só conceito, só na branch tst-icones-ideias. Rodar: python3 -B src/icones-conceito/familia.py
# Precisa de shapely. Sai em svg/luz-negra-familia/ (um SVG por ícone e versão) e familia.json,
# que a prévia /icones-conceito lê.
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

PASTA = 'luz-negra-familia'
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
    ('gestao', 'Gestão (Bastidores)'),
    ('falta', 'O que falta na lista'),
]

def vaos_entre_pecas(geom):
    """Menor distância entre peças separadas (deve ser 2 ou mais)."""
    ps = [geom] if geom.geom_type == 'Polygon' else list(geom.geoms)
    m = 99
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            m = min(m, ps[i].distance(ps[j]))
    return m

def icone(grupo, id, nome, traco, cheio, marca='fica', motivo='', corte='', leitura='', nota=''):
    for v, g in (('traco', traco), ('cheio', cheio)):
        g = g.buffer(0)
        m = vaos_entre_pecas(g)
        if m < 1.99:
            print(f'  ! {id}-{v}: vão entre peças de {m:.2f}')
        grava(PASTA, f'{id}-{v}', g)
    ICONES.append(dict(grupo=grupo, id=id, nome=nome, marca=marca, motivo=motivo, corte=corte, leitura=leitura, nota=nota))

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

# Voltar: a seta que faz a curva (volta ao que estava).
def voltar(w):
    a = 4.5
    return U([t([(4.5 + a, 9 - a), (4.5, 9), (4.5 + a, 9 + a)], w),
              t(caminho((4.5, 9), (14.25, 9), arco(14.25, 14.25, 5.25, 270, 450), (10, 19.5)), w)])
icone(G, 'voltar', 'Voltar', voltar(W), voltar(WC), marca='sai',
      motivo='Repetido: no site, voltar é a seta para a esquerda. A seta em curva lê como "desfazer", que o site não tem.',
      corte='Sem corte: braços curtos demais.', leitura='desfazer, voltar')

if __name__ == '__main__' and 'so' not in sys.argv:
    pass

json.dump({'grupos': [dict(id=g, nome=n) for g, n in GRUPOS], 'icones': ICONES},
          open(os.path.join(SAI, PASTA, 'familia.json'), 'w'), ensure_ascii=False, indent=1)
print(len(ICONES), 'ícones')
