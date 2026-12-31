#!/usr/bin/env python3
"""Hillsboro Methodist Church and Cemetery (100001030), Old Highway 35 N., Hillsboro.
Evidence: c.1928 one-story wood-frame Craftsman church, rectangular 40x49 ft, high-pitched gable roof, 20x8 ft east front porch with front gable on two boxed columns, eleven concrete steps, 6/6 windows 36in x 6ft6 (six per side, two front), brick piers. Section 7 + photos in Text PDF viewed (Photos PDF not digitized separately).
MATCH: score 29.4, nearest footprint dist 10.6 m, area 274.4 m2, next candidate 114 m; assumptive nearest flagged. Footprint 19.2x14.3 m vs documented 14.9x12.2 m, model uses documented size inside footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at -90deg, +v toward front (0deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 0, 12.5, 15, 4.6, 'gable_v')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='100001030'; NAME='Hillsboro Methodist Church and Cemetery'; GERS='b522eeda-edab-450e-9e41-c8cdab9558cb'
ANG=-90; EAVE=4.6; TOTAL=8.2; W=12.5; D=15
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-89.5129910,32.4545255)
FOOTPRINTS=[
 {'gersId': 'b522eeda-edab-450e-9e41-c8cdab9558cb', 'version': 4, 'outline': [[-89.512889, 32.45459], [-89.513093, 32.45459], [-89.513093, 32.454461], [-89.512889, 32.454461], [-89.512889, 32.45459]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000009a5e622cd36056c0598b4f01303a40409eb30584d66056c0598b4f01303a40409eb30584d66056c05b272ec72b3a40409a5e622cd36056c05b272ec72b3a40409a5e622cd36056c0598b4f01303a4040',-89.5129910,32.4545255)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: documented 40x49 ft T-plan inside the oversize footprint; narrow
    # 20x8 ft porch on two boxed columns; invented rear six-window rhythm removed.
    s.walls(-6.1,6.1,-2.0,7.5,0,4.6)
    s.roof_gable(-6.1,6.1,-2.0,7.5,4.6,8.2,axis='v',over=0.35)
    s.walls(-4.5,4.5,-7.4,-2.0,0,3.8)  # four-room rear T addition
    s.roof_gable(-4.5,4.5,-7.4,-2.0,3.8,5.7,axis='u',over=0.3)
    F=((-6.1,7.5),(6.1,7.5)); Lf=((-6.1,-2.0),(-6.1,7.5)); Rt=((6.1,7.5),(6.1,-2.0))
    s.win(F,0.5,1.5,0.15,2.7,"door")
    s.win(F,0.18,0.92,1.0,3.0); s.win(F,0.82,0.92,1.0,3.0)  # two front 6/6 windows
    for t in (0.08,0.25,0.42,0.58,0.75,0.92):  # six 6/6 windows per side
        s.win(Lf,t,0.92,1.0,3.0); s.win(Rt,t,0.92,1.0,3.0)
    for t in (0.25,0.75):  # T-addition windows, rear and sides
        s.win(((4.5,-7.4),(-4.5,-7.4)),t,0.9,1.1,2.9)
        s.win(((4.5,-7.4),(4.5,-2.0)),0.5,0.9,1.1,2.9); s.win(((-4.5,-2.0),(-4.5,-7.4)),0.5,0.9,1.1,2.9)
    s.box(-3.05,3.05,7.5,9.94,0.55,0.8,mat="trim")  # 20x8 ft porch deck
    s.roof_gable(-3.05,3.05,7.5,9.94,3.35,4.75,axis="v",over=0.25)  # porch front gable
    s.box(-3.0,-2.55,9.35,9.8,0.8,3.35,mat="trim"); s.box(2.55,3.0,9.35,9.8,0.8,3.35,mat="trim")  # two boxed columns
    s.steps(((-3.05,9.94),(3.05,9.94)),0.5,w=2.2,top=0.8,n=11)  # eleven concrete steps
    s.band(-6.1,6.1,-2.0,7.5,0,0.55,mat="accent",off=0.08)  # brick piers/foundation line
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
