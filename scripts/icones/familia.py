# A família de ícones da @bsurda, a Arroba (desenhada no chat 14, aprovada pelo Gui grupo por grupo em
# 5/12/2026, GUI-216; construída na ABS-19 e trocada na ABS-30): 62 ícones, cada um em traço e cheio
# (as cinco redes têm uma versão só, a oficial da marca). Regras em CLAUDE.md, "Ícones".
# Rodar da raiz: python3 -B scripts/icones/familia.py
# Precisa de shapely, cairosvg e pillow (pip install shapely cairosvg pillow). Grava os SVGs em
# public/marca/icones/ e o manifesto (manifesto.json, com versão e hash de cada arquivo) ao lado.
# Mudou um desenho? Suba VERSAO e rode de novo: o confere:icones falha se o manifesto não bater.
#
# Regras da Arroba (fechadas pelo Gui em 5/12):
# - traço único de 2, ponta sempre reta, vão de 2 entre peças;
# - curva de compasso onde o desenho é redondo e nos cantos das caixas (raio 3,5 no eixo); quina viva
#   só no ângulo de A: pontas de seta, do lápis, do alfinete;
# - traço contínuo, com no máximo uma abertura por ícone, onde uma linha dele continua; os ângulos
#   saem do próprio ícone;
# - seta: a haste corre e dobra no braço de baixo, e o braço de cima para a um vão da quina; para cima
#   e para baixo são a seta para a direita girada;
# - cheio: forma fechada enche até a borda de fora do traço; o desenho de dentro vira vazado de 2; onde a
#   abertura passa pela forma, vira fenda com vão de 2 dos dois lados da linha; ponta de seta vira o A
#   cheio, com quina viva só na ponta; ícone só de linha fica igual ao traço (a pausa vira duas barras,
#   e o infinito de Séries fica igual). Na busca, o aro segue de traço e a lente enche por dentro, a um
#   vão dele. Na hora e no site, a abertura do aro vira entalhe na borda;
# - redes no desenho e na cor oficiais, fora do pacote;
# - versão: correção de desenho sobe o terceiro número, ícone novo o segundo, troca de nome ou
#   retirada o primeiro.
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import SAI, grava, faixa, U
from shapely.geometry import LineString, Point, Polygon, box, LinearRing
from shapely import affinity

PASTA = 'icones'
os.makedirs(os.path.join(SAI, PASTA), exist_ok=True)
# Começa da pasta vazia: ícone renomeado ou retirado não pode sobrar no download.
for velho in os.listdir(os.path.join(SAI, PASTA)):
    if velho.endswith('.svg') or velho == 'manifesto.json':
        os.remove(os.path.join(SAI, PASTA, velho))
FAMILIA = '@bsurda, Arroba'
VERSAO = '1.0.0'   # sobe a cada mudança de desenho (1.0.0: a família Arroba, ainda não publicada, 5/12/2026)
W, G = 2.0, 2.0    # traço e vão
H = W / 2
R = 3.5            # raio de canto das caixas, no eixo
QS = 32

# ---------- peças ----------
def L(pts, join='mitre'):
    """Linha de traço 2, ponta reta."""
    return LineString(pts).buffer(H, cap_style='flat', join_style=join, mitre_limit=8, quad_segs=QS)

def arco(cx, cy, r, a0, a1, n=None):
    """Pontos de um arco; ângulo em graus, 0 = direita, 90 = baixo (eixo y da tela)."""
    n = n or max(8, int(abs(a1 - a0) / 3))
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]

def anel(cx, cy, r):
    return Point(cx, cy).buffer(r + H, quad_segs=64).difference(Point(cx, cy).buffer(r - H, quad_segs=64))

def disco(cx, cy, r):
    return Point(cx, cy).buffer(r, quad_segs=64)

def _fillet(a, p, b, r):
    u1 = (a[0] - p[0], a[1] - p[1]); n1 = math.hypot(*u1); u1 = (u1[0] / n1, u1[1] / n1)
    u2 = (b[0] - p[0], b[1] - p[1]); n2 = math.hypot(*u2); u2 = (u2[0] / n2, u2[1] / n2)
    th = math.acos(max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1])))
    d = r / math.tan(th / 2)
    t1 = (p[0] + u1[0] * d, p[1] + u1[1] * d); t2 = (p[0] + u2[0] * d, p[1] + u2[1] * d)
    bi = (u1[0] + u2[0], u1[1] + u2[1]); nb = math.hypot(*bi); bi = (bi[0] / nb, bi[1] / nb)
    c = (p[0] + bi[0] * r / math.sin(th / 2), p[1] + bi[1] * r / math.sin(th / 2))
    a0 = math.degrees(math.atan2(t1[1] - c[1], t1[0] - c[0])); a1 = math.degrees(math.atan2(t2[1] - c[1], t2[0] - c[0]))
    da = (a1 - a0 + 180) % 360 - 180
    return arco(c[0], c[1], r, a0, a0 + da)

def eixo(pts, raios=R, fechado=False):
    """Eixo de um caminho. raios: número (todas as quinas) ou lista por vértice (0 = quina viva)."""
    n = len(pts)
    rs = raios if isinstance(raios, (list, tuple)) else [raios] * n
    out = []
    for i in range(n):
        if not fechado and (i == 0 or i == n - 1):
            out.append(pts[i]); continue
        a, p, b = pts[i - 1], pts[i], pts[(i + 1) % n]
        if rs[i] > 0: out += _fillet(a, p, b, rs[i])
        else: out.append(p)
    return out

def T(pts, raios=0, fechado=False):
    """Traço de 2 sobre o caminho (ponta reta; quina viva onde o raio é 0)."""
    e = eixo(pts, raios, fechado)
    if fechado:
        return LinearRing(e).buffer(H, join_style='mitre', mitre_limit=8, quad_segs=QS)
    return L(e)

def C(pts, raios=0):
    """Cheio: a forma fechada enche até a borda de fora do traço."""
    return Polygon(eixo(pts, raios, True)).buffer(H, join_style='mitre', mitre_limit=8, quad_segs=QS)

