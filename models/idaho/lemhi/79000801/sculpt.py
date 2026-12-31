#!/usr/bin/env python3
"""Episcopal Church of the Redeemer (79000801), 1st, North, and Fulton Sts., Salmon, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
One-story rustic stone church, rectangular nave two gabled entry bays at right angles, Gothic openings stained glass, Celtic crosses on roofs, cedar shake gable, large south window tracery, four west lancets. Photo front from southeast.
MATCH: Name identity ccfb0383 'Episcopal Church-Redeemer' name-sim0.88 area162.8m2 h6.3 dist107.7m point displaced; rejected nearest f75b2088 courthouse footprint dist19m. Flagged point-offset. GERS ccfb0383-30c4-42f1-aa81-260947cec52d v2, score 21.9, dist 107.7m, area 162.8m2, Overture 2026-12-16.0.
Frame: u width 9.43m at 243.4deg, v depth 17.34m, front facade at +v; eave 4.6m total 8.4m from nomination form/photo proportion.
Anchor = footprint ring vertex-mean (-113.901340150,45.178930975), never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000801"; NAME="Episcopal Church of the Redeemer"; GERS="ccfb0383-30c4-42f1-aa81-260947cec52d"
ANG=243.35; EAVE=4.6; TOTAL=8.4; W=9.43; D=17.34
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-113.901340150,45.178930975)
FOOTPRINTS=[
 {'gersId': 'ccfb0383-30c4-42f1-aa81-260947cec52d', 'version': 2, 'outline': [[-113.9012145, 45.1789339], [-113.9014113, 45.179004], [-113.9014658, 45.1789281], [-113.901269, 45.1788579], [-113.9012145, 45.1789339]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000950b957fad795cc0a752584ee7964640ac6f05b9b0795cc035ed629ae9964640995d9c9db1795cc0efeab01de796464083f92b64ae795cc0cc90cfd0e4964640950b957fad795cc0a752584ee7964640",-113.901340150,45.178930975)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6: narrower nave, entry bays project clearly with own gables,
    # dark stained-glass lancets, tracery = tall light + side lights + rose disc.
    NW=W2*0.62  # nave half-width; entry bays project 1.8m to +-W2
    s.walls(-NW,NW,-D2,D2,0,EAVE)
    s.roof_gable(-NW,NW,-D2,D2,EAVE,TOTAL-0.6,axis='v',over=0.35)
    s.walls(NW,W2,-1.6,6.8,0,4.0)       # gabled entry bay, +u side
    s.roof_gable(NW,W2,-1.6,6.8,4.0,6.35,axis='u',over=0.3)
    s.walls(-W2,-NW,-5.2,2.6,0,3.8)     # second entry bay at right angles, -u side
    s.roof_gable(-W2,-NW,-5.2,2.6,3.8,5.95,axis='u',over=0.3)
    for a,b,v in ((NW,W2,6.8),(-W2,-NW,-5.2)):  # barge/trim bands on entry gables
        s.box(a-0.08,b+0.08,v-0.05,v+0.18,3.55,3.85,mat='trim')
    fr=((-NW,D2),(NW,D2)); bk=((NW,-D2),(-NW,-D2))
    s.win(fr,0.5,2.5,0.9,4.45,'gothic',mat='roof')   # large south tracery window
    for t in (0.28,0.72): s.win(fr,t,0.62,1.1,3.55,'gothic',mat='roof')  # side lights
    s.win(fr,0.5,0.95,3.35,4.3,'disc',mat='roof')    # rose/tracery disc
    for u in (-0.42,0.42): s.box(u-0.07,u+0.07,D2,D2+0.16,0.9,3.6,mat='trim')  # mullions
    s.win(bk,0.5,1.6,1.0,4.0,'gothic',mat='roof')
    for t in (0.3,0.7): s.win(bk,t,0.6,1.2,3.3,'gothic',mat='roof')
    for seg,ts in ((((-NW,-D2),(-NW,D2)),(0.07,0.16,0.74,0.88)),(((NW,D2),(NW,-D2)),(0.05,0.68,0.8,0.92))):
        for t in ts: s.win(seg,t,0.95,1.1,3.85,'gothic',mat='roof')  # four lancets/side
    s.win(((W2,-1.6),(W2,6.8)),0.5,1.3,0.12,3.05,'gothic',mat='roof')
    s.win(((-W2,2.6),(-W2,-5.2)),0.5,1.2,0.12,2.9,'gothic',mat='roof')
    s.win(((NW,6.8),(W2,6.8)),0.5,0.9,1.15,3.2,'gothic',mat='roof')
    s.win(((-W2,-5.2),(-NW,-5.2)),0.5,0.9,1.15,3.05,'gothic',mat='roof')
    s.win(((W2,6.8),(W2,-1.6)),0.16,0.8,1.2,3.1,'gothic',mat='roof')
    s.win(((-W2,-5.2),(-W2,2.6)),0.84,0.8,1.2,3.0,'gothic',mat='roof')
    for cu,cv,top in ((0,D2-0.15,TOTAL+0.3),(W2-0.25,2.6,6.95),(-W2+0.25,-1.3,6.55)):
        s.box(cu-0.09,cu+0.09,cv-0.09,cv+0.09,top-1.05,top,mat='trim')  # Celtic crosses
        s.box(cu-0.4,cu+0.4,cv-0.08,cv+0.08,top-0.42,top-0.22,mat='trim')
    s.band(-NW,NW,-D2,D2,0,0.55,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
