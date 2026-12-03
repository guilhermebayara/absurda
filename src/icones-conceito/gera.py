# Gera os SVGs do conceito ABS-16 (três ideias da festa, quatro ícones, traço e cheio).
# Só conceito, só na branch tst-icones-ideias. Rodar: python3 src/icones-conceito/gera.py
# Precisa de shapely (pip install shapely). Cada ícone é montado com peças (tubo, fita, faixa de
# corte) e sai como um único path preenchido, sem máscara, em grade de 24.
import math, os
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union
from shapely import set_precision

AQUI = os.path.dirname(os.path.abspath(__file__))
SAI = os.path.join(AQUI, 'svg')
Q = 24  # segmentos por quarto de círculo

# ---------- peças ----------
def arco(cx, cy, r, a0, a1, n=None):
    """Pontos de um arco; ângulo em graus, 0 = direita, 90 = baixo (eixo y da tela)."""
    n = n or max(4, int(abs(a1 - a0) / 90 * Q))
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def caminho(*partes):
    pts = []
    for p in partes:
        for q in (p if isinstance(p, list) else [p]):
            if not pts or (abs(pts[-1][0] - q[0]) > 1e-9 or abs(pts[-1][1] - q[1]) > 1e-9):
                pts.append(q)
    return pts

CAP = {'reto': 'flat', 'redondo': 'round', 'quadrado': 'square'}
JOIN = {'vivo': 'mitre', 'redondo': 'round'}

def tubo(pts, w=2, ponta='reto', canto='vivo', fechado=False):
    if fechado:
        poly = Polygon(pts)
        return poly.buffer(w / 2, join_style=JOIN[canto], mitre_limit=10, quad_segs=Q).difference(poly.buffer(-w / 2, join_style=JOIN[canto], mitre_limit=10, quad_segs=Q))
    return LineString(pts).buffer(w / 2, cap_style=CAP[ponta], join_style=JOIN[canto], mitre_limit=10, quad_segs=Q)

def linha(pts):
    return LineString(pts)

def faixa(p0, p1, w, ate=60):
    """Faixa de largura w sobre a reta que passa por p0 e p1 (prolongada)."""
    (x0, y0), (x1, y1) = p0, p1
    d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return LineString([(x0 - ux * ate, y0 - uy * ate), (x1 + ux * ate, y1 + uy * ate)]).buffer(w / 2, cap_style='flat')

def raio(p0, p1, w, ate=60):
    """Faixa de largura w que nasce em p0 (ponta reta) e segue na direção de p1."""
    (x0, y0), (x1, y1) = p0, p1
    d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return LineString([(x0, y0), (x1 + ux * ate, y1 + uy * ate)]).buffer(w / 2, cap_style='flat')

def semiplano(p0, p1):
    """Lado esquerdo (olhando de p0 para p1, na tela) da reta p0-p1."""
    (x0, y0), (x1, y1) = p0, p1
    d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d
    nx, ny = uy, -ux
    L = 200
    a = (x0 - ux * L, y0 - uy * L); b = (x1 + ux * L, y1 + uy * L)
    return Polygon([a, b, (b[0] + nx * L, b[1] + ny * L), (a[0] + nx * L, a[1] + ny * L)])

def corta_ponta(geom, p0, p1, lado_p, perto=3.5):
    """Corta a ponta de geom pela reta p0-p1, ficando do lado de lado_p. Só mexe perto de p0."""
    s = semiplano(p0, p1)
    fora = s if not s.contains(Point(lado_p)) else box(-60, -60, 84, 84).difference(s)
    return geom.difference(fora.intersection(Point(p0).buffer(perto, quad_segs=Q)))

def corta_tubo(centro, corte, folga, w=2, ponta='redondo', canto='redondo'):
    """Tubo de ponta redonda interrompido: tira do eixo tudo que estiver a menos de folga+w/2 do corte."""
    eixo = centro.difference(corte.buffer(folga / 2 + w / 2, quad_segs=Q) if corte.geom_type != 'Polygon' else corte.buffer(folga + w / 2 - 1e-9, quad_segs=Q))
    return eixo.buffer(w / 2, cap_style=CAP[ponta], join_style=JOIN[canto], quad_segs=Q)

def arredonda(geom, r):
    """Arredonda os cantos de fora e de dentro (abertura e fechamento)."""
    return geom.buffer(-r, quad_segs=Q).buffer(2 * r, quad_segs=Q).buffer(-r, quad_segs=Q)

def quadrado_arredondado(x0, y0, x1, y1, r):
    if r <= 0: return box(x0, y0, x1, y1)
    return box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, quad_segs=Q)