def caixa(x0, y0, x1, y1, r=R):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], r

def oco(geom, *linhas):
    """Linhas vazadas (só o traço, sem o vão): o desenho de dentro, em negativo."""
    for l in linhas:
        geom = geom.difference(l)
    return geom

def espelho_x(g): return affinity.scale(g, -1, 1, origin=(12, 12))
def gira(g, graus): return affinity.rotate(g, graus, origin=(12, 12))

def A(pts):
    """O A cheio da ponta de seta: quina viva na ponta, base chanfrada (não cresce para os lados)."""
    p = Polygon(pts)
    viva = p.buffer(H, join_style='mitre', mitre_limit=8)
    chanfro = p.buffer(H, join_style='mitre', mitre_limit=1.5)
    tip = pts[1]
    return U([chanfro, viva.intersection(Point(tip).buffer(3))])

def seta(cheio=False, x0=3.5, tip=(20, 12), b=7):
    """A haste corre e dobra no braço de baixo; o braço de cima para a um vão da quina."""
    tx, ty = tip
    cima, baixo = (tx - b, ty - b), (tx - b, ty + b)
    if cheio:
        # Cheio: a ponta vira o A cheio; a haste entra nele.
        return U([L([(x0, ty), (tx - b + 0.5, ty)]), A([cima, tip, baixo])])
    corrido = L([(x0, ty), tip, baixo])
    braco = L([cima, tip]).difference(corrido.buffer(G, join_style='mitre'))
    return U([corrido, braco])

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

def icone(grupo, id, nome, desenho, corte='', leitura='', nota='', busca=''):
    """Grava o traço e o cheio de um ícone (desenho(cheio) devolve a geometria) e o põe no manifesto."""
    for v, cheio in (('traco', False), ('cheio', True)):
        g = desenho(cheio).buffer(0).intersection(box(0, 0, 24, 24))
        m = vaos_entre_pecas(g)
        if m < 1.99:
            print(f'  ! {id}-{v}: vão entre peças de {m:.2f}')
        grava(PASTA, f'{id}-{v}', g)
    ICONES.append(dict(grupo=grupo, id=id, nome=nome, rede=False, versoes=['traco', 'cheio'], corte=corte, leitura=leitura, nota=nota, busca=busca))

# =====================================================================================
# 1. Navegação e ação
# =====================================================================================
GR = 'navegacao'

# Setas. A da direita é a base; a da esquerda é o espelho (a haste segue dobrando no braço de baixo);
# a de cima e a de baixo são a da direita girada.
icone(GR, 'seta-direita', 'Seta para a direita', lambda c: seta(c),
      corte='A haste corre e dobra no braço de baixo. O braço de cima para a um vão da quina. No cheio, a ponta vira o A cheio.',
      leitura='seta, avançar')
icone(GR, 'seta-esquerda', 'Seta para a esquerda', lambda c: espelho_x(seta(c)),
      corte='A seta para a direita espelhada: a haste segue dobrando no braço de baixo.',
      leitura='seta, voltar')
icone(GR, 'seta-cima', 'Seta para cima', lambda c: gira(seta(c), -90),
      corte='A seta para a direita girada para cima, com o mesmo corte.',
      leitura='seta para cima, subir')
icone(GR, 'seta-baixo', 'Seta para baixo', lambda c: espelho_x(gira(seta(c), 90)),
      corte='A seta para a direita girada para baixo, com o mesmo corte.',
      leitura='seta para baixo, descer')

def seta_diagonal(c):
    tip, ini = (19, 5), (4.5, 19.5)
    cima, baixo = (10, 5), (19, 14)
    if c:
        return U([L([ini, (15.5, 8.5)]), A([cima, tip, baixo])])
    corrido = L([ini, tip, baixo])
    return U([corrido, L([cima, tip]).difference(corrido.buffer(G, join_style='mitre'))])
icone(GR, 'seta-diagonal', 'Seta na diagonal', seta_diagonal,
      corte='A haste sobe para a direita e dobra no braço em pé. O braço deitado para a um vão da quina.',
      leitura='seta para fora, abrir')

def link(c):
    pts, r = caixa(3.5, 7.5, 16.5, 20.5)
    tip = (20.5, 3.5); cima, baixo = (14, 3.5), (20.5, 10)
    d = math.sqrt(0.5)
    if c:
        # Cheio: a caixa enche e a haste abre nela uma fenda do meio até o canto, com vão de 2.
        fenda = LineString([(9 - d * G, 15 + d * G), (30, -6)]).buffer(H + G, cap_style='flat')
        ponta = A([cima, tip, baixo])
        return U([C(pts, r).difference(fenda).difference(ponta.buffer(G, join_style='mitre')), L([(9, 15), (17.5, 6.5)]), ponta])
    quadro = T(pts, r, True).difference(faixa((9, 15), (21, 3), W + 2 * G))
    corrido = L([(9, 15), tip, baixo])
    return U([quadro, corrido, L([cima, tip]).difference(corrido.buffer(G, join_style='mitre'))])
icone(GR, 'link-externo', 'Link externo', link,
      corte='A haste, prolongada, abre o canto da caixa com vão de 2 dos dois lados. O braço de cima da ponta para a um vão da quina. No cheio, a abertura vira fenda.',
      leitura='abrir fora, link')

icone(GR, 'mais', 'Mais', lambda c: U([L([(4, 12), (20, 12)]), L([(12, 4), (12, 20)])]),
      corte='Sem abertura: as duas linhas se cruzam inteiras.', leitura='mais, adicionar')
icone(GR, 'menos', 'Menos', lambda c: L([(4, 12), (20, 12)]),
      corte='Uma linha só, sem abertura.', leitura='menos, recolher')
icone(GR, 'fechar', 'Fechar', lambda c: U([L([(5.5, 5.5), (18.5, 18.5)]), L([(18.5, 5.5), (5.5, 18.5)])]),
      corte='Sem abertura: as duas diagonais se cruzam inteiras.', leitura='fechar, x')
