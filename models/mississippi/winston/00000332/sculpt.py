#!/usr/bin/env python3
"""Foster--Fair House (00000332), 507 S. Columbus Ave., Louisville.
Evidence: Two-story frame weatherboard Carolina I-house, west five-bay galleried facade, six box columns, 9/9 lower and 6/6 upper sash with shutters, shouldered brick gable-end chimneys, one-story rear shed range and later south addition. Photos 1-2 viewed (west facade).
MATCH: score 36.0, dist 4.0 m, area 225.8 m2; nearest footprint, house-sized vs 65 m2 outbuilding next. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 90deg, +v toward front (180deg from east). Blocks (ou,ov,W,D,eave,roof): [(-1, 3, 15, 9, 6.4, 'gable_u'), (-1, -4.5, 13, 6, 3.4, 'shed')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='00000332'; NAME='Foster--Fair House'; GERS='d25f2df7-b406-4649-ac65-2cda5b4f3451'
ANG=90; EAVE=6.4; TOTAL=8.6; W=15; D=9
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-89.0525268,33.1179708)
FOOTPRINTS=[
 {'gersId': 'd25f2df7-b406-4649-ac65-2cda5b4f3451', 'version': 4, 'outline': [[-89.0524594, 33.1179923], [-89.0524942, 33.1179916], [-89.0524952, 33.1180298], [-89.0526293, 33.1180274], [-89.0526257, 33.1178904], [-89.0524568, 33.1178935], [-89.0524594, 33.1179923]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000008ad7ab7e5b4356c004d7265f1a8f4040b30ea2105c4356c0f39947591a8f40409bccd3145c4356c00a7ab9991b8f4040ee9348475e4356c0168497851b8f4040761b2f385e4356c095415a08178f4040fb1cc4735b4356c09b745b22178f40408ad7ab7e5b4356c004d7265f1a8f4040',-89.0525268,33.1179708)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-8.5,6.5,-1.5,7.5,0,6.4)
    s.roof_gable(-8.5,6.5,-1.5,7.5,6.4,8.6,axis='u',over=0.35)
    s.walls(-6.5,4.5,-5.7,-1.5,0,3.4)  # Stage-5: rear shed/addition shrunk inside footprint
    s.roof_shed_v(-6.5,4.5,-5.7,-1.5,2.6,3.9,over=0.25)
    # Openings/features (bay rhythm from nomination/photos)
    F=((-8.5,7.5),(6.5,7.5)); Bk=((6.5,-1.5),(-8.5,-1.5))
    Lf=((-8.5,-1.5),(-8.5,7.5)); Rt=((6.5,7.5),(6.5,-1.5))
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if abs(t-0.5)<0.01: s.win(F,t,1.5,0.15,2.6,"door")
        else: s.win(F,t,1.35,0.90,3.00,'rect')
    for t in [0.167, 0.5, 0.833]:
        s.win(Lf,t,0.95,0.90,3.00,'rect'); s.win(Rt,t,0.95,0.90,3.00,'rect')
        s.win(Bk,t,0.95,0.90,3.00,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        s.win(F,t,1.35,4.10,5.90,'rect')
    for t in [0.167, 0.5, 0.833]:
        s.win(Lf,t,0.95,4.10,5.90,'rect'); s.win(Rt,t,0.95,4.10,5.90,'rect')
        s.win(Bk,t,0.95,4.10,5.90,'rect')
    for t in [0.2, 0.8]: s.win(((4.5,-5.7),(-6.5,-5.7)),t,0.95,1.0,2.6)  # rear range fenestrated
    s.win(((4.5,-5.7),(-6.5,-5.7)),0.5,1.1,0.15,2.5,"door")
    # Details (porch, chimneys, documented features)
    s.box(-8.5,6.5,7.5,9.5,0.25,0.5,mat="trim")  # gallery deck, pulled inside footprint
    s.roof_shed_v(-8.5,6.5,7.5,9.5,3.95,3.4,over=0.2)  # raised/open gallery roof
    for i in range(6): s.box(-8.68+15*i/5,-8.32+15*i/5,9.07,9.43,0.5,3.45,mat="trim")  # six box columns
    s.rail(((-8.5,9.4),(-2.1,9.4)),0.5,1.35,n=8)
    s.rail(((0.1,9.4),(6.5,9.4)),0.5,1.35,n=8)
    s.steps(((-8.5,9.5),(6.5,9.5)),0.5,w=2.4,top=0.5,n=3)
    for u in (-7,-4,2,5):  # shutters flanking the five-bay sash, both floors
        for dx in (-1.02,0.72):
            s.box(u+dx,u+dx+0.3,7.5,7.58,0.9,3.0,mat="accent")
            s.box(u+dx,u+dx+0.3,7.5,7.58,4.1,5.9,mat="accent")
    s.win(F,0.462,0.34,0.9,2.6); s.win(F,0.538,0.34,0.9,2.6)  # door sidelights
    s.box(-1.85,-0.15,7.5,7.58,2.65,3.05,mat="accent")  # transom
    s.box(-8.75,-7.65,2.45,3.55,0,4.6,mat="accent"); s.box(5.65,6.75,2.45,3.55,0,4.6,mat="accent")  # chimney shoulders
    s.chimney(-8.2,3,6.4,8.8,0.8,mat="accent")
    s.chimney(6.2,3,6.4,8.8,0.8,mat="accent")
    s.band(-8.5,6.5,-1.5,7.5,6.050000000000001,6.3500000000000005,mat="trim",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
