#!/usr/bin/env python3
"""Rock Island Depot (85000699), Chickasha Ave., Chickasha.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). Rock Island Depot: long rectangular N-S plan crossed by waiting room projecting west ~30ft and east ~3ft, Spanish clay tile hipped+gabled roofs, stucco over brick with quartz aggregate, belt course, huge arched east/west waiting-room entrances with three single doors each, terra-cotta ornament, fluted stone ribbon, parapet gable ends. Photos viewed.
MATCH: score 115 point-in + name-sim 1.00, area 690, 24.6x50.7m cross plan fits. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 24.6m, v north depth 50.7m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000699"; NAME="Rock Island Depot"; GERS="75c28595-e722-4e24-86f5-02665dffce91"
ANG=0; EAVE=5.2; TOTAL=8.6; W=24.6; D=50.7
WALL=[0.76, 0.68, 0.58, 1]; ROOF=[0.58, 0.3, 0.22, 1]; ACCENT=[0.45, 0.25, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-97.93233447,35.05190356)
FOOTPRINTS=[
 {'gersId': '75c28595-e722-4e24-86f5-02665dffce91', 'version': 1, 'outline': [[-97.9323, 35.0521409], [-97.932429, 35.0521137], [-97.9323651, 35.0519084], [-97.9324395, 35.051895], [-97.932398, 35.0517612], [-97.9323195, 35.0517789], [-97.9322899, 35.0516822], [-97.9321692, 35.0517108], [-97.9323, 35.0521409]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e4839ecdaa7b58c05a24928dac864140e335afeaac7b58c0379666a9ab864140a21babdeab7b58c0a03138efa4864140e97fb916ad7b58c0b8e9cf7ea4864140c636a968ac7b58c0d2996a1ca0864140147b681fab7b58c0ba0fe5b0a086414008b941a3aa7b58c08664b7859d864140aa1501a9a87b58c0cd6ca1759e864140e4839ecdaa7b58c05a24928dac864140",-97.93233447,35.05190356)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-6,6,-D2,D2,0,4.6); s.roof_hip(-6,6,-D2,D2,4.6,6.8,inset=5,over=0.5)
    s.walls(-W2,7.5,-7,7,0,6.2); s.roof_gable(-W2,7.5,-7,7,6.2,TOTAL,axis='u',over=0.5)
    #STAGE2
    for v in (-20,-15,-10,10,15,20):
        s.win(((6,v-2),(6,v+2)),0.5,1.2,1.2,3.4,'arch'); s.win(((-6,v-2),(-6,v+2)),0.5,1.2,1.2,3.4,'arch')
    for t in (.38,.5,.62):
        s.win(((7.5,-7),(7.5,7)),t,1.3,0.2,3.2,'door'); s.win(((-W2,7),(-W2,-7)),t,1.3,0.2,3.2,'door')
    s.win(((7.5,-7),(7.5,7)),0.5,5.5,3.4,6.0,'arch'); s.win(((-W2,7),(-W2,-7)),0.5,5.5,3.4,6.0,'arch')
    #STAGE3
    s.band(-6,6,-D2,D2,3.5,3.85,mat='trim',off=0.12); s.band(-W2,7.5,-7,7,5.7,6.15,mat='trim',off=0.14)
    s.box(-W2-0.2,-W2+1.2,-7,7,6.2,7.4,mat='wall'); s.box(6.3,7.7,-7,7,6.2,7.4,mat='wall')
    s.chimney(-3,10,6.0,8.2,0.9)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
