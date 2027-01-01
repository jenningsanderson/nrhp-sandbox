#!/usr/bin/env python3
"""Canadian National Railways Depot (05000809), 420 N Main Ave, Baudette.
Evidence: NPS nomination Section 7 (5pp) + Photos PDF viewed (west end).
1923 cream brick + limestone, 104ft long parallel to tracks x 28.5ft wide,
primary hipped roof, deep bracketed eave on north track facade (11 knee
braces + corner braces), central cross-gable second story with hipped roof,
triangular pediments N/S with diamond limestone inset, 3 windows each gable,
three-sided central bay north, limestone water table ~4ft, BAUDETTE signs
E/W ends, brick chimney NE of upper story, many functional doors/windows.
MATCH (assumptive, identity held): nearest candidate 20.7m, score 19.3,
427.1m2, 35.3x12.0m rectangle parallel to tracks; modelled at documented
31.7x8.7m centred in footprint (footprint includes platform/eaves, too-big).
Frame: u along tracks ENE (22.1deg), v to north/track facade; W=31.7 D=8.7.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000809"; NAME="Canadian National Railways Depot"; GERS="2ba01e1e-ed4c-4752-a67a-cfdd9c03679b"
ANG=22.1; EAVE=4.3; TOTAL=9.8; W=31.7; D=8.7; CU=0.0; CV=0.0
WALL=[0.76, 0.68, 0.55, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.18, 0.19, 0.21, 1]; TEXTURE="brick"
ANCHOR=(-94.6001497, 48.71604425)
FOOTPRINTS=[
 {'gersId': '2ba01e1e-ed4c-4752-a67a-cfdd9c03679b', 'version': 2, 'outline': [[-94.5999588, 48.7161548], [-94.6004032, 48.7160342], [-94.6003406, 48.7159337], [-94.5998962, 48.7160543], [-94.5999588, 48.7161548]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a23c98b965a657c0cc6fe2f5aa5b48407b1a8b016da657c0a5e83702a75b484081ddfafa6ba657c059cd29b7a35b4840a9ff07b364a657c08154d4aaa75b4840a23c98b965a657c0cc6fe2f5aa5b4840",-94.6001497,48.71604425)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # model centre offset from anchor (merged footprints)
W2=W/2; D2=D/2
# segments about model centre; F=+v face, Bk=-v, Lf=-u, Rt=+u
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,6.5,inset=5.0,over=0.55)
    s.walls(-5.6,5.6,-D2,D2,EAVE,7.7)  # central cross-gable second story
    s.roof_gable(-5.6,5.6,-D2,D2,7.7,TOTAL,axis='v',over=0.5)
    s.roof_shed_v(-W2,W2,D2-0.4,D2+1.9,5.15,4.35,over=0.1)  # deep north platform eave
    # Stage 2: openings/features
    # north track facade, east(customs) to west(freight) per Section 7
    for t in (0.06,0.16,0.30,0.70,0.82,0.94):
        s.win(F,t,1.25,1.35,3.3)
    for t in (0.11,0.24,0.38,0.62,0.76,0.89):
        s.win(F,t,1.05,0.15,2.9,'door')
    s.win(F,0.5,1.9,1.2,3.35)  # office bay centre window (bay in stage 3)
    for t in (0.08,0.22,0.36,0.64,0.78,0.92):
        s.win(Bk,t,1.15,1.35,3.3)
    for t in (0.15,0.45,0.55,0.85):
        s.win(Bk,t,1.05,0.15,2.9,'door')
    for t in (0.36,0.5,0.64):  # upper gable windows N and S
        s.win((( -5.6,D2),(5.6,D2)),t,1.05,5.6,7.35)
        s.win(((5.6,-D2),(-5.6,-D2)),t,1.05,5.6,7.35)
    s.win(Rt,0.5,1.1,0.15,2.95,'door'); s.win(Rt,0.22,1.0,1.35,3.2); s.win(Rt,0.78,1.25,1.35,3.2)
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,1.0,1.5,3.2)  # west end three square windows
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0,1.22,mat='trim',off=0.09)  # limestone water table
    s.prism([(-1.5,D2),(1.5,D2),(0.95,D2+0.95),(-0.95,D2+0.95)],0.9,3.6,mat='wall',cap='roof')  # 3-sided office bay
    s.brackets(F,4.35,n=11)  # massive knee braces, north eave
    s.box(-W2-0.06,-W2+0.02,-1.7,1.7,3.55,4.15,mat='accent')
    s.box(W2-0.02,W2+0.06,-1.7,1.7,3.55,4.15,mat='accent')  # BAUDETTE sign boards E/W, lettering not modelled
    s.chimney(4.3,1.6,7.6,9.9,0.75)  # NE brick chimney of upper story
    s.win((( -5.6,D2+0.03),(5.6,D2+0.03)),0.5,0.65,8.15,8.95,'disc')  # diamond inset approx N
    s.win(((5.6,-D2-0.03),(-5.6,-D2-0.03)),0.5,0.65,8.15,8.95,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m, upper-story ridge 9.8m from photo proportion; Overture height 4.5m is main eave only.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
