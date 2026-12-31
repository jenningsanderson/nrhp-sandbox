#!/usr/bin/env python3
"""Ziemer, Charles, House (86001179), 507 E. Oak St., Kingman.
Evidence: Charles Ziemer House, Neo-Colonial influence cottage, 1 story 32x35ft, wood double-ogee board-and-batten, pyramidal corrugated-metal roof over wood shingles, boxed eaves, 2/2 double-hung early and 1/2 windows, offset entry in porch with original door, recessed porch beveled posts, later concrete porch deck; best example of pyramidal-roof double-ogee house (inventory pp.1-2, photo NE). Text not digitized.
MATCH: chosen idx1 score24.1 d15.9m area209.8 west fitting 507 E Oak address order, named Thomas E. Price Law Offices; top candidate 42002ba5 is duplicate of 86001177 (531 E Oak) rejected. Assumptive, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.7m at 172.1deg, v depth 12.0m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001179"; NAME='Ziemer, Charles, House'; GERS="d6299b12-3109-4d0a-ad70-6ca3fd9b6563"
ANG=172.07; EAVE=3.6; TOTAL=6.8; W=9.8; D=10.7; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="board"
ANCHOR=(-114.05093740,35.19077379)
FOOTPRINTS=[
 {'gersId': 'd6299b12-3109-4d0a-ad70-6ca3fd9b6563', 'version': 2, 'outline': [[-114.0509739, 35.1908263], [-114.0509782, 35.1908012], [-114.0509908, 35.1908026], [-114.0510143, 35.1906644], [-114.0508834, 35.1906496], [-114.05086, 35.1907878], [-114.0508832, 35.1907904], [-114.0508789, 35.1908155], [-114.0509739, 35.1908263]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c65c082843835cc0bcdb06ff6c984140c673113a43835cc0cf04792c6c9841406699ea6e43835cc0f27e37386c98414037887bd143835cc07841e9b06798414032ba72ac41835cc06c7fc234679841402c2b4d4a41835cc0e7bc10bc6b9841409dfa9bab41835cc00432e0d16b9841409de3929941835cc0f2086ea46c984140c65c082843835cc0bcdb06ff6c984140",-114.05093740,35.19077379)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (pyramid roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.pyramid(CU,CV,W/2+0.45,D/2+0.45,EAVE,TOTAL)
    # Stage 2: openings/features on modelled walls (front bays [0.25, 0.78], door t=0.55, 3 side bays/floor)
    s.win(F,0.25,0.95,1.00,2.70,'rect')
    s.win(F,0.78,0.95,1.00,2.70,'rect')
    s.win(Lf,0.25,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.75,0.9,1.00,2.70,'rect')
    s.win(Rt,0.25,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.75,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.55,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.32,3.32,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-3.07,V1+1.75,0.28,3.15,0.13)
    s.column(-1.02,V1+1.75,0.28,3.15,0.13)
    s.column(1.02,V1+1.75,0.28,3.15,0.13)
    s.column(3.07,V1+1.75,0.28,3.15,0.13)
    s.box(-3.57,3.57,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.55,w=2.2,top=0.35,n=2)
    s.chimney(CU+2.5,CV-1,5.4,7.0,0.55)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): model cut to 32x35ft, beveled porch posts, concrete deck, board-and-batten verticals; assumptive footprint remains
    for _u in (-3.07,-1.02,1.02,3.07): s.box(_u-0.2,_u+0.2,V1+1.55,V1+1.95,0.28,3.15,mat='trim')  # beveled recessed-porch posts
    s.box(-3.45,3.45,V1,V1+2.05,0,0.34,mat='accent')  # concrete porch deck
    for _i in range(11):
        _u=U0+0.45+_i*(W-0.9)/10; s.box(_u-0.055,_u+0.055,V1-0.03,V1+0.07,0.45,EAVE,mat='trim')  # double-ogee board-and-batten read
    s.win(F,0.55,1.3,0.2,2.7,'door')  # offset original door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.8m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
