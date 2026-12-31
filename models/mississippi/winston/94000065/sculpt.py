#!/usr/bin/env python3
"""Masonic Hall, Old (94000065), 311 W. Park St., Louisville.
Evidence: Two-story frame side-gabled Greek Revival Masonic hall, five-bay main facade divided by monumental pilasters, 9/9 double-hung windows, central double-leaf entry, pedimented east gable with stone tympanum, full entablature, 1965 one-story full-width porch with brick deck, Doric columns on brick pedestals and hip roof; former steeple removed. Photos 1-2 viewed.
MATCH: score 31.0, nearest footprint dist 9.0 m, area 262.6 m2; assumptive nearest flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 0deg, +v toward front (90deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 0, 19, 13, 6.8, 'gable_u')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='94000065'; NAME='Masonic Hall, Old'; GERS='675ab77e-3019-42cc-94fd-15d5393677e3'
ANG=0; EAVE=6.8; TOTAL=8.0; W=19; D=13
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-89.0561857,33.1220592)
FOOTPRINTS=[
 {'gersId': '675ab77e-3019-42cc-94fd-15d5393677e3', 'version': 4, 'outline': [[-89.0562889, 33.121997], [-89.0560798, 33.1220001], [-89.0560824, 33.1221214], [-89.0562915, 33.1221183], [-89.0562889, 33.121997]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000002e28c23c9a4356c0e59a02999d8f4040d7bdbacf964356c0ebcd03b39d8f40406578a2da964356c024928daca18f4040bde2a9479a4356c01e5f8c92a18f40402e28c23c9a4356c0e59a02999d8f4040',-89.0561857,33.1220592)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-9.5,9.5,-6.5,6.5,0,6.8)
    s.roof_gable(-9.5,9.5,-6.5,6.5,6.8,8.0,axis='u',over=0.35)  # Stage-5: shallow side-gable pitch per photo
    # Openings/features (bay rhythm from nomination/photos)
    F=((-9.5,6.5),(9.5,6.5)); Bk=((9.5,-6.5),(-9.5,-6.5))
    Lf=((-9.5,-6.5),(-9.5,6.5)); Rt=((9.5,6.5),(9.5,-6.5))
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if abs(t-0.5)<0.01: s.win(F,t,1.5,0.15,2.6,"door")
        else: s.win(F,t,0.98,0.8,3.3,'rect')  # tall 9/9 sash
    for t in [0.167, 0.5, 0.833]:
        s.win(Lf,t,0.95,0.90,3.20,'rect'); s.win(Rt,t,0.95,0.90,3.20,'rect')
        s.win(Bk,t,0.95,0.90,3.20,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        s.win(F,t,0.98,4.1,6.1,'rect')
    for t in [0.167, 0.5, 0.833]:
        s.win(Lf,t,0.95,4.30,6.30,'rect'); s.win(Rt,t,0.95,4.30,6.30,'rect')
        s.win(Bk,t,0.95,4.30,6.30,'rect')
    # Details (porch, chimneys, documented features)
    s.box(-9.5,9.5,6.5,9.1,0.25,0.5,mat="trim")  # porch deck
    s.roof_shed_v(-9.5,9.5,6.5,9.1,3.75,3.15,over=0.2,mat="trim")  # lightened 1965 porch hip, lower windows read
    s.roof_shed_u(-9.5,-8.2,6.5,9.1,3.15,3.75,over=0.15,mat="trim"); s.roof_shed_u(8.2,9.5,6.5,9.1,3.75,3.15,over=0.15,mat="trim")
    for i in range(7):
        u=-9.5+19*i/6
        s.box(u-0.3,u+0.3,8.55,9.15,0.5,1.15,mat="accent")  # brick pedestal
        s.column(u,8.85,1.15,3.3,0.18)  # Doric column
    s.rail(((-9.5,8.95),(-1.1,8.95)),0.5,1.35,n=8)
    s.rail(((1.1,8.95),(9.5,8.95)),0.5,1.35,n=8)
    s.steps(((-9.5,9.1),(9.5,9.1)),0.5,w=2.4,top=0.5,n=3)
    s.band(-9.5,9.5,-6.5,6.5,6.28,6.8,mat="trim",off=0.13)  # full entablature
    for u in (-9.28,-5.7,-1.9,1.9,5.7,9.28): s.box(u-0.23,u+0.23,6.5,6.74,0,6.28,mat="trim")  # monumental pilasters, five bays
    for v in (-3.9,0,3.9): s.box(9.5,9.74,v-0.23,v+0.23,0,6.28,mat="trim")  # east pedimented-gable pilasters
    s.steps(((-9.5,6.5),(9.5,6.5)),0.5,w=2.6,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