def tangente_do_alfinete(cx, cy, r, tx, ty, lado):
    """Ponto de tangência no círculo (cx, cy, r) da reta que sai da ponta (tx, ty). lado = -1 esquerda, 1 direita."""
    d = math.hypot(tx - cx, ty - cy)
    base = math.atan2(ty - cy, tx - cx)
    a = math.acos(r / d)
    ang = base - lado * a
    return (cx + r * math.cos(ang), cy + r * math.sin(ang)), math.degrees(ang)

# ---------- saída ----------
def d_de(geom):
    geom = set_precision(geom.buffer(0), 0.001)
    polys = [geom] if geom.geom_type == 'Polygon' else [g for g in getattr(geom, 'geoms', []) if g.geom_type == 'Polygon']
    partes = []
    def anel(coords):
        c = list(coords)[:-1]
        f = lambda v: ('%.3f' % v).rstrip('0').rstrip('.')
        return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in c) + 'Z'
    for p in polys:
        if p.is_empty: continue
        partes.append(anel(p.exterior.coords))
        for i in p.interiors: partes.append(anel(i.coords))
    return ''.join(partes)

def grava(ideia, nome, geom, nota=''):
    os.makedirs(os.path.join(SAI, ideia), exist_ok=True)
    fora = geom.difference(box(0, 0, 24, 24))
    assert fora.area < 1e-6, f'{ideia}/{nome} sai da tela de 24'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="{d_de(geom)}"/></svg>\n'
    open(os.path.join(SAI, ideia, nome + '.svg'), 'w').write(svg)
    return geom

U = unary_union

# ---------- passo zero: o exemplo do Gui, recalibrado ----------
# Medido em notas/briefs/icones-exemplo-link-externo.png: traço 2, terminal reto, quadrado com eixo de
# 4 a 20 (18 por fora) e raio 4 no eixo, haste de (11,13) a (20,4), cabeça com braços de 6 e canto vivo,
# vão de 4 entre o quadrado e a cabeça, e o canto de baixo cortado pela haste prolongada (faixa de 2).
def quadrado_aberto(i, r, a, w=2, ponta='reto', canto='vivo'):
    """Quadrado com eixo de i a 24-i, raio r, aberto no canto de cima à direita: o lado de cima termina
    em x=a e o da direita começa em y=24-a."""
    j = 24 - i
    pts = caminho((a, i), (i + r, i) if r else (i, i), arco(i + r, i + r, r, 270, 180) if r else [], (i, j - r) if r else (i, j),
                  arco(i + r, j - r, r, 180, 90) if r else [], (j - r, j) if r else (j, j), arco(j - r, j - r, r, 90, 0) if r else [], (j, 24 - a))
    return pts

def link_gui():
    sq = tubo(quadrado_aberto(4, 4, 10))
    sq = sq.difference(faixa((11, 13), (20, 4), 2))
    cabeca = tubo([(14, 4), (20, 4), (20, 10)])
    haste = tubo([(11, 13), (20, 4)])
    return U([sq, cabeca, haste])

grava('calibragem', 'link-externo', link_gui())

# ---------- ideia 1: letreiro de neon ----------
# Tubo de 2, ponta redonda, curva no lugar de canto. Peça não encosta em peça: onde um tubo chega perto
# de outro, ele para a 2 de distância, como o tubo que entra no suporte. Onde o vão fica nasce de uma
# linha do próprio ícone.
def meio_plano(k):
    """Pontos com x - y <= k (o lado de baixo, à esquerda, de uma reta a 45°)."""
    return Polygon([(-60, -60 - k), (60, 60 - k), (-60, 60)])

def neon_link(cheio=False):
    quad = linha(quadrado_aberto(4, 4, 10))
    diag = linha([(-10, 34), (34, -10)])                       # a haste prolongada (x + y = 24)
    sq = corta_tubo(quad, diag, 2)
    cabeca = tubo(caminho((15, 4), (18.5, 4), arco(18.5, 5.5, 1.5, 270, 360), (20, 9)), ponta='redondo', canto='redondo')
    haste = tubo([(10.5, 13.5), (15.5, 8.5)], ponta='redondo')
    if not cheio:
        return U([sq, cabeca, haste])
    # Placa acesa: o miolo do quadrado cheio, chanfrado onde ele se abre para a cabeça (a reta que
    # passa pelas duas pontas do quadrado), com a haste vazada e o mesmo corte no canto de baixo.
    placa = arredonda(quadrado_arredondado(3, 3, 21, 21, 5).intersection(meio_plano(6)), 1)
    placa = placa.difference(tubo([(10.5, 13.5), (30, -6)], ponta='redondo'))
    return U([placa, cabeca])

