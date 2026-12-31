#!/usr/bin/env python3
"""Laituri, Gust, Homestead (82000368), NE of Lake Fork off Pearson Rd., Lake Fork, Idaho.
Evidence read/viewed: Hewn-log home approx. 16x30 ft, fourteen logs high, board gables (horizontal milled boards), door on south end, windows on west and north walls, attic door in south gable, east wall cut away for garage use, rock foundation, corrugated-metal roof. Photo: steep metal gable, south gable door with attic door above, boarded west windows, protruding partition ends.
MATCH: REJECTED top candidate (score 39.1, 281.6 m2, 20x15.4 m merged/modern block at 0.9 m) as wrong building on documented-size evidence. Chosen second candidate score 29.9, dist 10.1 m, area 55.3 m2, 5.7x9.7 m vs documented 4.9x9.1 m, long axis N-S matching south-end door. Assumptive match, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg, W=5.7m D=9.7m (documented/footprint dimensions above).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000368"; NAME='Laituri, Gust, Homestead'; GERS="dad6b351-1d38-499c-b2b8-270e334a5c77"
ANG=0; EAVE=2.9; TOTAL=5.7; W=4.9; D=9.1  # Stage-5: documented 16x30ft inset in assumptive outline
WALL=[0.4, 0.3, 0.21, 1]; ROOF=[0.58, 0.57, 0.54, 1]; ACCENT=[0.58, 0.47, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-116.07917219999999,44.8611552)
FOOTPRINTS=[
 {'gersId': 'dad6b351-1d38-499c-b2b8-270e334a5c77', 'version': 4, 'outline': [[-116.079201, 44.86112], [-116.079129, 44.86112], [-116.079129, 44.861208], [-116.079201, 44.861208], [-116.079201, 44.86112]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000df3312a111055dc03cf71e2e396e464092ca147310055dc03cf71e2e396e464092ca147310055dc0db8651103c6e4640df3312a111055dc0db8651103c6e4640df3312a111055dc03cf71e2e396e4640",-116.07917219999999,44.8611552)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    # Stage-5: east wall cut away for garage use -- open east side with
    # corner/partition posts, header beam, floor slab, partition visible.
    s.walls(-W2,W2,-D2,D2,0,EAVE,sides='NSW')
    for h in (0.6,1.15,1.7,2.25):
     s.seg((-W2,D2),(-W2,-D2),h,h+0.09,mat='accent',off=0.035)
     s.seg((-W2,-D2),(W2,-D2),h,h+0.09,mat='accent',off=0.035)
     s.seg((W2,D2),(-W2,D2),h,h+0.09,mat='accent',off=0.035)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.4,gable='accent')
    s.box(-W2,W2,-D2,D2,0,0.16,mat='roof')  # garage floor slab
    s.seg((-W2,0),(W2,0),0,EAVE,mat='wall')  # hewn-log partition, seen through opening
    for v in (-D2,0,D2): s.box(W2-0.14,W2+0.14,v-0.14,v+0.14,0,EAVE,mat='accent')
    s.box(W2-0.13,W2+0.13,-D2,D2,2.52,EAVE,mat='accent')  # header over cut-away
    s.win(((-W2,-D2),(W2,-D2)),0.62,1.0,0.1,2.15,'door')
    s.win(((-W2,-D2),(W2,-D2)),0.62,0.85,3.15,4.55,'door')
    for t in (0.3,0.62): s.win(((-W2,D2),(-W2,-D2)),t,0.85,1.05,2.25,mat='roof')
    s.win(((W2,D2),(-W2,D2)),0.5,0.85,1.05,2.25,mat='roof')
    for u,v in ((-W2,-D2),(-W2,D2)): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,mat='accent')
    s.box(-W2-0.28,-W2+0.02,-0.14,0.14,0,EAVE,mat='accent')  # partition end through west wall
    s.band(-W2,W2,-D2,D2,0.0,0.35,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 5.7m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