icone(GR, 'menu', 'Menu', lambda c: U([L([(4, y), (20, y)]) for y in (6, 12, 18)]),
      corte='Linhas paralelas do mesmo comprimento, sem abertura.', leitura='menu')

def busca(c):
    cx = cy = 10; r = 7
    d = math.sqrt(0.5); fim = (20.5, 20.5)
    pts = [fim, (cx + d * r, cy + d * r)] + arco(cx, cy, r, 45, 45 - 318)[1:]
    if c:
        # Cheio: o aro segue de traço e a lente enche por dentro, a um vão dele.
        return U([L(pts), disco(cx, cy, r - H - G)])
    return L(pts)
icone(GR, 'busca', 'Busca', busca,
      corte='Um traço só: sai do cabo e dá a volta no vidro, deixando a abertura ao lado do cabo. No cheio, a lente enche por dentro, a um vão do aro.',
      leitura='busca, lupa')

def filtro(c):
    pts = [(10, 18), (10, 12.5), (3.5, 5), (20.5, 5), (14, 12.5), (14, 20.5)]
    return C(pts) if c else T(pts, 0)
icone(GR, 'filtro', 'Filtro', filtro,
      corte='Sem abertura: o funil é um contorno só, de quinas vivas. No cheio, enche até a borda de fora.',
      leitura='filtro, funil')

def ordenar(c):
    def s(x, tip_y, dire, lado):
        # dire: -1 sobe, 1 desce; lado: braço onde a haste dobra (-1 esquerda, 1 direita)
        b = 4.5
        tip = (x, tip_y); inicio = (x, tip_y - dire * 16)
        dobra = (x + lado * b, tip_y - dire * b); outro = (x - lado * b, tip_y - dire * b)
        if c:
            return U([L([inicio, (x, tip_y - dire * (b - 0.5))]), A([dobra, tip, outro])])
        corrido = L([inicio, tip, dobra])
        return U([corrido, L([outro, tip]).difference(corrido.buffer(G, join_style='mitre'))])
    return U([s(7, 4, -1, -1), s(17, 20, 1, 1)])
icone(GR, 'ordenar', 'Ordenar', ordenar,
      corte='Cada seta tem o corte da seta: a haste dobra num braço e o outro para a um vão da quina. No cheio, as pontas viram o A cheio.',
      leitura='ordenar, subir e descer')

def editar(c):
    u = (-1 / math.sqrt(2), 1 / math.sqrt(2)); n = (1 / math.sqrt(2), 1 / math.sqrt(2))
    t0 = (18.25, 5.75); ponta = (4.5, 19.5); h = 2.5
    Lg = math.hypot(ponta[0] - t0[0], ponta[1] - t0[1])
    def at(t, s): return (t0[0] + u[0] * t + n[0] * s, t0[1] + u[1] * t + n[1] * s)
    fim = Lg - 4.5
    a1, b1, a2, b2 = at(0, h), at(0, -h), at(fim, h), at(fim, -h)
    cinta = L([at(3.5, h), at(3.5, -h)])
    if c:
        return oco(C([a1, b1, b2, ponta, a2]), cinta)
    return U([L([a2, a1, b1, b2, ponta, a2]), cinta])
icone(GR, 'editar', 'Editar', editar,
      corte='Um traço contorna o corpo e a ponta, com quina viva na ponta do lápis. A cinta da borracha cruza o corpo e, no cheio, vira vazado.',
      leitura='editar, lápis')

def apagar(c):
    tampa = T([(3.5, 6.5), (9, 6.5), (9, 3), (15, 3), (15, 6.5), (20.5, 6.5)], 0)
    corpo = [(5.5, 10), (6.5, 20.5), (17.5, 20.5), (18.5, 10)]
    riscos = [L([(10, 12.5), (10, 15)]), L([(14, 12.5), (14, 15)])]
    if c:
        return U([tampa, oco(C(corpo, [0, R, R, 0]).intersection(box(0, 9.5, 24, 24)), *riscos)])
    return U([tampa, T(corpo, [0, R, R, 0])] + riscos)
icone(GR, 'apagar', 'Apagar', apagar,
      corte='A tampa fica inteira e o corpo abre embaixo dela, num traço que desce, faz os cantos de baixo e sobe. No cheio, os riscos de dentro ficam vazados.',
      leitura='apagar, lixeira')

def copiar(c):
    fp, r = caixa(9, 9, 20.5, 20.5)
    tp, _ = caixa(3.5, 3.5, 15, 15)
    frente = C(fp, r) if c else T(fp, r, True)
    tras = T(tp, r, True).difference(C(fp, r).buffer(G, join_style='mitre'))
    return U([frente, tras])
icone(GR, 'copiar', 'Copiar', copiar,
      corte='A folha de trás para a um vão da folha da frente. No cheio, a da frente enche.',
      leitura='copiar')

def baixar(c):
    bandeja = T([(3.5, 14), (3.5, 20.5), (20.5, 20.5), (20.5, 14)], [0, R, R, 0])
    x, tip = 12, 14.5; b = 5.5
    if c:
        return U([bandeja, L([(x, 3), (x, tip - b + 0.5)]), A([(x - b, tip - b), (x, tip), (x + b, tip - b)])])
    corrido = L([(x, 3), (x, tip), (x - b, tip - b)])
    return U([bandeja, corrido, L([(x + b, tip - b), (x, tip)]).difference(corrido.buffer(G, join_style='mitre'))])
icone(GR, 'baixar', 'Baixar', baixar,
      corte='A haste desce e dobra num braço da seta; o outro braço para a um vão da quina. A bandeja fica aberta no alto, de ponta reta.',
      leitura='baixar, download')

def compartilhar(c):
    cx = [(9, 11), (4.5, 11), (4.5, 20.5), (19.5, 20.5), (19.5, 11), (15, 11)]
    x, tip, b = 12, 2.5, 4.5
    if c:
        massa = C(cx[1:5], R).difference(box(9, 0, 15, 18))
        return U([massa, L([(x, 16), (x, tip + b - 0.5)]), A([(x - b, tip + b), (x, tip), (x + b, tip + b)])])
    corrido = L([(x, 16), (x, tip), (x + b, tip + b)])
    return U([T(cx, [0, R, R, R, R, 0]), corrido, L([(x - b, tip + b), (x, tip)]).difference(corrido.buffer(G, join_style='mitre'))])
