#!/usr/bin/env python3
"""Kendrick Lookout Cabin (87002480), Kaibab National Forest, Pumpkin Center.
Evidence (photos-only, text not digitized): Text not digitized; Photos PDF viewed: small horizontal-log lookout cabin, gable corrugated-metal roof wide overhang, plank door in gable end with wood steps, 6-pane window in long side, metal stovepipe through roof slope, stone/log foundation.
MATCH: Only candidate: 19.9 m2 (4.5x4.4 m) at 23.7 m, score 16.3; cabin size convergence, assumptive <=25 m, no road evidence. GERS 0174a6be-4b42-49bc-8498-8adde811b98c v1 score 16.3 dist 23.7m area 19.9m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 174.20deg (footprint longest edge),
u -2.2..2.2m, v -2.2..2.2m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87002480"; NAME="Kendrick Lookout Cabin"; GERS="0174a6be-4b42-49bc-8498-8adde811b98c"
ANG=174.20; EAVE=2.4; TOTAL=3.6  # stovepipe to 5.7 m is a feature, not roof total
WALL=[0.3, 0.22, 0.16, 1]; ROOF=[0.62, 0.64, 0.65, 1]; ACCENT=[0.2, 0.16, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-111.84648262,35.40820155)
FOOTPRINTS=[
 {'gersId': '0174a6be-4b42-49bc-8498-8adde811b98c', 'version': 1, 'outline': [[-111.8464555, 35.4082195], [-111.8465047, 35.4082236], [-111.8465097, 35.4081836], [-111.8464606, 35.4081795], [-111.8464555, 35.4082195]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003d81b0532cf65bc0740b5d8940b44140429a0c222df65bc04abac1ab40b44140cb4f05372df65bc0bc61365c3fb44140909614692cf65bc0e6b2d1393fb441403d81b0532cf65bc0740b5d8940b44140",-111.84648262,35.40820155)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-2.2,2.2,-1.9,1.9,0,2.4)            # rectangular cabin inset in near-square footprint
    s.roof_gable(-2.2,2.2,-1.9,1.9,2.4,3.6,axis='u',over=0.55)
    return s
def stage2(s):
    # Stage-5 fix: plank door in LONG side near one end, beside 6-pane window (photo).
    F=((-2.2,1.9),(2.2,1.9)); s.win(F,0.20,0.9,0.15,2.05,'door')
    s.win(F,0.52,1.15,1.05,2.05)                # 6-pane window beside door
    Bk=((2.2,-1.9),(-2.2,-1.9)); s.win(Bk,0.5,0.85,1.1,2.0)
    for seg in (((-2.2,1.9),(-2.2,-1.9)),((2.2,-1.9),(2.2,1.9))):
        s.win(seg,0.5,0.65,1.2,1.95)            # small gable-end windows, no gable door
def stage3(s):
    s.column(1.15,0.55,3.0,5.7,0.09,mat='accent')  # tall metal stovepipe through slope
    s.box(0.98,1.32,0.38,0.72,5.62,5.78,mat='accent')  # stovepipe cap
    s.steps(((-2.2,1.9),(2.2,1.9)),0.20,w=1.2,top=0.32,n=2)  # wood steps at long-side door
    s.band(-2.2,2.2,-1.9,1.9,0,0.3,mat='accent',off=0.05)  # log/stone foundation

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.4/total 3.6 m from door/window proportion in photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
