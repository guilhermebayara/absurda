# Peças comuns dos geradores de ícones: familia.py (a família) e anel.py (o anel dos botões).
# Tudo aqui só define funções: nada é gravado ao importar.
import math, os
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union
from shapely import set_precision

AQUI = os.path.dirname(os.path.abspath(__file__))
SAI = os.path.join(AQUI, '..', '..', 'public', 'marca')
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
# Saída compacta (ABS-19, leveza). O contorno sai da geometria densa: cada trecho cujos pontos caem num
# mesmo círculo (pontas redondas, cantos, aros) vira um arco do SVG (comando a), e o resto vira reta
# (l, h, v), em coordenadas relativas com duas casas. Tolerância de 0,02 da unidade da grade: 0,04 px
# num ícone de 48 px, invisível. Sem isso, um botão do site levava 13 KB de SVG; com retas só, 1,5 KB.
TOL = 0.0005    # só tira pontos repetidos antes de procurar os arcos
TOL_ARCO = 0.02  # distância máxima de cada ponto ao círculo do arco
TOL_RETA = 0.03  # simplificação dos trechos que não são arco
R_MAX = 25       # raio maior que isso é reta

def num(v):
    t = ('%.2f' % v).rstrip('0').rstrip('.')
    if t in ('-0', ''): t = '0'
    return t.replace('0.', '.', 1) if t.startswith('0.') else (t.replace('-0.', '-.', 1) if t.startswith('-0.') else t)

def serializa(tokens):
    """Tokens (letras de comando e números) colados como no SVG: entre dois números só entra espaço
    quando o sinal de menos ou o ponto não bastam para separar."""
    out, antes = '', None
    for tk in tokens:
        if tk.isalpha():
            out += tk; antes = None; continue
        if antes is not None and not (tk.startswith('-') or (tk.startswith('.') and '.' in antes)):
            out += ' '
        out += tk; antes = tk
    return out

def _circulo(a, b, c):
    (ax, ay), (bx, by), (cx, cy) = a, b, c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-9: return None
    ux = ((ax*ax + ay*ay) * (by - cy) + (bx*bx + by*by) * (cy - ay) + (cx*cx + cy*cy) * (ay - by)) / d
    uy = ((ax*ax + ay*ay) * (cx - bx) + (bx*bx + by*by) * (ax - cx) + (cx*cx + cy*cy) * (bx - ax)) / d
    return ux, uy, math.hypot(ax - ux, ay - uy)