icone(GR, 'compartilhar', 'Compartilhar', compartilhar,
      corte='A caixa abre no alto para a haste sair. A seta dobra num braço e o outro para a um vão da quina.',
      leitura='compartilhar, enviar')

icone(GR, 'confirmar', 'Confirmar', lambda c: L([(3.5, 12.5), (9.5, 18.5), (20.5, 6.5)]),
      corte='Uma linha só, dobrada uma vez.', leitura='confirmar, ok')

def favorito(c):
    r = 4.25; cy = 8.75; tip = (12, 20)
    def lobo(cx): return Polygon(list(disco(cx, cy, r).exterior.coords) + [tip]).convex_hull
    forma = U([lobo(12 - r), lobo(12 + r)])
    if c:
        return forma.buffer(H, join_style='mitre', mitre_limit=2, quad_segs=QS)
    return LinearRing(forma.exterior.coords).buffer(H, join_style='mitre', mitre_limit=2, quad_segs=QS)
icone(GR, 'favorito', 'Favorito', favorito,
      corte='Dois lóbulos de compasso se juntam na ponta de baixo, num contorno fechado e sem abertura. No cheio, enche até a borda de fora.',
      leitura='favorito, curtir', busca='coracao salvar curtir')

def play(c):
    tri = [(7, 4.5), (19.5, 12), (7, 19.5)]
    return C(tri) if c else T(tri, 0, True)
icone(GR, 'play', 'Play', play,
      corte='Sem abertura: o triângulo é um contorno fechado. No cheio, enche até a borda de fora.',
      leitura='play, tocar', busca='tocar video set')

def pausa(c):
    if c:
        return U([box(6, 4.5, 10.5, 19.5), box(13.5, 4.5, 18, 19.5)])
    return U([L([(8, 5), (8, 19)]), L([(16, 5), (16, 19)])])
icone(GR, 'pausa', 'Pausa', pausa,
      corte='Duas linhas paralelas. No cheio, viram duas barras.',
      leitura='pausa', busca='parar')

def inicio(c):
    apice = (12, 3.5); k = 0.82   # inclinação do telhado
    esq = (4.5, 3.5 + 7.5 * k); dir_ = (20.5, 3.5 + 8.5 * k)
    corpo = [apice, esq, (4.5, 20.5), (19.5, 20.5), (19.5, 14.5)]
    if c:
        massa = C([apice, esq, (4.5, 20.5), (19.5, 20.5), (19.5, 3.5 + 7.5 * k)], [0, 0, R, R, 0])
        return oco(massa, L([(12, 20.6), (12, 15)]))
    linha = T(corpo, [0, 0, R, R, 0])
    beiral = L([apice, dir_])
    # a parede da direita para a um vão do beiral
    linha = linha.difference(beiral.buffer(G, cap_style='flat'))
    return U([linha, beiral])
icone(GR, 'inicio', 'Início', inicio,
      corte='O beiral corre inteiro até a direita e a parede da direita para a um vão dele. No cheio, a casa enche e a porta vira vazado.',
      leitura='início, casa', busca='home casa pagina inicial')

def ajustes(c):
    n, ri, ro = 6, 7, 9.75
    pts = []
    for k in range(n):
        a = 360 / n * k
        for da, rr in ((-19, ri), (-11, ro), (11, ro), (19, ri)):
            pts.append((12 + math.cos(math.radians(a + da)) * rr, 12 + math.sin(math.radians(a + da)) * rr))
    if c:
        return Polygon(pts).buffer(H, join_style='mitre', mitre_limit=8).difference(disco(12, 12, 3))
    return U([LinearRing(pts).buffer(H, join_style='mitre', mitre_limit=8), anel(12, 12, 2.75)])
icone(GR, 'ajustes', 'Ajustes', ajustes,
      corte='Um contorno fechado de seis dentes, com um aro dentro, a um vão dele. No cheio, enche e o miolo vira vazado.',
      leitura='ajustes, configurações', busca='engrenagem configuracoes preferencias')

def tema_claro(c):
    raios = U([L([(12 + math.cos(math.radians(a)) * 7.5, 12 + math.sin(math.radians(a)) * 7.5),
                  (12 + math.cos(math.radians(a)) * 10.5, 12 + math.sin(math.radians(a)) * 10.5)]) for a in range(0, 360, 45)])
    return U([disco(12, 12, 4.5) if c else anel(12, 12, 3.5), raios])
icone(GR, 'tema-claro', 'Tema claro', tema_claro,
      corte='Os raios ficam soltos em volta do aro, cada um a mais de um vão dele. No cheio, o aro vira disco.',
      leitura='sol, claro', busca='sol dia luz modo')

def tema_escuro(c):
    R1, c1 = 8.5, (12, 12)
    R2, c2 = 7, (17, 7.5)
    # pontos de encontro dos dois círculos
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]; d = math.hypot(dx, dy)
    a = (R1 ** 2 - R2 ** 2 + d ** 2) / (2 * d); h = math.sqrt(R1 ** 2 - a ** 2)
    mx, my = c1[0] + a * dx / d, c1[1] + a * dy / d
    p1 = (mx + h * dy / d, my - h * dx / d); p2 = (mx - h * dy / d, my + h * dx / d)
    def ang(c, p): return math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]))
    a1, a2 = ang(c1, p1), ang(c1, p2)
    fora = arco(*c1, R1, a2, a1 - 360 if a1 > a2 else a1)
    if abs(a2 - (a1 - 360 if a1 > a2 else a1)) < 180:
        fora = arco(*c1, R1, a2, a1 + 360 if a1 < a2 else a1)
    b1, b2 = ang(c2, fora[-1]), ang(c2, fora[0])
    dentro = arco(*c2, R2, b1, b2 if abs(b2 - b1) < 180 else (b2 + 360 if b2 < b1 else b2 - 360))
    pts = fora + dentro[1:-1]
    if c:
        return Polygon(pts).buffer(H, join_style='mitre', mitre_limit=8)
    return LinearRing(pts).buffer(H, join_style='mitre', mitre_limit=8)
