#!/usr/bin/env python3
"""US Post Office and Federal Courthouse (94001509), Jct. of Fourth and Choctaw Sts., SW corner, Chickasha.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). Italian Renaissance Revival US Post Office/Courthouse: grey limestone, raised first floor over daylight basement plus 2nd/3rd/attic, monumental two-story columns flanked by Tuscan pilasters on front, arched windows, hipped red clay tile roof, bracketed cornice, wrought-iron balconets, entrance lanterns, large brick chimney north end. Photos viewed (east front colonnade).
MATCH: score 36.2 dist 3.8m area 651.7 name 'Chickasha City Hall' (current use of this building), margin 21; h14.36 corroborates; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 18.9m, v north depth 35.2m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001509"; NAME="US Post Office and Federal Courthouse"; GERS="fdc59a06-e801-498f-bbc1-4778f7c5e394"
ANG=0; EAVE=12.8; TOTAL=16.2; W=18.9; D=35.2
WALL=[0.72, 0.7, 0.66, 1]; ROOF=[0.55, 0.28, 0.2, 1]; ACCENT=[0.3, 0.3, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-97.93715158,35.05208998)
FOOTPRINTS=[
 {'gersId': 'fdc59a06-e801-498f-bbc1-4778f7c5e394', 'version': 2, 'outline': [[-97.9370687, 35.0522162], [-97.9372728, 35.0522176], [-97.9372759, 35.0519006], [-97.9370718, 35.0518993], [-97.9370687, 35.0522162]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bc26ffeef87b58c023a93b05af8641408bdb0d47fc7b58c04723fa10af8641400e750e54fc7b58c047d2c9ada48641403fc0fffbf87b58c0b817e2a2a4864140bc26ffeef87b58c023a93b05af864140",-97.93715158,35.05208998)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=6,over=0.6)
    s.box(-W2-0.2,W2+0.2,-D2-0.2,D2+0.2,0,1.6,mat='trim')
    #STAGE2
    for i in range(7):
        t=(i+0.5)/7; s.win(Rt,t,1.5,2.2,5.6,'arch'); s.win(Rt,t,1.3,7.0,10.6); s.win(Rt,t,1.1,11.0,12.3)
        s.win(Lf,t,1.4,2.2,5.6,'arch'); s.win(Lf,t,1.3,7.0,10.6)
    for t in (.25,.5,.75): s.win(F,t,1.4,2.2,5.6,'arch'); s.win(Bk,t,1.4,2.2,5.6,'arch'); s.win(F,t,1.2,7.0,10.6)
    s.win(Rt,0.5,2.2,1.6,5.2,'door')
    #STAGE3
    for i in range(6):
        v=-D2+3+i*((D-6)/5); s.column(W2+0.85,v,1.6,11.2,0.42)
    s.box(W2,W2+1.3,-D2,D2,11.2,12.0,mat='trim'); s.band(-W2,W2,-D2,D2,12.2,12.8,mat='trim',off=0.22)
    s.brackets(Rt,12.2,n=13); s.steps(Rt,0.5,w=4,top=1.6,n=6); s.chimney(0,D2-3,14.5,17.4,1.5)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.8m/total 16.2m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