def neon_seta(cheio=False):
    if not cheio:
        cabeca = tubo([(12, 5), (19, 12), (12, 19)], ponta='redondo', canto='redondo')
        haste = tubo([(4, 12), (13, 12)], ponta='redondo')  # 2 de vão até os braços (distância à reta do braço)
        return U([cabeca, haste])
    tri = Polygon([(12, 5), (19, 12), (12, 19)]).buffer(1, join_style='round', quad_segs=Q)
    haste = tubo([(4, 12), (13, 12)], ponta='redondo')
    return U([tri, haste])

def alfinete(cx, cy, r, ty):
    tl, al = tangente_do_alfinete(cx, cy, r, 12, ty, -1)
    tr, ar = tangente_do_alfinete(cx, cy, r, 12, ty, 1)
    return tl, al, tr, ar

def neon_local(cheio=False):
    cx, cy, r = 12, 8.5, 5.5
    ty = cy + r * math.sqrt(5)                                 # pernas na inclinação 2 para 1, a do A do @
    tl, al, tr, ar = alfinete(cx, cy, r, ty)
    contorno = caminho(arco(cx, cy, r, al, ar + 360 if ar < al else ar), (12, ty), tl)
    if not cheio:
        # Um tubo só: começa no anel, desce pela perna da direita, dobra na ponta e sobe pela da
        # esquerda. Ele para antes de fechar, no ponto em que a perna encontra o anel: é onde o anel
        # do @ também se abre.
        eixo = linha(contorno)
        gap = Point(tl).buffer(2, quad_segs=Q)                  # 2 de vão entre as pontas redondas
        t = eixo.difference(gap).buffer(1, cap_style='round', join_style='round', quad_segs=Q)
        return U([t, Point(cx, cy).buffer(2, quad_segs=Q)])
    corpo = Polygon(contorno).buffer(1, join_style='round', quad_segs=Q)
    return corpo.difference(Point(cx, cy).buffer(2, quad_segs=Q))

def neon_pessoa(cheio=False):
    torso = linha(arco(12, 21, 7, 180, 360))
    t_torso = tubo(list(torso.coords), ponta='redondo')
    cab = linha(arco(12, 7, 4, 90, 450, 96))
    t_cab = corta_tubo(cab, t_torso, 2)
    if not cheio:
        return U([t_torso, t_cab])
    corpo = Polygon(arco(12, 21, 8, 180, 360)).buffer(0)
    corpo = arredonda(corpo, 1)
    cabeca = Point(12, 7.5).buffer(5, quad_segs=Q).difference(corpo.buffer(2, quad_segs=Q))
    return U([corpo, cabeca])

IDEIAS = {}
for nome, f in [('link-externo', neon_link), ('seta', neon_seta), ('local', neon_local), ('pessoa', neon_pessoa)]:
    grava('neon', nome + '-traco', f())
    grava('neon', nome + '-cheio', f(True))

# ---------- ideia 2: fita e adesivo ----------
# Traço: tiras de fita de 2, retas, sem curva; onde uma tira encontra outra elas se sobrepõem (canto
# vivo). A ponta de tira na horizontal é cortada como as letras da logo: na inclinação 2 para 1 do @,
# sempre no mesmo sentido (/). Ponta de tira em pé é reta, como as hastes da logo. Corte entre peças
# nasce de uma linha do ícone. Cheio: o adesivo, a mesma forma recortada inteira, cantos de faca (raio 1).
A2 = (1, -2)  # direção do corte da logo (/)

def corte_logo(geom, ponto, fica):
    """Corta a ponta de uma tira pela reta do @ (2 para 1) que passa em ponto; fica = ponto que permanece."""
    p0 = ponto; p1 = (ponto[0] + A2[0], ponto[1] + A2[1])
    return corta_ponta(geom, p0, p1, fica)

def tira(p0, p1, w=2, sobra0=0, sobra1=0):
    (x0, y0), (x1, y1) = p0, p1
    d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return LineString([(x0 - ux * sobra0, y0 - uy * sobra0), (x1 + ux * sobra1, y1 + uy * sobra1)]).buffer(w / 2, cap_style='flat')