icone(GR, 'tema-escuro', 'Tema escuro', tema_escuro,
      corte='A lua é um contorno fechado de duas curvas de compasso. No cheio, enche até a borda de fora.',
      leitura='lua, escuro', busca='lua noite modo')

def recolher(c):
    pts, r = caixa(3.5, 4.5, 20.5, 19.5)
    divisa = L([(9.5, 4.5), (9.5, 19.5)])
    if c:
        lado = C([(3.5, 4.5), (9.5, 4.5), (9.5, 19.5), (3.5, 19.5)], [R, 0, 0, R])
        return U([T(pts, r, True), lado, divisa])
    return U([T(pts, r, True), divisa])
icone(GR, 'recolher', 'Recolher', recolher,
      corte='A divisa separa o painel do resto da caixa. No cheio, o painel enche.',
      leitura='recolher, fechar painel', busca='menu lateral fechar painel')

def pasta(c):
    pts = [(3.5, 4.5), (9.5, 4.5), (11.5, 7.5), (20.5, 7.5), (20.5, 19.5), (3.5, 19.5)]
    rs = [R * 0.6, 0, 0, R, R, R]
    return C(pts, rs) if c else T(pts, rs, True)
icone(GR, 'pasta', 'Pasta', pasta,
      corte='A aba é um degrau no contorno fechado, sem abertura. No cheio, enche até a borda de fora.',
      leitura='pasta, arquivos', busca='drive arquivos documentos')

# =====================================================================================
# 2. Festa e evento
# =====================================================================================
GR = 'festa'

def data(c):
    pts, r = caixa(4, 6, 20, 20.5)
    abas = [L([(8.5, 3), (8.5, 9)]), L([(15.5, 3), (15.5, 9)])]
    cab = L([(4, 12), (20, 12)])
    if c:
        # Cheio: as abas param na borda de cima e a caixa enche, com o cabeçalho vazado.
        return U([oco(C(pts, r), cab), L([(8.5, 3), (8.5, 6)]), L([(15.5, 3), (15.5, 6)])])
    return U([T(pts, r, True), cab] + abas)
icone(GR, 'data', 'Data', data,
      corte='As abas atravessam a borda de cima da caixa. No cheio, elas param nessa borda e o cabeçalho vira vazado.',
      leitura='calendário, data')

def hora(c):
    a = math.radians(-120)   # o ponteiro nas 11
    mao = L([(12, 12), (12 + math.cos(a) * 5, 12 + math.sin(a) * 5)])
    b = math.radians(60)
    fenda = LineString([(12, 12), (12 + math.cos(b) * 12, 12 + math.sin(b) * 12)]).buffer(G / 2, cap_style='flat')
    if c:
        # Cheio: o disco enche com o ponteiro vazado; a abertura do aro fica como entalhe na borda.
        entalhe = fenda.difference(disco(12, 12, 6.5))
        return disco(12, 12, 8.5 + H).difference(mao).difference(entalhe).difference(disco(12, 12, H))
    return U([anel(12, 12, 8.5).difference(fenda), mao, disco(12, 12, H)])
icone(GR, 'hora', 'Hora', hora,
      corte='A abertura do aro continua o ponteiro, do outro lado do centro. No cheio, o disco enche, o ponteiro vira vazado e a abertura vira entalhe na borda.',
      leitura='relógio, hora', busca='horario relogio tempo')

def local(c):
    cx, cy, r = 12, 9.5, 6.75
    tip = (12, 21.5)
    ang = math.degrees(math.acos(r / (tip[1] - cy)))
    contorno = [tip] + arco(cx, cy, r, 90 + ang, 90 - ang + 360) + [tip]
    if c:
        return Polygon(contorno).buffer(H, join_style='mitre', mitre_limit=8).difference(disco(cx, cy, 2.25 + H))
    return U([LineString(contorno).buffer(H, join_style='mitre', mitre_limit=8), anel(cx, cy, 2.25)])
icone(GR, 'local', 'Local', local,
      corte='O alfinete fecha em curva de compasso e termina numa ponta de quina viva, a do A. O aro de dentro, no cheio, vira vazado.',
      leitura='local, mapa')

def ingresso(c):
    forma = box(3 + R, 6.5 + R, 21 - R, 17.5 - R).buffer(R, quad_segs=QS)
    forma = forma.difference(disco(3, 12, 2.5)).difference(disco(21, 12, 2.5))
    picote = L([(14.5, 9.5), (14.5, 14.5)])
    if c:
        return oco(forma.buffer(H, join_style='mitre', mitre_limit=8), picote)
    return U([LinearRing(forma.exterior.coords).buffer(H, join_style='mitre', mitre_limit=8), picote])
icone(GR, 'ingresso', 'Ingresso', ingresso,
      corte='Os dois entalhes laterais são curvas de compasso e o picote fica solto, a um vão da borda. No cheio, o picote vira vazado.',
      leitura='ingresso, entrada')

icone(GR, 'lista', 'Lista', lambda c: U([U([L([(3.5, y), (5.5, y)]), L([(9.5, y), (20.5, y)])]) for y in (6, 12, 18)]),
      corte='Cada fileira tem um marcador curto e uma linha, sem abertura de traço.', leitura='lista de nomes')

def aniversario(c):
    corpo = [(4, 11.5), (4, 20.5), (20, 20.5), (20, 11.5)]
    recheio = L([(4, 16), (20, 16)])
    vela = U([L([(x, 6.25), (x, 11.5)]) for x in (7.5, 12, 16.5)])
    chama = U([disco(x, 3, 1.25) for x in (7.5, 12, 16.5)])
    if c:
        return U([oco(C(corpo, [0, R, R, 0]), recheio), vela, chama])
    return U([T(corpo, [0, R, R, 0], True), recheio, vela, chama])
icone(GR, 'aniversario', 'Aniversário', aniversario,
      corte='O corpo do bolo faz os cantos de baixo em curva de compasso e o recheio o cruza. No cheio, o recheio vira vazado.',
      leitura='bolo, aniversário')

