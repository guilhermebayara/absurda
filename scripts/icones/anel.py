# O anel do Botao.astro na família Arroba (ABS-31, desenhado no chat 15 da @bsurda e escolhido pelo Gui
# em 6/12/2026: proposta B, "boca do @"). É peça do site, e não ícone da família: fica fora do manifesto e
# do pacote, e mudar o anel não sobe a versão da família. Tela de 40 (a seta da família, de 24, vai no
# centro, deslocada em 8: 60% do anel). Aro com o traço de 2, o mesmo da seta. O aro do @ se abre onde
# entra o A; aqui a seta faz o papel do A, e o aro abre entre as linhas da própria seta prolongadas, com
# as pontas rentes à borda de dentro de cada linha:
# - seta para a direita: a haste (y = 20) e o braço de baixo (x + y = 48);
# - link externo (seta diagonal): a haste (x + y = 40) e o braço de baixo, em pé (x = 27).
# Rodar da raiz: python3 -B scripts/icones/anel.py  (grava em src/assets/anel/)
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import *

SAI_ANEL = os.path.join(AQUI, '..', '..', 'src', 'assets', 'anel')
RA = 18   # raio do eixo do aro: borda de fora em 19, de dentro em 17
H4 = W4 / 2

def aro():
    return Point(20, 20).buffer(RA + H4, quad_segs=Q * 4).difference(Point(20, 20).buffer(RA - H4, quad_segs=Q * 4))

def grava40(nome, geom):
    os.makedirs(SAI_ANEL, exist_ok=True)
    assert geom.difference(box(0, 0, 40, 40)).area < 1e-6, f'{nome} sai da tela de 40'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="{d_de(geom)}"/></svg>\n'
    open(os.path.join(SAI_ANEL, nome + '.svg'), 'w').write(svg)

# Seta para a direita: a boca fica abaixo da borda de baixo da haste e à esquerda da borda de dentro do braço.
grava40('aro-seta', aro().difference(box(-10, 20 + H4, 20, 60).intersection(lado_xy(48 - H4 * math.sqrt(2), False))))
# Link externo: a boca fica abaixo da borda de baixo da haste e à esquerda da borda de dentro do braço em pé.
grava40('aro-externo', aro().difference(lado_xy(40 + H4 * math.sqrt(2), True).intersection(box(-10, 20, 27 - H4, 60))))
print('aros gravados em src/assets/anel/')