def fita_link(cheio=False):
    quad = tubo([(10, 4), (4, 4), (4, 20), (20, 20), (20, 14)])
    quad = corte_logo(quad.union(tira((10, 4), (4, 4), sobra0=3)), (10, 4), (6, 4))
    quad = quad.difference(faixa((11, 13), (20, 4), 2))                 # a haste prolongada corta o canto
    cabeca = corte_logo(tubo([(13, 4), (20, 4), (20, 10)]).union(tira((14, 4), (20, 4), sobra0=3)), (14, 4), (18, 4))
    haste = corta_ponta(tira((11, 13), (20, 4), sobra0=3), (11, 13.5), (24, 13.5), (15, 9))  # rabo cortado na horizontal
    if not cheio:
        return U([quad, cabeca, haste])
    # adesivo: o miolo inteiro, chanfrado na reta perpendicular à haste, com a haste vazada
    adesivo = arredonda(box(3, 3, 21, 21).intersection(meio_plano(5.5)), 0.6)
    adesivo = adesivo.difference(corta_ponta(tira((11, 13), (30, -6), sobra0=3), (11, 13.5), (24, 13.5), (15, 9)))
    return U([adesivo, cabeca])

def fita_seta(cheio=False):
    haste = corte_logo(tira((3.5, 12), (18.5, 12), sobra0=2), (3.5, 12), (10, 12))
    bracos = tubo([(11.5, 5), (18.5, 12), (11.5, 19)]).union(tira((11.5, 5), (18.5, 12), sobra0=2)).union(tira((11.5, 19), (18.5, 12), sobra0=2))
    # as pontas dos braços são cortadas na horizontal: continuam a direção da haste
    bracos = corta_ponta(bracos, (0, 5.5), (24, 5.5), (16, 9)) if False else bracos.intersection(box(0, 4, 24, 20))
    if not cheio:
        return U([haste, bracos])
    tri = arredonda(Polygon([(11.5, 5), (18.5, 12), (11.5, 19)]).buffer(1, join_style='mitre'), 0.6).intersection(box(0, 5, 24, 19))
    return U([haste, tri])

def fita_local(cheio=False):
    cx, cy, r = 12, 8, 5
    ty = cy + r * math.sqrt(5)
    tl, al, tr, ar = alfinete(cx, cy, r, ty)
    anel = Point(cx, cy).buffer(r + 1, quad_segs=Q).difference(Polygon(caminho(arco(cx, cy, r, al, ar + 360 if ar < al else ar), (12, ty))).buffer(-1, join_style='mitre'))
    perna_e = tira(tl, (12, ty), sobra1=0)
    # a perna da direita passa da ponta, como a perna do A sai do anel do @; a sobra é cortada na horizontal
    perna_d = tira(tr, (12, ty), sobra1=3).intersection(box(0, 0, 24, ty + 1.6))
    ponta = tubo([tl, (12, ty), tr])
    forma = U([anel, perna_e, perna_d, ponta])
    ponto = Point(cx, cy).buffer(2, quad_segs=Q)
    if not cheio:
        return U([forma, ponto])
    corpo = U([Polygon(caminho(arco(cx, cy, r, al, ar + 360 if ar < al else ar), (12, ty))).buffer(1, join_style='mitre'), perna_d])
    return corpo.difference(ponto).intersection(box(0, 0, 24, 22))

def fita_pessoa(cheio=False):
    cab_c, cab_r = (12, 6.5), 3.5
    # o tronco tem os lados na inclinação do A do @; as pontas de baixo são cortadas na horizontal
    # tronco: ombros chanfrados na inclinação do A do @; as pontas de baixo, em pé, são retas
    tronco = tubo([(5, 21), (5, 18), (7, 14), (17, 14), (19, 18), (19, 21)])
    cab = Point(*cab_c).buffer(cab_r + 1, quad_segs=Q).difference(Point(*cab_c).buffer(cab_r - 1, quad_segs=Q))
    if not cheio:
        return U([tronco, cab])
    corpo = arredonda(Polygon([(4, 21), (4, 18), (6.5, 13), (17.5, 13), (20, 18), (20, 21)]), 0.6)
    return U([corpo, Point(*cab_c).buffer(cab_r + 1, quad_segs=Q)])

for nome, f in [('link-externo', fita_link), ('seta', fita_seta), ('local', fita_local), ('pessoa', fita_pessoa)]:
    grava('fita', nome + '-traco', f())
    grava('fita', nome + '-cheio', f(True))

