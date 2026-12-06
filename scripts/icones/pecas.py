# Peças comuns dos geradores de ícones: familia.py (a família) e anel.py (o anel dos botões).
# Tudo aqui só define funções: nada é gravado ao importar.
import math, os
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union

AQUI = os.path.dirname(os.path.abspath(__file__))
SAI = os.path.join(AQUI, '..', '..', 'public', 'marca')
Q = 24  # segmentos por quarto de círculo

# ---------- peças ----------
def faixa(p0, p1, w, ate=60):
    """Faixa de largura w sobre a reta que passa por p0 e p1 (prolongada)."""
    (x0, y0), (x1, y1) = p0, p1
    d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return LineString([(x0 - ux * ate, y0 - uy * ate), (x1 + ux * ate, y1 + uy * ate)]).buffer(w / 2, cap_style='flat')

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

def lado_xy(c, abaixo=True):
    """Semiplano x + y >= c (abaixo=True, o lado do braço inteiro) ou x + y <= c."""
    return Polygon([(c + 80, -80), (c - 80, 80), (200, 200)]) if abaixo else Polygon([(c + 80, -80), (c - 80, 80), (-200, -200)])

# ---------- anel dos botões ----------
W4 = 2.0    # traço do aro (anel.py): o mesmo da família Arroba
