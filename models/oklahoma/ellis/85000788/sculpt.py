#!/usr/bin/env python3
"""Carr, George, Ranch House (85000788), NW of Camargo, Camargo.
Evidence read/viewed: NPS nomination Text Section 7 + Photos (in Text PDF where Photos PDF not digitized). Large two-story wooden-log ranch house c.1894, approx 48x37ft, frame hall added south side early-1900s. Photo viewed: main steep shingled gable block, lower gabled wing with massive external stone chimney, smaller brick chimney on main ridge, sparse small windows, weathered log/wood walls.
MATCH: Assumptive nearest 10.0m score30.0 area96.0 L-shaped 11.8x10.5m, next candidate 64.5m; footprint smaller than nomination 48x37ft (165m2) so identity_held / footprint too-small flagged. Rural address, no road match available. GERS f12249b5-851a-437e-9e25-48242cb7f100 v4 score 30.0 dist 10.0m area 96.0m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.8m at 0deg, v depth 10.5m. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000788"; NAME="Carr, George, Ranch House"; GERS="f12249b5-851a-437e-9e25-48242cb7f100"
ANG=0; EAVE=5.6; TOTAL=8.2; W=11.8; D=10.5
WALL=[0.30, 0.20, 0.13, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.15, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-99.385337,36.04204266666667)
FOOTPRINTS=[{'gersId': 'f12249b5-851a-437e-9e25-48242cb7f100', 'version': 4, 'outline': [[-99.385264, 36.042096], [-99.385352, 36.042096], [-99.385352, 36.042031], [-99.385395, 36.042031], [-99.385395, 36.042001], [-99.385264, 36.042001], [-99.385264, 36.042096]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e014562aa8d858c06ea5d76663054240af5c6f9ba9d858c06ea5d76663054240af5c6f9ba9d858c08735954561054240af42ca4faad858c08735954561054240af42ca4faad858c01cb3ec4960054240e014562aa8d858c01cb3ec4960054240e014562aa8d858c06ea5d76663054240",-99.385337,36.04204266666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-1.5,W2,-D2+2.2,D2,0,EAVE)
    s.roof_gable(-1.5,W2,-D2+2.2,D2,EAVE,TOTAL,axis='u',over=0.25)
    s.walls(-W2,0.5,-D2,1.5,0,3.1)
    s.roof_gable(-W2,0.5,-D2,1.5,3.1,5.4,axis='v',over=0.22)
    s.win(((-1.5,-D2+2.2),(W2,-D2+2.2)),0.35,0.9,1.1,2.6); s.win(((-1.5,-D2+2.2),(W2,-D2+2.2)),0.72,1.0,0.15,2.4,'door')
    s.win(((-1.5,-D2+2.2),(W2,-D2+2.2)),0.45,0.85,3.6,5.0)
    s.win(Rt,0.55,0.85,1.2,2.6); s.win(Rt,0.55,0.8,3.8,5.1)
    s.win(((-W2,-D2),(0.5,-D2)),0.55,0.9,0.9,2.3); s.win(((-W2,-D2),(0.5,-D2)),0.82,0.95,0.1,2.2,'door')
    s.win(Lf,0.35,0.8,1.0,2.3)
    for t in (0.3,0.7): s.win(Bk,t,0.9,1.2,2.7); s.win(Bk,t,0.85,3.7,5.1)
    # stage-5: massive stone chimney attached to wing west wall, tapered, dark stone
    s.box(-W2-0.55,-W2+0.45,-2.65,-0.95,0,3.2,mat='accent')
    s.box(-W2-0.42,-W2+0.38,-2.5,-1.1,3.2,6.35,mat='accent')
    s.box(-W2-0.55,-W2+0.5,-2.62,-0.98,6.35,6.55,mat='trim')  # cap
    for i in range(1,12):  # log courses, main block
        s.band(-1.5,W2,-D2+2.2,D2,i*0.46,i*0.46+0.07,mat='accent',off=0.03)
    for i in range(1,7):  # log courses, south hall/wing
        s.band(-W2,0.5,-D2,1.5,i*0.46,i*0.46+0.07,mat='accent',off=0.03)
    s.chimney(1.8,1.2,6.8,8.9,0.75)
    s.band(-1.5,W2,-D2+2.2,D2,2.95,3.12,mat='accent',off=0.05)
    s.steps(((-1.5,-D2+2.2),(W2,-D2+2.2)),0.72,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