# ---------- ideia 3: carimbo de entrada ----------
# Peso cheio: traço de 3, eixos em meio (bordas na grade). A tinta arredonda o canto de fora (raio 0,5)
# e enche o de dentro. A ponta é reta. O corte é a faixa onde o carimbo não pegou tinta: nasce de uma
# linha do ícone, como nas outras. A borda gasta são mordidas pequenas (raio 0,6) só em lado comprido
# de fora, longe de ponta, vão e canto; em 16 px elas somem sem virar ruído.
W3 = 3
def tinta(geom):
    return arredonda(geom, 0.5)

def gasta(geom, *_):
    """Tentativas de borda gasta descartadas (ver relatório da ABS-16): mordida redonda e raspão raso
    pareciam defeito em 96 px; a borda tremida comia os vãos de 2 e sumia em 24 px. O gasto que ficou
    é o próprio corte, a faixa onde o carimbo não pegou tinta."""
    return geom

def carimbo_link(cheio=False):
    quad = tubo(quadrado_aberto(4.5, 3.5, 9.5), W3)
    quad = quad.difference(faixa((11, 13), (19.5, 4.5), 2.5))
    cabeca = tubo([(13.5, 4.5), (19.5, 4.5), (19.5, 10.5)], W3)
    haste = tubo([(11.5, 12.5), (19.5, 4.5)], W3)
    if not cheio:
        return gasta(tinta(U([quad, cabeca, haste])), (3, 13, 90), (13, 21))
    placa = tinta(quadrado_arredondado(3, 3, 21, 21, 5).intersection(meio_plano(4.9)))
    placa = placa.difference(tubo([(11.5, 12.5), (30, -6)], 2.4))
    return gasta(U([placa, tinta(cabeca)]), (3, 13, 90), (13, 21))

def carimbo_seta(cheio=False):
    if not cheio:
        g = tinta(U([tubo([(3, 12), (18.5, 12)], W3), tubo([(12, 5.5), (18.5, 12), (12, 18.5)], W3, canto='vivo')]))
        return gasta(g, (8, 13.5))
    g = tinta(U([tubo([(3, 12), (13, 12)], W3), Polygon([(10.5, 4), (20, 12), (10.5, 20)]).buffer(0)]))
    return gasta(g, (7, 13.5))

def carimbo_local(cheio=False):
    cx, cy, r = 12, 8.5, 5
    ty = cy + r * math.sqrt(5)
    tl, al, tr, ar = alfinete(cx, cy, r, ty)
    contorno = caminho(arco(cx, cy, r, al, ar + 360 if ar < al else ar), (12, ty))
    corpo = Polygon(contorno).buffer(1.5, join_style='round', quad_segs=Q)
    if not cheio:
        g = tinta(corpo.difference(Polygon(contorno).buffer(-1.5, join_style='mitre')))
        return U([gasta(g, (17.6, 5.6, 60)), Point(cx, cy).buffer(1.5, quad_segs=Q)])
    return gasta(tinta(corpo).difference(Point(cx, cy).buffer(2, quad_segs=Q)), (17.6, 5.6, 60))

def carimbo_pessoa(cheio=False):
    if not cheio:
        torso = tubo(arco(12, 21.5, 7, 180, 360), W3)
        cab = Point(12, 6.5).buffer(4.5, quad_segs=Q).difference(Point(12, 6.5).buffer(1.5, quad_segs=Q))
        return gasta(tinta(U([torso, cab])), (16.4, 4.2, 55))
    corpo = tinta(Polygon(arco(12, 21.5, 8.5, 180, 360)).buffer(0)).intersection(box(0, 0, 24, 21.5))
    cab = Point(12, 6.5).buffer(4.5, quad_segs=Q)
    return gasta(U([corpo, cab]), (16.4, 4.2, 55))

for nome, f in [('link-externo', carimbo_link), ('seta', carimbo_seta), ('local', carimbo_local), ('pessoa', carimbo_pessoa)]:
    grava('carimbo', nome + '-traco', f())
    grava('carimbo', nome + '-cheio', f(True))

# ---------- ideia 4: carimbo de luz negra (meio-termo entre neon e carimbo) ----------
# O carimbo de tinta UV no pulso, que acende na luz negra da pista. Do neon vem o tubo: ponta redonda,
# curva no lugar do canto. Do carimbo vem o peso e a tinta: traço de 2,5 (entre o 2 do neon e o 3 do
# carimbo), peças que se encontram e se enchem no encontro, e o cheio como forma natural. O único vão
# é o que a logo manda (a haste prolongada no link, a abertura do @ no alfinete) e o que separa
# cabeça e corpo. Bordas de fora nas linhas da grade (3 e 21 no quadrado, 2 no alto do círculo).
W4 = 2.5

