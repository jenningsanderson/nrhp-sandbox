#!/usr/bin/env python3
"""Richmond Town Hall (79000273), NH 32, Richmond. Evidence: NPS nomination Text Section 7 + Photos PDF viewed. 1780 plain white clapboard meetinghouse/town hall 30ft wide x 40ft deep, no steeple, slate roof (1884), two ground windows front(west)+rear(east), three each side, 6/6 sash; circular front window removed, upper side windows removed, center upper front replaced by three-sash unit; privy-woodshed added rear(east). Photo p1 viewed: gable front, central door, tall ground windows, five upper windows, TOWN HALL sign (lettering not modelled). MATCH: CONFIDENT by name: top candidate OSM-named 'Richmond Town Hall' name-sim 1.00 score 30.5 dist 34.5m (NRHP point offset), 149.7m2 incl rear privy-woodshed; main block in footprint ~12x9.5m matches 40x30ft. Rejected nearer ML candidates 360289c7 (174.4m2 L-shape north) and b28dd255 (107.6m2 rectangle SE) - unnamed, wrong position vs named footprint. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 90.0deg. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="79000273"; NAME="Richmond Town Hall"; GERS="23bff921-f204-4fe6-9c85-be4c253e2ec9"
ANG=90.0; EAVE=6.2; TOTAL=10.0
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.268518887,42.762493225)
FOOTPRINTS=[{'gersId': '23bff921-f204-4fe6-9c85-be4c253e2ec9', 'version': 1, 'outline': [[-72.268634, 42.7625619], [-72.2686469, 42.7624778], [-72.2685028, 42.7624659], [-72.2685071, 42.7624376], [-72.2684514, 42.762433], [-72.2684398, 42.7625082], [-72.2684874, 42.7625121], [-72.2684817, 42.7625493], [-72.268634, 42.7625619]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ff25a94c311152c07bd6daa09b614540fe6ac482311152c088765fdf986145409a385e262f1152c059688c7b986145409a4f67382f1152c0d09e268e9761454030e4c74e2e1152c01232906797614540777c201e2e1152c046f762de99614540d698c6e52e1152c0f3261aff99614540c444decd2e1152c03a8b28379b614540ff25a94c311152c07bd6daa09b614540",-72.268518887,42.762493225)
T,_th=uv_transform(ANG)

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(-2.8,7.2,-1.0,10.3,0,EAVE)  # main 30x40ft, west gable front at +v
    s.roof_gable(-2.8,7.2,-1.0,10.3,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(-6.5,1.8,-6.3,-1.0,0,2.9)  # rear privy-woodshed (east, -v)
    s.roof_gable(-6.5,1.8,-6.3,-1.0,2.9,4.1,axis='u',over=0.25)
    return s
def openings(s):
    F=((-2.8,10.3),(7.2,10.3)); Bk=((7.2,-1.0),(-2.8,-1.0))
    Lf=((-2.8,-1.0),(-2.8,10.3)); Rt=((7.2,10.3),(7.2,-1.0))
    s.win(F,0.56,1.05,0.25,2.75,'door')
    for t in (0.20,0.84): s.win(F,t,1.05,1.15,3.55)
    for t in (0.16,0.40,0.52,0.64,0.86): s.win(F,t,0.82,4.25,5.95)
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78): s.win(seg,t,0.95,1.25,3.35)
    for t in (0.30,0.72): s.win(Bk,t,0.95,1.25,3.35)
def refinement(s):
    s.band(-2.8,7.2,-1.0,10.3,0,0.45,mat='accent',off=0.06)
    s.band(-2.8,7.2,-1.0,10.3,5.95,6.2,mat='trim',off=0.08)
    s.box(0.4,4.6,10.32,10.44,6.55,7.05,mat='accent')  # sign board, lettering not modelled
    s.chimney(2.2,-0.2,6.0,8.6,w=0.75,mat='roof')  # 1884 stove chimney near rear
    s.steps(((-2.8,10.3),(7.2,10.3)),0.56,w=1.7,top=0.3,n=2)

def build():
    s=massing(); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 10.0m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