def musica(c):
    # A alça desce e vira a parede de fora de cada fone, num traço só.
    pts = ([(4, 14.5), (8.5, 14.5), (8.5, 20.5), (4, 20.5), (4, 12.5)] + arco(12, 12.5, 8, 180, 360)[1:-1]
           + [(20, 12.5), (20, 20.5), (15.5, 20.5), (15.5, 14.5), (20, 14.5)])
    n = len(pts)
    rs = [0, 1.5, 1.5, 1.5] + [0] * (n - 8) + [1.5, 1.5, 1.5, 0]
    if c:
        ce = C([(4, 14.5), (8.5, 14.5), (8.5, 20.5), (4, 20.5)], [0, 1.5, 1.5, 1.5])
        cd = C([(15.5, 14.5), (20, 14.5), (20, 20.5), (15.5, 20.5)], [1.5, 0, 1.5, 1.5])
        return U([T(pts, rs), ce, cd])
    return T(pts, rs)
icone(GR, 'musica', 'Música ou DJ', musica,
      corte='Um traço só: a alça desce e vira a parede de fora de cada fone. No cheio, os fones enchem.',
      leitura='fone, música, DJ',
      nota='Fone no lugar da nota musical: a nota é de toda música; o fone é de quem toca.')

def palco(c):
    # Microfone: cápsula funda dentro do aro, aro com laterais retas, pé sem base.
    pilula = LineString([(12, 5), (12, 11.5)]).buffer(3, quad_segs=QS)
    u = L([(5, 9)] + arco(12, 12, 7, 180, 0) + [(19, 9)])
    pe = L([(12, 19), (12, 22)])
    cap = pilula.buffer(H, quad_segs=QS) if c else pilula.buffer(H, quad_segs=QS).difference(pilula.buffer(-H, quad_segs=QS))
    return U([cap, u, pe])
icone(GR, 'palco', 'Palco', palco,
      corte='A cápsula fica dentro do aro, que tem as laterais retas, e o pé continua o aro por baixo, sem base. No cheio, a cápsula enche.',
      leitura='microfone, palco')

def drag(c):
    # Salto alto: a linha de trás do sapato desce e vira o salto.
    corpo = [(5, 5.5), (10.5, 11), (17, 12.5), (20.5, 15.5), (20.5, 17.5), (13.5, 17.5), (5, 11.5)]
    salto = L([(5, 5.5 if not c else 11), (5, 21)])
    if c:
        return U([C(corpo, [0, R, R, 1.5, 0, R, 0]), salto])
    return T([(5, 21), (5, 5.5)] + corpo[1:], [0, 0, R, R, 1.5, 0, R, 0])
icone(GR, 'drag', 'Drag', drag,
      corte='Um traço contorna o sapato e a linha de trás desce e vira o salto. No cheio, o sapato enche e o salto segue de traço.',
      leitura='batom, drag')

def foto(c):
    pts, r = caixa(3.5, 3, 20.5, 19.5)
    monte = L([(3.5, 14.5), (8.5, 9.5), (14, 15), (16.5, 12.5), (20.5, 16.5)])
    sol = disco(14.5, 7.5, 1.25)
    if c:
        return C(pts, r).difference(monte).difference(sol)
    return U([T(pts, r, True), monte, sol])
icone(GR, 'foto', 'Foto', foto,
      corte='A montanha e o sol ficam dentro da moldura. No cheio, os dois viram vazados.',
      leitura='foto, imagem')

def video(c):
    corpo, r = caixa(2.5, 6.5, 14.5, 17.5)
    lente = [(18.5, 9.5), (21.5, 7.5), (21.5, 16.5), (18.5, 14.5)]
    if c:
        return U([C(corpo, r), C(lente)])
    return U([T(corpo, r, True), T(lente, 0, True)])
icone(GR, 'video', 'Vídeo', video,
      corte='O corpo faz os cantos em curva de compasso e a lente fica a um vão dele. No cheio, os dois enchem.',
      leitura='vídeo, filmar')

def camera(c):
    corpo = [(2.5, 7), (8.5, 7), (10, 4.5), (14, 4.5), (15.5, 7), (21.5, 7), (21.5, 20.5), (2.5, 20.5)]
    rs = [R, 0, 0, 0, 0, R, R, R]
    lente = anel(12, 13.75, 2.75)
    if c:
        return C(corpo, rs).difference(lente)
    return U([T(corpo, rs, True), lente])
icone(GR, 'camera', 'Câmera', camera,
      corte='O visor é um degrau no contorno fechado do corpo. No cheio, a lente vira vazado.',
      leitura='câmera, fotografia')

def cracha(c):
    pts, r = caixa(2.5, 7.5, 21.5, 19.5)
    presilha = L([(12, 3.5), (12, 7.5)])
    fp, _ = caixa(7, 11.5, 11.5, 15.5)
    linhas = [L([(14.5, 11.5), (18, 11.5)]), L([(14.5, 15.5), (18, 15.5)])]
    if c:
        return U([C(pts, r).difference(C(fp, 0)).difference(U(linhas)), presilha])
    return U([T(pts, r, True), presilha, T(fp, 0, True)] + linhas)
icone(GR, 'cracha', 'Crachá', cracha,
      corte='A presilha encosta no alto do crachá. No cheio, a foto e as linhas viram vazados.',
      leitura='crachá, equipe')

def bebida(c):
    taca = [(3.5, 4.5), (20.5, 4.5), (12, 13)]
    pe = L([(12, 13), (12, 20.5)]); base = L([(7.5, 20.5), (16.5, 20.5)])
    return U([C(taca) if c else T(taca, 0, True), pe, base])
icone(GR, 'bebida', 'Bebida', bebida,
      corte='A taça é um triângulo fechado e o pé sai da ponta de baixo. No cheio, a taça enche.',
      leitura='drink, bar')