def luz_link(cheio=False):
    quad = linha(quadrado_aberto(4.25, 3.75, 10))
    diag = linha([(-10, 34), (34, -10)])                       # a haste prolongada (x + y = 24)
    sq = corta_tubo(quad, diag, 2, W4)
    cabeca = tubo([(15, 4.25), (19.75, 4.25), (19.75, 9)], W4, ponta='redondo', canto='redondo')
    haste = tubo([(10.5, 13.5), (19.75, 4.25)], W4, ponta='redondo')  # encontra a cabeça e a tinta enche o canto
    if not cheio:
        return U([sq, cabeca, haste])
    placa = arredonda(quadrado_arredondado(3, 3, 21, 21, 5).intersection(meio_plano(5.25)), 1)
    placa = placa.difference(tubo([(10.5, 13.5), (30, -6)], W4, ponta='redondo'))
    return U([placa, cabeca])

def luz_seta(cheio=False):
    if not cheio:
        return U([tubo([(12, 5), (19, 12), (12, 19)], W4, ponta='redondo', canto='redondo'), tubo([(4, 12), (19, 12)], W4, ponta='redondo')])
    tri = Polygon([(11, 5), (19, 12), (11, 19)]).buffer(W4 / 2, join_style='round', quad_segs=Q)
    return U([tri, tubo([(4, 12), (12, 12)], W4, ponta='redondo')])

def luz_local(cheio=False):
    cx, cy, r = 12, 8.5, 5.25
    ty = cy + r * math.sqrt(5)                                 # pernas na inclinação 2 para 1, a do A do @
    tl, al, tr, ar = alfinete(cx, cy, r, ty)
    contorno = caminho(arco(cx, cy, r, al, ar + 360 if ar < al else ar), (12, ty), tl)
    ponto = Point(cx, cy).buffer(1.75, quad_segs=Q)
    if not cheio:
        eixo = linha(contorno)
        t = eixo.difference(Point(tl).buffer(2.25, quad_segs=Q)).buffer(W4 / 2, cap_style='round', join_style='round', quad_segs=Q)
        return U([t, ponto])
    return Polygon(contorno).buffer(W4 / 2, join_style='round', quad_segs=Q).difference(Point(cx, cy).buffer(2, quad_segs=Q))

def luz_pessoa(cheio=False):
    if not cheio:
        torso = tubo(arco(12, 21, 6.75, 180, 360), W4, ponta='redondo')
        cab = Point(12, 6.5).buffer(3 + W4 / 2, quad_segs=Q).difference(Point(12, 6.5).buffer(3 - W4 / 2, quad_segs=Q))
        return U([torso, cab])
    corpo = arredonda(Polygon(arco(12, 21, 8, 180, 360)).buffer(0), 1)
    return U([corpo, Point(12, 6.5).buffer(4.25, quad_segs=Q)])

for nome, f in [('link-externo', luz_link), ('seta', luz_seta), ('local', luz_local), ('pessoa', luz_pessoa)]:
    grava('luz-negra', nome + '-traco', f())
    grava('luz-negra', nome + '-cheio', f(True))

# ---------- ABS-17: ajustes da luz negra (seta com corte e anel recriado) ----------
# Exemplo do Gui em notas/briefs/icones-exemplo-seta.png (grade de 1 = 10,74 px; medido pela seta de
# referência, que é a seta da luz negra). Regra: o braço de baixo da cabeça fica inteiro e passa da
# ponta; uma faixa de vão, paralela a ele, corta o braço de cima e o fim da haste. O corte sobe para a
# direita (/), como a barra do @ e a haste do link.
from shapely import affinity

def faixa_45(c0, c1):
    """Faixa entre as retas x + y = c0 e x + y = c1 (paralelas ao braço que sobe para a direita)."""
    return Polygon([(c0 + 60, -60), (c1 + 60, -60), (c1 - 60, 60), (c0 - 60, 60)])

def lado_xy(c, abaixo=True):
    """Semiplano x + y >= c (abaixo=True, o lado do braço inteiro) ou x + y <= c."""
    return Polygon([(c + 80, -80), (c - 80, 80), (200, 200)]) if abaixo else Polygon([(c + 80, -80), (c - 80, 80), (-200, -200)])

def fecha(geom, r):
    """Fecha vãos menores que 2r (dilata e encolhe)."""
    return geom.buffer(r, quad_segs=Q, join_style='round').buffer(-r, quad_segs=Q, join_style='round')

