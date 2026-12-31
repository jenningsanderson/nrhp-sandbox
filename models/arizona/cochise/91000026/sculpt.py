#!/usr/bin/env python3
"""Naco Border Station (91000026), 106 D St., Naco.
Evidence: 1936 Pueblo Revival border station, 2-story stucco/wood, flat roofs, battered rounded parapet walls, stepped-back second floor, terraces/verandas, vigas/latias, canales, hewn lintels, porte cochere front, decorative ladder (Section 7 + photo 1 viewed).
MATCH: nearest 474.6m2 at 6.8m score 33.2 assumptive; rejected CBP-named 391.8m2 at 23.9m (later/adjacent) and long thin porte-cochere footprint north. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.2m at -179.5deg, v depth 22.9m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000026"; NAME="Naco Border Station"; GERS="5fa9cabb-5d29-4393-8c9e-77fa9614d671"
ANG=-179.53; EAVE=6.8; TOTAL=7.6; W=22.2; D=22.9; OX=0.0
WALL=[0.85, 0.76, 0.62, 1]; ROOF=[0.74, 0.68, 0.58, 1]; ACCENT=[0.3, 0.2, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-109.94817202,31.33486737)
FOOTPRINTS=[
 {'gersId': '5fa9cabb-5d29-4393-8c9e-77fa9614d671', 'version': 1, 'outline': [[-109.9481099, 31.3349846], [-109.9483215, 31.3349831], [-109.9483194, 31.3347762], [-109.9480861, 31.3347779], [-109.9480867, 31.3348413], [-109.9481085, 31.3348411], [-109.9481099, 31.3349846]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e36025d5ad7c5bc0e4a9fd8cc1553f40ff25a94cb17c5bc07336d373c1553f40644ada43b17c5bc0aa7a9ee4b3553f40b3525271ad7c5bc06eec2301b4553f407291d673ad7c5bc0a2d9d028b8553f40d12346cfad7c5bc04edb7525b8553f40e36025d5ad7c5bc0e4a9fd8cc1553f40",-109.94817202,31.33486737)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,3.7)  # lower storey only; upper floor steps back
    s.box(-W2+0.3,W2-0.3,-D2+0.3,D2-0.3,3.55,3.78,mat='roof')  # terrace floor behind parapet
    s.win(F,0.16,1.0,1.1,3.1)
    s.win(F,0.32,1.0,1.1,3.1)
    s.win(F,0.68,1.0,1.1,3.1)
    s.win(F,0.84,1.0,1.1,3.1)
    UF=((-8,7.4),(8,7.4))  # stepped-back upper front wall
    for t in (0.14,0.3,0.5,0.7,0.86): s.win(UF,t,1.05,4.55,6.3)
    for t in (0.25,0.5,0.75):
        s.win(((-8,7.4),(-8,-8.4)),t,1.0,4.55,6.3)
        s.win(((8,-8.4),(8,7.4)),t,1.0,4.55,6.3)
        s.win(((8,-8.4),(-8,-8.4)),t,1.0,4.55,6.3)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    s.win(Lf,0.2,0.95,1.1,3.1); s.win(Rt,0.2,0.95,1.1,3.1)
    s.win(Lf,0.4,0.95,1.1,3.1); s.win(Rt,0.4,0.95,1.1,3.1)
    s.win(Lf,0.6,0.95,1.1,3.1); s.win(Rt,0.6,0.95,1.1,3.1)
    s.win(Lf,0.8,0.95,1.1,3.1); s.win(Rt,0.8,0.95,1.1,3.1)
    s.win(Bk,0.32,0.95,1.1,3.1); s.win(Bk,0.68,0.95,1.1,3.1)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.walls(-8,8,-8.4,7.4,3.7,EAVE)  # stepped-back second floor
    s.box(-7.7,7.7,-8.1,7.1,EAVE-0.05,EAVE+0.16,mat='roof')
    s.band(-8,8,-8.4,7.4,EAVE-0.15,EAVE+0.5,mat='wall',off=0.15)  # upper parapet
    for i,hh in enumerate((7.35,7.65,7.9,7.65,7.35)):  # undulating front parapet
        u0=-8+i*3.2; s.box(u0,u0+3.22,7.18,7.62,EAVE,hh,mat='wall')
    s.band(-W2,W2,-D2,D2,3.45,4.25,mat='wall',off=0.16)  # battered terrace parapet
    s.band(-W2,W2,-D2,D2,0,1.1,mat='wall',off=0.2)  # battered base
    s.rail(((-W2+0.4,D2-0.35),(W2-0.4,D2-0.35)),4.25,4.95,n=18)  # veranda rail on terrace
    for u in (-9,-6,-3,3,6,9): s.box(u-0.17,u+0.17,D2,D2+0.75,3.05,3.42,mat='accent')  # vigas
    for u in (-6,-3,3,6): s.box(u-0.17,u+0.17,7.4,8.15,EAVE-0.75,EAVE-0.38,mat='accent')  # upper vigas
    for u in (-9.5,9.5): s.box(u-0.16,u+0.16,D2,D2+0.95,4.0,4.28,mat='accent')  # canales
    # porte-cochere: thick stucco slab on four battered piers, viga ends under front edge
    s.box(-5.8,5.8,D2-0.2,D2+4.4,3.28,3.72,mat='wall')
    s.box(-5.8,5.8,D2+4.05,D2+4.4,3.72,4.05,mat='wall')
    for u in (-5.2,-1.8,1.8,5.2): s.box(u-0.34,u+0.34,D2+3.55,D2+4.2,0,3.28,mat='wall')
    for u in (-4.5,-2.7,-0.9,0.9,2.7,4.5): s.box(u-0.14,u+0.14,D2+4.4,D2+5.05,3.35,3.65,mat='accent')
    for i in range(5): s.box(5.6,6.7,7.55,7.73,3.95+i*0.62,4.07+i*0.62,mat='accent')  # ladder rungs to upper roof
    s.column(5.6,7.64,3.75,7.15,0.07,mat='accent'); s.column(6.7,7.64,3.75,7.15,0.07,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