def _arco(pts, i, j):
    """Se os pontos de i a j cabem num arco, devolve (raio, grande, sentido); senão, None."""
    c = _circulo(pts[i], pts[(i + j) // 2], pts[j])
    if not c: return None
    ux, uy, r = c
    if r > R_MAX: return None
    total, sinal, passos = 0.0, 0, []
    for k in range(i, j + 1):
        if abs(math.hypot(pts[k][0] - ux, pts[k][1] - uy) - r) > TOL_ARCO: return None
        if k > i:
            a0 = math.atan2(pts[k-1][1] - uy, pts[k-1][0] - ux)
            a1 = math.atan2(pts[k][1] - uy, pts[k][0] - ux)
            da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
            s = 1 if da > 0 else -1
            if sinal and s != sinal: return None
            sinal = s; total += da; passos.append(abs(da))
    # Uma curva da geometria vem em passos pequenos e iguais (11,25 graus no buffer); uma reta que
    # por acaso liga dois pontos do círculo vira um passo grande e diferente, e fica reta.
    if max(passos) > math.radians(16) or max(passos) > 2.5 * min(passos): return None
    if abs(total) > math.radians(300): return None
    return r, 1 if abs(total) > math.pi else 0, 1 if total > 0 else 0

def d_de(geom):
    geom = geom.buffer(0).simplify(TOL, preserve_topology=True)
    polys = [geom] if geom.geom_type == 'Polygon' else [g for g in getattr(geom, 'geoms', []) if g.geom_type == 'Polygon']
    tokens = []
    def anel(coords):
        pts = list(coords)[:-1]
        n = len(pts)
        # Começa no fim do segmento mais longo, para não partir um arco ao meio.
        k = max(range(n), key=lambda q: math.dist(pts[q], pts[(q + 1) % n]))
        pts = pts[k + 1:] + pts[:k + 1]
        pts.append(pts[0])
        # Primeiro os arcos; os trechos entre eles viram retas, simplificadas com TOL_RETA.
        plano, i, reta = [], 0, [0]
        while i < n:
            melhor, j = None, i + 3
            while j <= n:
                a = _arco(pts, i, j)
                if not a: break
                melhor = (j, a); j += 1
            if melhor:
                if len(reta) > 1: plano.append(('l', reta))
                plano.append(('a', i, melhor[0], melhor[1])); i = melhor[0]; reta = [i]
            else:
                i += 1; reta.append(i)
        if len(reta) > 1: plano.append(('l', reta))
        ints = [(round(x * 100), round(y * 100)) for x, y in pts]
        tokens.extend(['M', num(ints[0][0] / 100), num(ints[0][1] / 100)])
        ultimo = 'M'
        def poe(cmd, ns):
            nonlocal ultimo
            if cmd != ultimo: tokens.append(cmd)   # comando repetido fica implícito
            tokens.extend(ns); ultimo = cmd
        for passo in plano:
            if passo[0] == 'a':
                _, i, j, (r, grande, sentido) = passo
                poe('a', [num(r), num(r), '0', str(grande), str(sentido), num((ints[j][0] - ints[i][0]) / 100), num((ints[j][1] - ints[i][1]) / 100)])
                continue
            idx = passo[1]
            linha = LineString([pts[q] for q in idx]).simplify(TOL_RETA, preserve_topology=False)
            fica = [(round(x * 100), round(y * 100)) for x, y in linha.coords]
            fica[0], fica[-1] = ints[idx[0]], ints[idx[-1]]
            for (px, py), (x, y) in zip(fica, fica[1:]):
                dx, dy = x - px, y - py
                if dx == 0 and dy == 0: continue
                if idx[-1] == n and (x, y) == ints[n] and plano[-1] is passo: continue   # o z fecha
                if dy == 0: poe('h', [num(dx / 100)])
                elif dx == 0: poe('v', [num(dy / 100)])
                else: poe('l', [num(dx / 100), num(dy / 100)])
        tokens.append('z')
    for p in polys:
        if p.is_empty: continue
        anel(p.exterior.coords)
        for i in p.interiors: anel(i.coords)
    return serializa(tokens)

def grava(ideia, nome, geom, nota=''):
    os.makedirs(os.path.join(SAI, ideia), exist_ok=True)
    fora = geom.difference(box(0, 0, 24, 24))
    assert fora.area < 1e-6, f'{ideia}/{nome} sai da tela de 24'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="{d_de(geom)}"/></svg>\n'
    open(os.path.join(SAI, ideia, nome + '.svg'), 'w').write(svg)
    return geom

U = unary_union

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

def gira(geom, quarto):
    """Gira em torno do centro (12,12), em quartos de volta no sentido do relógio."""
    return affinity.rotate(geom, 90 * quarto, origin=(12, 12)) if quarto else geom

def espelha_barra(geom):
    """Espelha na diagonal / que passa pelo centro: (x, y) -> (24 - y, 24 - x)."""
    return affinity.affine_transform(geom, [0, -1, -1, 0, 24, 24])

# ---------- luz negra (ABS-16 e ABS-17) ----------
W4 = 2.5    # traço da luz negra
W4C = 4.5   # traço do cheio das peças só de linha (seta)
VAO = 2.5   # vão do corte, igual ao traço

def meio_plano(k):
    """Pontos com x - y <= k (o lado de baixo, à esquerda, de uma reta a 45°)."""
    return Polygon([(-60, -60 - k), (60, 60 - k), (-60, 60)])

def quadrado_aberto(i, r, a, w=2, ponta='reto', canto='vivo'):
    """Quadrado com eixo de i a 24-i, raio r, aberto no canto de cima à direita: o lado de cima termina
    em x=a e o da direita começa em y=24-a."""
    j = 24 - i
    pts = caminho((a, i), (i + r, i) if r else (i, i), arco(i + r, i + r, r, 270, 180) if r else [], (i, j - r) if r else (i, j),
                  arco(i + r, j - r, r, 180, 90) if r else [], (j - r, j) if r else (j, j), arco(j - r, j - r, r, 90, 0) if r else [], (j, 24 - a))
    return pts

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

def alfinete(cx, cy, r, ty):
    tl, al = tangente_do_alfinete(cx, cy, r, 12, ty, -1)
    tr, ar = tangente_do_alfinete(cx, cy, r, 12, ty, 1)
    return tl, al, tr, ar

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

def seta_diagonal_b(w, vao, inicio=5.5):
    """Alternativa da diagonal: o corte continua a subir para a direita (/). A haste fica inteira e
    passa da ponta, e o vão, paralelo a ela, corta o braço em pé."""
    px, py = 18.5, 5.5
    seta = U([tubo([(10.5, py), (px, py), (px, 13.5)], w, ponta='redondo', canto='redondo'), tubo([(inicio, 24 - inicio), (px, py)], w, ponta='redondo')])
    borda = 24 + w / 2 * math.sqrt(2)
    corte = borda + vao * math.sqrt(2)
    return U([seta.intersection(lado_xy(borda, False)), seta.intersection(lado_xy(corte, True))])