def seta_cortada(w, vao, ponta=(19, 12), braco=7, inicio=4, fecha_v=True):
    """Seta para a direita com o corte do Gui. w = traço; vao = largura da faixa; o braço de baixo
    (x + y constante) fica inteiro. Devolve a geometria e as medidas para o relatório."""
    px, py = ponta
    cima, baixo = (px - braco, py - braco), (px - braco, py + braco)
    cabeca = tubo([cima, ponta, baixo], w, ponta='redondo', canto='redondo')
    haste = tubo([(inicio, py), ponta], w, ponta='redondo')
    seta = U([cabeca, haste])
    borda = px + py - w / 2 * math.sqrt(2)                      # borda de cima do braço inteiro
    corte = borda - vao * math.sqrt(2)
    inteiro = seta.intersection(lado_xy(borda, True))
    resto = seta.intersection(lado_xy(corte, False))
    if fecha_v:
        # O V entre a haste e o braço de cima afina até 0,7 no corte (no exemplo também). Abaixo de 2
        # o vão some em 16 px, então o fundo do V fecha com raio 1 e as duas viram uma peça só.
        resto = fecha(resto, 1).intersection(lado_xy(corte, False))
    return U([inteiro, resto])

def gira(geom, quarto):
    """Gira em torno do centro (12,12), em quartos de volta no sentido do relógio."""
    return affinity.rotate(geom, 90 * quarto, origin=(12, 12)) if quarto else geom

def espelha_barra(geom):
    """Espelha na diagonal / que passa pelo centro: (x, y) -> (24 - y, 24 - x)."""
    return affinity.affine_transform(geom, [0, -1, -1, 0, 24, 24])

AJ = 'luz-negra-ajustes'
W4C = 4.5   # traço do cheio da seta: o exemplo do Gui mede 4,2 a 4,5

# Calibragem: o conceito de cima do exemplo, com as medidas do PNG na grade.
# Traço: esqueleto da seta da luz negra, corte em x + y = 26 (vão de 2,3), V aberto como no exemplo.
grava('calibragem', 'seta-traco', seta_cortada(W4, (29.23 - 26) / math.sqrt(2), fecha_v=False))
# Cheio: no exemplo, ponta em (20, 11), braços até (13, 4) e (13, 18), haste de 5 a 20, traço 4,4 e
# vão de 2,3, com a haste e o braço de cima numa peça só.
def calib_cheio():
    w = 4.5
    cab = tubo([(13, 4), (20, 11), (13, 18)], w, ponta='redondo', canto='redondo')
    seta = U([cab, tubo([(5, 11), (20, 11)], w, ponta='redondo')])
    borda = 31 - w / 2 * math.sqrt(2); corte = borda - 2.3 * math.sqrt(2)
    return U([seta.intersection(lado_xy(borda)), seta.intersection(lado_xy(corte, False))]).intersection(box(0, 0, 24, 24))
grava('calibragem', 'seta-cheio', calib_cheio())

# A seta nova: vão de 2,5 (igual ao traço; o exemplo mede 2,3, e vão na diagonal lê mais fino).
VAO = 2.5
direita_t = seta_cortada(W4, VAO)
direita_c = seta_cortada(W4C, VAO, inicio=4.25)
# Cima, baixo e esquerda: o corte continua subindo para a direita (/). Em cada uma, o braço inteiro é o
# que está nessa direção: cima = o braço da esquerda; esquerda = o de cima; baixo = o da direita.
# Cima é a direita espelhada na diagonal /; esquerda é a direita girada meia volta; baixo, a cima girada.
setas = {
    'seta-direita': (direita_t, direita_c),
    'seta-cima': (espelha_barra(direita_t), espelha_barra(direita_c)),
    'seta-esquerda': (gira(direita_t, 2), gira(direita_c, 2)),
    'seta-baixo': (gira(espelha_barra(direita_t), 2), gira(espelha_barra(direita_c), 2)),
}

def seta_diagonal(w, vao, inicio=5.5):
    """Seta para cima e para a direita. Nenhum braço sobe para a direita (são um deitado e um em pé):
    é a seta da direita girada 45° para trás, e o braço inteiro passa a ser o em pé. O vão fica em pé,
    paralelo a ele, e corta o braço deitado e a haste."""
    px, py = 18.5, 5.5
    cabeca = tubo([(10.5, py), (px, py), (px, 13.5)], w, ponta='redondo', canto='redondo')
    haste = tubo([(inicio, 24 - inicio), (px, py)], w, ponta='redondo')
    seta = U([cabeca, haste])
    borda = px - w / 2
    corte = borda - vao
    inteiro = seta.intersection(box(borda, -10, 40, 40))
    resto = fecha(seta.intersection(box(-10, -10, corte, 40)), 1).intersection(box(-10, -10, corte, 40))
    return U([inteiro, resto])
