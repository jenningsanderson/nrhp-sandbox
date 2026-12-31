#!/usr/bin/env python3
"""McElroy-Hoye House (100003952), 400 E. Church St., Newton.
Evidence: c.1870 one-story side-gabled planter's cottage, Greek Revival/Italianate, double-pile center hall, full-width undercut front gallery on six boxed columns with balustrade, five-bay symmetrical facade, floor-length front windows, transverse-gabled rear kitchen wing giving L form, asphalt shingle roof. Section 7 + exterior photo in Text PDF viewed (Photos PDF not digitized separately).
MATCH: score 90.0 point-in-footprint, area 429.5 m2 incl kitchen wing. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 180deg, +v toward front (270deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 6, 21, 11, 4.4, 'gable_u'), (7, -6, 9, 14, 4.0, 'gable_v')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='100003952'; NAME='McElroy-Hoye House'; GERS='6cf79d1b-8210-4461-af18-8b369908cd1e'
ANG=180; EAVE=4.4; TOTAL=7.4; W=21; D=11
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.55, 0.38, 0.28, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-89.1589666,32.3212834)
FOOTPRINTS=[
 {'gersId': '6cf79d1b-8210-4461-af18-8b369908cd1e', 'version': 4, 'outline': [[-89.1590415, 32.3213531], [-89.159122, 32.3211845], [-89.1589398, 32.3211224], [-89.1588332, 32.3213455], [-89.1589186, 32.3213746], [-89.1589446, 32.3213201], [-89.1590415, 32.3213531]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000003c4d66bc2d4a56c0ef7b2f1922294040be840a0e2f4a56c0b6bddd921c29404019c2d6112c4a56c0ab01ef891a29404038e1b9522a4a56c0bf9b6ed921294040796eebb82b4a56c0ee618acd222940400db8f8252c4a56c013865c04212940403c4d66bc2d4a56c0ef7b2f1922294040',-89.1589666,32.3212834)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-10.5,10.5,0.5,11.5,0,4.4)
    s.roof_gable(-10.5,10.5,0.5,11.5,4.4,7.4,axis='u',over=0.35)
    s.walls(2.5,11.5,-13.0,1.0,0,4.0)
    s.roof_gable(2.5,11.5,-13.0,1.0,4.0,6.2,axis='v',over=0.35)
    # Openings/features (bay rhythm from nomination/photos)
    F=((-10.5,11.5),(10.5,11.5)); Bk=((10.5,0.5),(-10.5,0.5))
    Lf=((-10.5,0.5),(-10.5,11.5)); Rt=((10.5,11.5),(10.5,0.5))
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if abs(t-0.5)<0.01: s.win(F,t,1.5,0.15,2.6,"door")
        else: s.win(F,t,1.15,0.35,3.65,'rect')  # floor-length front windows
    for t in [0.167, 0.5, 0.833]:
        s.win(Lf,t,0.95,0.90,3.90,'rect'); s.win(Rt,t,0.95,0.90,3.90,'rect')
        s.win(Bk,t,0.95,0.90,3.90,'rect')
    for t in [0.25, 0.5, 0.75]:  # Stage-5: kitchen wing fenestrated on both sides and rear
        s.win(((11.5,-13.0),(11.5,1.0)),t,0.95,1.0,3.1); s.win(((2.5,1.0),(2.5,-13.0)),t,0.95,1.0,3.1)
    s.win(((11.5,-13.0),(2.5,-13.0)),0.3,0.95,1.0,3.1); s.win(((11.5,-13.0),(2.5,-13.0)),0.72,1.1,0.15,2.5,"door")
    # Details (porch, chimneys, documented features)
    s.box(-10.5,10.5,11.5,14.1,0.25,0.5,mat="trim")  # porch deck
    s.roof_shed_v(-10.5,10.5,11.5,14.1,4.35,3.95,over=0.2)  # Stage-5: truly undercut gallery under main-roof slope, no hiding slab
    for i in range(6): s.box(-10.68+21*i/5,-10.32+21*i/5,13.67,14.03,0.5,4.0,mat="trim")  # six boxed columns
    s.rail(((-10.5,13.95),(-1.1,13.95)),0.5,1.35,n=8)
    s.rail(((1.1,13.95),(10.5,13.95)),0.5,1.35,n=8)
    s.steps(((-10.5,14.1),(10.5,14.1)),0.5,w=2.4,top=0.5,n=3)
    s.chimney(-9.8,6,3.8,8.7,0.95,mat="roof"); s.chimney(9.8,6,3.8,8.7,0.95,mat="roof")  # tall brick stacks
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
