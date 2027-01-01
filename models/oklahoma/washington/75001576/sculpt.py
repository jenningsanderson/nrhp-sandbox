#!/usr/bin/env python3
"""Phillips, Frank and Jane, House (75001576), 1107 SE Cherokee Ave., Bartlesville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). 1908-09 Frank & Jane Phillips neoclassical home: brick/stone walls, stone foundation, terra-cotta roof, copper, large-scale 2.5-story, columned portico/porch (photo NE view), symmetrical bays, dormers. Photo viewed; Section 7 materials read, narrative in amendment summary.
MATCH: score 90 point-in + name 'Frank Phillips Home' area 516.5 margin 76.3; complex outline simplified to main block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 25.8m, v north depth 24.3m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001576"; NAME="Phillips, Frank and Jane, House"; GERS="daf535f7-c28f-4c34-bb38-00b0cf627e17"
ANG=0; EAVE=8.2; TOTAL=11.0; W=25.8; D=24.3
WALL=[0.62, 0.42, 0.36, 1]; ROOF=[0.52, 0.34, 0.28, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-95.97562076,36.74207363)
FOOTPRINTS=[
 {'gersId': 'daf535f7-c28f-4c34-bb38-00b0cf627e17', 'version': 2, 'outline': [[-95.975654, 36.7420618], [-95.9756548, 36.7419948], [-95.9755717, 36.7419934], [-95.9755719, 36.742001], [-95.9755548, 36.7420009], [-95.9755554, 36.7420135], [-95.9754363, 36.7420121], [-95.9754352, 36.7422128], [-95.9757044, 36.7422064], [-95.975707, 36.7421448], [-95.975723, 36.7421448], [-95.9757239, 36.7420973], [-95.9756827, 36.7420958], [-95.9756823, 36.7420632], [-95.975654, 36.7420618]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000008b8d791d71fe57c0324e8de1fb5e4240de8bd42071fe57c0aae683aff95e4240cd9948c46ffe57c0866cc5a3f95e424062591fc56ffe57c0b64c86e3f95e42402c5d667d6ffe57c0218dafe2f95e4240eb9bea7f6ffe57c062d8614cfa5e424033f55f8c6dfe57c03e5ea340fa5e424081d7c2876dfe57c017563bd4005f42400d24def071fe57c0e2708b9e005f42409cdec5fb71fe57c0bf72ce99fe5e42401fbde13e72fe57c0bf72ce99fe5e42403d1ba84272fe57c096f9580bfd5e424078f1d99571fe57c0debfc3fefc5e42404f722c9471fe57c055c84bedfb5e42408b8d791d71fe57c0324e8de1fb5e4240",-95.97562076,36.74207363)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=7,over=0.55)
    #STAGE2
    for i in range(7):
        t=(i+0.5)/7; s.win(F,t,1.3,1.2,3.6); s.win(F,t,1.3,4.9,7.5); s.win(Bk,t,1.3,4.9,7.5)
    for t in (.18,.38,.62,.82): s.win(Lf,t,1.3,1.2,3.6); s.win(Lf,t,1.3,4.9,7.5); s.win(Rt,t,1.3,1.2,3.6); s.win(Rt,t,1.3,4.9,7.5)
    s.win(F,0.5,1.9,0.3,3.6,'door')
    #STAGE3
    for u in (-6,-3,0,3,6): s.column(u,-D2-2.4,0.4,7.6,0.34)
    s.box(-7.6,7.6,-D2-3.0,-D2,7.6,8.25,mat='trim'); s.pyramid(0,-D2-1.5,7.6,1.5,8.25,9.6,mat='roof')
    s.dormer(-6,-D2+3.4,'S',8.8,w=1.5,h=1.6,depth=1.8); s.dormer(6,-D2+3.4,'S',8.8,w=1.5,h=1.6,depth=1.8)
    s.band(-W2,W2,-D2,D2,7.75,8.2,mat='trim',off=0.16); s.steps(F,0.5,w=4,top=0.45,n=3)
    s.chimney(-8,4,9.6,12.2,0.9); s.chimney(8,4,9.6,12.2,0.9)

    #STAGE5 fix: symmetrical dormers/bays, stronger portico
    s.dormer(-6,D2-3.4,'N',8.8,w=1.5,h=1.6,depth=1.8); s.dormer(6,D2-3.4,'N',8.8,w=1.5,h=1.6,depth=1.8)  # rear pair, symmetry
    s.dormer(0,-D2+3.0,'S',9.1,w=1.7,h=1.7,depth=1.9)  # centre dormer over portico
    for u in (-6,-3,0,3,6):
        s.column(u,-D2-2.4,0.4,7.6,0.4); s.box(u-0.55,u+0.55,-D2-2.95,-D2-1.85,7.05,7.6,mat='trim'); s.box(u-0.55,u+0.55,-D2-2.95,-D2-1.85,0.4,0.9,mat='trim')
    s.box(-8.0,8.0,-D2-3.2,-D2+0.1,7.6,8.35,mat='trim')
    for i in range(7):  # shutters flanking symmetrical front bays
        u=-W2+(i+0.5)*(W/7)
        for du in (-1.05,1.05): s.box(u+du-0.24,u+du+0.24,-D2-0.18,-D2,1.2,3.6,mat='accent'); s.box(u+du-0.24,u+du+0.24,-D2-0.18,-D2,4.9,7.5,mat='accent')
    s.box(-W2-3.4,-W2,-4,5,0,4.4,mat='wall'); s.roof_hip(-W2-3.4,-W2,-4,5,4.4,5.8,inset=2.2,over=0.35)  # low side wing, complex outline
    s.box(W2,W2+3.4,-4,5,0,4.4,mat='wall'); s.roof_hip(W2,W2+3.4,-4,5,4.4,5.8,inset=2.2,over=0.35)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.0m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