setas['seta-diagonal-girada'] = (seta_diagonal(W4, VAO), seta_diagonal(W4C, VAO, inicio=5.75))  # alternativa descartada: lê como 7 e barra

for nome, (t, c) in setas.items():
    grava(AJ, nome + '-traco', t)
    grava(AJ, nome + '-cheio', c)

def seta_diagonal_b(w, vao, inicio=5.5):
    """Alternativa da diagonal: o corte continua a subir para a direita (/). A haste fica inteira e
    passa da ponta, e o vão, paralelo a ela, corta o braço em pé."""
    px, py = 18.5, 5.5
    seta = U([tubo([(10.5, py), (px, py), (px, 13.5)], w, ponta='redondo', canto='redondo'), tubo([(inicio, 24 - inicio), (px, py)], w, ponta='redondo')])
    borda = 24 + w / 2 * math.sqrt(2)
    corte = borda + vao * math.sqrt(2)
    return U([seta.intersection(lado_xy(borda, False)), seta.intersection(lado_xy(corte, True))])
grava(AJ, 'seta-diagonal-traco', seta_diagonal_b(W4, VAO))
grava(AJ, 'seta-diagonal-cheio', seta_diagonal_b(W4C, VAO, inicio=5.75))

# ---------- ABS-17: anel do botão, recriado ----------
# Tela de 40 (como o anel atual), anel e seta com o mesmo traço de 2,5 e a seta nova no tamanho dela
# (a seta da tela de 24, deslocada em 8). O anel do @ se abre onde entra o A: o terminal da esquerda é
# cortado na horizontal, na linha de base do A, e o outro encontra a perna do A, que sobe para a
# direita. Aqui a seta faz o papel do A: uma ponta do anel é cortada na linha da haste (horizontal) e a
# outra na linha do braço inteiro (/). As faces do corte são retas, como as pontas cortadas da seta.
def grava40(ideia, nome, geom):
    os.makedirs(os.path.join(SAI, ideia), exist_ok=True)
    assert geom.difference(box(0, 0, 40, 40)).area < 1e-6, f'{ideia}/{nome} sai da tela de 40'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="{d_de(geom)}"/></svg>\n'
    open(os.path.join(SAI, ideia, nome + '.svg'), 'w').write(svg)

RA = 17.75   # raio do eixo do anel: borda de fora em 19, de dentro em 16,5

def anel_aberto(fica):
    """Anel de traço W4 em (20, 20), menos o que estiver fora de 'fica' (o lado de fora da abertura)."""
    anel = Point(20, 20).buffer(RA + W4 / 2, quad_segs=Q * 2).difference(Point(20, 20).buffer(RA - W4 / 2, quad_segs=Q * 2))
    return anel.difference(fica)

def abertura(face_h, face_d, lado_h='baixo'):
    """Região tirada do anel: abaixo da face horizontal y = face_h (ou acima) e à esquerda da face
    diagonal x + y = face_d, só do lado esquerdo do centro."""
    h = box(-10, face_h, 20, 50) if lado_h == 'baixo' else box(-10, -10, 20, face_h)
    return h.intersection(lado_xy(face_d, False))

def anel_seta():
    seta = affinity.translate(direita_t, 8, 8)
    # haste em y = 20 (borda de baixo em 21,25); braço inteiro em x + y = 47 (borda de fora em 48,77)
    return U([anel_aberto(abertura(20 + W4 / 2, 47 + W4 / 2 * math.sqrt(2))), seta])

def anel_externo():
    seta = affinity.translate(seta_diagonal_b(W4, VAO), 8, 8)
    # Mesma abertura do anel da seta: a face horizontal fica na linha de baixo do braço deitado e a
    # diagonal na linha de baixo da haste (as duas linhas da seta que saem para a esquerda e para baixo).
    return U([anel_aberto(abertura(13.5 + W4 / 2, 40 + W4 / 2 * math.sqrt(2))), seta])

grava40(AJ, 'anel-seta', anel_seta())
grava40(AJ, 'anel-externo', anel_externo())

# Só o aro, para o botão de amostra da prévia, que anima o aro e a seta separados (como o Botao.astro).
grava40(AJ, 'aro-seta', anel_aberto(abertura(20 + W4 / 2, 47 + W4 / 2 * math.sqrt(2))))
grava40(AJ, 'aro-externo', anel_aberto(abertura(13.5 + W4 / 2, 40 + W4 / 2 * math.sqrt(2))))
