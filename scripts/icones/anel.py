# O anel do Botao.astro, recriado na luz negra (ABS-17, construído na ABS-19). É peça do site, e não
# ícone da família: fica fora do manifesto e do pacote. Tela de 40 (a seta da família, de 24, vai no
# centro, deslocada em 8: 60% do anel), aro com o traço de 2,5. O aro do @ se abre onde entra o A;
# aqui a seta faz o papel do A, e o aro abre nas linhas da própria seta:
# - seta para a direita: na linha de baixo da haste (horizontal) e na do braço inteiro (/);
# - link externo: nas linhas da seta diagonal (a de baixo do braço deitado e a de baixo da haste).
# Rodar da raiz: python3 -B scripts/icones/anel.py  (grava em src/assets/anel/)
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import *

SAI_ANEL = os.path.join(AQUI, '..', '..', 'src', 'assets', 'anel')
RA = 17.75   # raio do eixo do aro: borda de fora em 19, de dentro em 16,5

def anel_aberto(tira):
    anel = Point(20, 20).buffer(RA + W4 / 2, quad_segs=Q * 2).difference(Point(20, 20).buffer(RA - W4 / 2, quad_segs=Q * 2))
    return anel.difference(tira)

def abertura(face_h, face_d):
    """Tirado do aro: abaixo da face horizontal y = face_h e à esquerda da face x + y = face_d, só no
    lado esquerdo do centro."""
    return box(-10, face_h, 20, 50).intersection(lado_xy(face_d, False))

def grava40(nome, geom):
    os.makedirs(SAI_ANEL, exist_ok=True)
    assert geom.difference(box(0, 0, 40, 40)).area < 1e-6, f'{nome} sai da tela de 40'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="{d_de(geom)}"/></svg>\n'
    open(os.path.join(SAI_ANEL, nome + '.svg'), 'w').write(svg)

# Seta para a direita: haste em y = 20 (borda de baixo em 21,25); braço inteiro em x + y = 47.
grava40('aro-seta', anel_aberto(abertura(20 + W4 / 2, 47 + W4 / 2 * math.sqrt(2))))
# Link externo: braço deitado em y = 13,5; haste em x + y = 40.
grava40('aro-externo', anel_aberto(abertura(13.5 + W4 / 2, 40 + W4 / 2 * math.sqrt(2))))
print('aros gravados em src/assets/anel/')