def casa(c):
    # Galpão: telhado deitado, porta de enrolar com uma ripa.
    contorno = [(8, 20.5), (3.5, 20.5), (3.5, 10), (12, 5.5), (20.5, 10), (20.5, 20.5), (16, 20.5), (16, 13.5), (8, 13.5)]
    rs = [0, R, 0, 0, 0, R, 0, 0, 0]
    ripa = L([(8, 17), (16, 17)])
    if c:
        massa = C([(3.5, 20.5), (3.5, 10), (12, 5.5), (20.5, 10), (20.5, 20.5)], [R, 0, 0, 0, R])
        porta = box(8 + H, 13.5 + H, 16 - H, 24)
        return U([massa.difference(porta), ripa]).intersection(box(0, 0, 24, 21.5))
    return U([T(contorno, rs, True), ripa])
icone(GR, 'casa', 'Casa', casa,
      corte='A porta abre o contorno do galpão embaixo, onde as paredes seguem, e a ripa a cruza. No cheio, a porta vira entalhe.',
      leitura='casa de show, prédio', busca='local predio balada clube')

# =====================================================================================
# 3. Comunicação e redes
# =====================================================================================
GR = 'redes'

# Redes: o desenho oficial de cada marca, sem mudança. Os arquivos de origem ficam em oficiais/, tirados
# dos pacotes das marcas (o do YouTube foi convertido do PDF da marca com o pdftocairo).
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
    ICONES.append(dict(grupo=GR, id=id_, nome=nome, rede=True, cor=cor, versoes=['oficial'],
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

def email(c):
    pts, r = caixa(2.5, 5, 21.5, 19)
    aba = L([(2.5, 8.5), (12, 14), (21.5, 8.5)])
    if c:
        return oco(C(pts, r), aba)
    return U([T(pts, r, True), aba])
icone(GR, 'email', 'E-mail', email,
      corte='A aba é uma linha solta dentro do envelope. No cheio, ela vira vazado.',
      leitura='e-mail, envelope')

def mensagem(c):
    # A parede da esquerda desce além do balão e volta em diagonal: a cauda.
    pts = [(3, 4), (21, 4), (21, 17), (8.5, 17), (3, 21.5)]
    rs = [R, R, R, 0, 0]
    return C(pts, rs) if c else T(pts, rs, True)
icone(GR, 'mensagem', 'Mensagem', mensagem,
      corte='A parede da esquerda desce além do balão e volta em diagonal: é a cauda. No cheio, o balão enche.',
      leitura='mensagem, conversa')

def site(c):
    rr = 8.75
    eli = affinity.scale(Point(12, 12).buffer(1, quad_segs=64), 3.75, rr)
    meridiano = eli.buffer(H).difference(eli.buffer(-H))
    equador = L([(12 - rr, 12), (12 + rr, 12)])
    a = math.radians(-45)
    fenda = LineString([(12, 12), (12 + math.cos(a) * 14, 12 + math.sin(a) * 14)]).buffer(G / 2, cap_style='flat')
    entalhe = fenda.difference(disco(12, 12, rr - H - 0.01))
    if c:
        return disco(12, 12, rr + H).difference(meridiano).difference(equador).difference(fenda.difference(disco(12, 12, rr - H - G)))
    return U([anel(12, 12, rr).difference(entalhe), meridiano, equador])
icone(GR, 'site', 'Site', site,
      corte='O aro abre no alto à direita, com vão de 2. No cheio, a abertura vira entalhe na borda e o meridiano e o equador viram vazados.',
      leitura='site, internet')

# =====================================================================================
# 4. Gestão
# =====================================================================================
GR = 'gestao'

def festa(c):
    cone = [(3.5, 20.5), (7.5, 9.5), (14.5, 16.5)]
    confete = [L([(11, 3), (11, 6.5)]), L([(17.5, 13), (21, 13)]), L([(15, 9), (19, 5)])]
    return U([C(cone) if c else T(cone, 0, True)] + confete)
icone(GR, 'festa', 'Festa', festa,
      corte='O cone é um triângulo fechado e o confete fica solto em volta. No cheio, o cone enche.',
      leitura='festa, comemoração')

# Moeda e seta lado a lado: a seta sobe na despesa e desce no recebido.
def moeda_seta(c, sai):
    cx, cy, r = 6, 13.5, 5
    fio = L([(cx, cy - 1.5), (cx, cy + 1.5)])
    moeda = oco(disco(cx, cy, r + H), fio) if c else U([anel(cx, cy, r), fio])
    x, b = 19, 3.75
    tip, ini = ((x, 4), (x, 20.5)) if sai else ((x, 20), (x, 3.5))
    dy = 1 if sai else -1
    dobra, outro = ((x - b, tip[1] + dy * b), (x + b, tip[1] + dy * b))
    if not sai: dobra, outro = outro, dobra
    if c:
        return U([moeda, L([ini, (x, tip[1] + dy * (b - 0.5))]), A([dobra, tip, outro])]).intersection(box(0, 0, 24, 24))
    corrido = L([ini, tip, dobra])
    return U([moeda, corrido, L([outro, tip]).difference(corrido.buffer(G, join_style='mitre'))])
icone(GR, 'despesa', 'Despesa', lambda c: moeda_seta(c, True),
      corte='A moeda fica à esquerda, com o fio dentro, e a seta sobe ao lado, com o corte da seta. No cheio, o fio vira vazado e a ponta vira o A cheio.',
      leitura='saída, despesa')

def pagamento(c):
    pts, r = caixa(2.5, 5, 21.5, 19)
    faixa_ = L([(2.5, 9.5), (21.5, 9.5)])
    numero = L([(6, 14.5), (11, 14.5)])
    if c:
        return oco(C(pts, r), faixa_, numero)
    return U([T(pts, r, True), faixa_, numero])
icone(GR, 'pagamento', 'Pagamento', pagamento,
      corte='A faixa e o número são linhas dentro do cartão. No cheio, viram vazados.',
      leitura='cartão, pagamento')

icone(GR, 'recebido', 'Recebido', lambda c: moeda_seta(c, False),
      corte='A moeda fica à esquerda, com o fio dentro, e a seta desce ao lado, com o corte da seta. No cheio, o fio vira vazado e a ponta vira o A cheio.',
      leitura='entrada, recebido')

def saldo(c):
    # Cada prato é um laço só. As cordas descem do A na viga, e a tigela rasa liga as duas pontas;
    # no cheio, a tigela enche por dentro do mesmo laço.
    poste = L([(12, 3.5), (12, 20.5)])
    base = L([(7, 20.5), (17, 20.5)])
    viga = L([(4.5, 7), (19.5, 7)])
    def prato(x):
        m, y0, f = 3.25, 13, 2.25
        rr = (m * m + f * f) / (2 * f); cy = y0 + f - rr
        a = math.degrees(math.atan2(y0 - cy, m))
        tigela = arco(x, cy, rr, 180 - a, a)
        laco = LinearRing([(x, 7)] + tigela).buffer(H, join_style='mitre', mitre_limit=8).intersection(box(0, 6, 24, 24))
        if c:
            return U([laco, Polygon(tigela)])
        return laco
    return U([poste, base, viga, prato(4.5), prato(19.5)])
icone(GR, 'saldo', 'Saldo', saldo,
      corte='Cada prato é um laço só: as cordas descem do A na viga e a tigela rasa liga as duas pontas. No cheio, a tigela enche por dentro do laço.',
      leitura='balança, saldo')

def _pessoa(cx, hy, hr, ry, rr, c, abre=True):
    ombro = arco(cx, ry, rr, 180, 360)
    if c:
        return U([disco(cx, hy, hr + H), Polygon(ombro).buffer(H, join_style='mitre')])
    cab = anel(cx, hy, hr)
    if abre:
        cab = cab.difference(box(cx - G / 2, hy, cx + G / 2, hy + hr + 2))
    return U([cab, L(ombro)])
icone(GR, 'pessoa', 'Pessoa', lambda c: _pessoa(12, 7, 3.5, 21.5, 6.75, c),
      corte='A cabeça abre embaixo, onde a linha do ombro continua. No cheio, cabeça e ombro enchem.',
      leitura='pessoa, perfil')

def equipe(c):
    frente = _pessoa(9, 8.25, 3, 21.5, 6, c)
    tras = _pessoa(16.5, 6, 2.75, 18, 5, c, abre=False)
    sombra = (frente if c else U([disco(9, 8.25, 3 + H), Polygon(arco(9, 21.5, 6, 180, 360)).buffer(H)])).buffer(G, join_style='mitre')
    return U([frente, tras.difference(sombra)])
icone(GR, 'equipe', 'Equipe', equipe,
      corte='A pessoa de trás para a um vão da da frente. Só a da frente abre a cabeça, como o ícone Pessoa.',
      leitura='equipe, grupo')

def aviso(c):
    tri = [(12, 3), (21.5, 20.5), (2.5, 20.5)]
    exc = [L([(12, 11.25), (12, 13.5)]), L([(12, 15.5), (12, 17.5)])]
    if c:
        return oco(C(tri, 0), *exc)
    return U([T(tri, 0, True)] + exc)
icone(GR, 'aviso', 'Aviso', aviso,
      corte='O triângulo é um contorno fechado, de quinas vivas, e a exclamação fica solta dentro. No cheio, a exclamação vira vazado.',
      leitura='aviso, atenção')

def plano(c):
    out = []
    for y in (6.5, 17.5):
        linha = L([(12.5, y), (20.5, y)])
        if c:
            cx_, _ = caixa(3, y - 3, 9, y + 3, 2)
            out += [oco(C(cx_, 2), L([(4.25, y), (5.75, y + 1.5), (8.25, y - 1.5)])), linha]
        else:
            out += [L([(3.5, y), (5.5, y + 2), (9, y - 1.5)]), linha]
    return U(out)
icone(GR, 'plano', 'Plano', plano,
      corte='Cada linha de tarefa tem o seu visto. No cheio, o visto vira vazado numa caixa.',
      leitura='plano, lista de tarefas')

def negociacao(c):
    def s(y, dire):
        b = 4
        if dire > 0:
            tip, ini = (20.5, y), (3.5, y)
        else:
            tip, ini = (3.5, y), (20.5, y)
        cima, baixo = (tip[0] - dire * b, y - b), (tip[0] - dire * b, y + b)
        if dire < 0: cima, baixo = baixo, cima
        if c:
            return U([L([ini, (tip[0] - dire * (b - 0.5), y)]), A([cima, tip, baixo])])
        corrido = L([ini, tip, baixo])
        return U([corrido, L([cima, tip]).difference(corrido.buffer(G, join_style='mitre'))])
    return U([s(7.5, 1), s(16.5, -1)])
icone(GR, 'negociacao', 'Negociação', negociacao,
      corte='Duas setas em sentidos contrários, cada uma com o corte da seta. No cheio, as pontas viram o A cheio.',
      leitura='troca, negociação')

def series(c):
    # O infinito é laço de linha: no cheio fica igual ao traço.
    r, cl, cr = 4.75, (6.75, 12), (17.25, 12)
    d = 12 - cl[0]
    a = math.degrees(math.acos(r / d))
    esq = arco(*cl, r, -a, -360 + a)
    dir_ = arco(*cr, r, -180 + a, 180 - a)
    return LinearRing(esq + dir_).buffer(H, join_style='mitre', mitre_limit=2)
icone(GR, 'series', 'Séries', series,
      corte='O infinito é um laço só, de duas curvas de compasso. No cheio, fica igual ao traço.',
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
manifesto = dict(familia=FAMILIA, versao=VERSAO, total=len(ICONES), hash=conjunto.hexdigest(),
                 regras='https://festaabsurda.com/camarim/manual#icones', grupos=[dict(id=g, nome=n) for g, n in GRUPOS], icones=ICONES)
json.dump(manifesto, open(os.path.join(SAI, PASTA, 'manifesto.json'), 'w'), ensure_ascii=False, indent=1)
open(os.path.join(SAI, PASTA, 'manifesto.json'), 'a').write('\n')
print(len(ICONES), 'ícones, versão', VERSAO, conjunto.hexdigest()[:12])
