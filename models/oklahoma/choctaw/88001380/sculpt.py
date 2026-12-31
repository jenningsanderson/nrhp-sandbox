#!/usr/bin/env python3
"""Speer School (88001380), Off US 271 E on a county road, Hugo.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). ca.1936 WPA Speer School, two-room single story rectangular 60x30 ft, undressed uncoursed native sandstone, hipped roof with gable over frontal centrally placed recessed two-door entryway, rear classroom windows reach eaves, front wooden sash by twos, concrete sills. Photo caption front NW view (photo sheet viewed).
MATCH: Score 33.0 dist 7.0 m area 220 m2 vs documented 167 m2, bbox 22.6x9.7 m vs 18.3x9.1 m; nearest <=25 m assumptive, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.9deg, u -11.3..11.3 m, v -4.9..4.9 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001380"; NAME="Speer School"; GERS="c0480227-0ba5-460e-aaab-e6f4c335b8cc"
ANG=0.90; EAVE=3.3; TOTAL=5.4; W=22.6; D=9.7
U0=-11.30; U1=11.30; V0=-4.86; V1=4.86
WALL=[0.55, 0.44, 0.35, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-95.54833965,34.11364640)
FOOTPRINTS=[
 {'gersId': 'c0480227-0ba5-460e-aaab-e6f4c335b8cc', 'version': 4, 'outline': [[-95.5484614, 34.1136008], [-95.5482162, 34.113604], [-95.5482179, 34.113692], [-95.5484631, 34.1136888], [-95.5484614, 34.1136008]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009307d8fd19e357c0546694788a0e4140cb8866f915e357c0ef586c938a0e41403ce5870016e357c08ee89e758d0e41400564f9041ae357c0f3f5c65a8d0e41409307d8fd19e357c0546694788a0e4140",-95.54833965,34.11364640)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: modelled at documented 60x30 ft centred in the too-long
    # footprint; front sash-by-twos flanking recessed two-door entry under
    # its gable, rear windows to eaves, concrete sills.
    s=UVSculptor(PTS,T,_th)
    A,B,C,D=-9.15,9.15,-4.55,4.55
    F1=((A,D),(B,D)); B1=((B,C),(A,C)); Lf1=((A,D),(A,C)); Rt1=((B,C),(B,D))
    s.walls(A,B,C,D,0,3.3)
    s.roof_hip(A,B,C,D,3.3,5.4,3.6,over=0.4)
    for u in (-6.4,-5.1,5.1,6.4):
        t=(B-u)/(B-A); s.win(B1,t,0.95,1.15,2.75)
    for t in (0.14,0.3,0.5,0.7,0.86): s.win(F1,t,1.25,0.95,3.18)
    s.win(B1,0.5,1.9,0.15,2.85,'door')
    s.win(Lf1,0.5,1.0,1.15,2.75); s.win(Rt1,0.5,1.0,1.15,2.75)
    s.band(A,B,C,D,1.0,1.15,mat='trim',off=0.08)
    s.band(A,B,C,D,0,0.5,mat='trim',off=0.07)
    s.box(-1.85,-1.55,C-1.5,C,0,2.95,mat='wall'); s.box(1.55,1.85,C-1.5,C,0,2.95,mat='wall')
    s.roof_gable(-1.85,1.85,C-1.5,C,2.95,4.2,axis='v',over=0.18)
    s.column(-1.45,C-1.28,0,2.95,0.19,mat='wall'); s.column(1.45,C-1.28,0,2.95,0.19,mat='wall')
    for u,v in [(A,C),(A,D),(B,C),(B,D)]:
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,3.3,mat='wall')
    s.steps(B1,0.5,w=2.4,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.4m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
