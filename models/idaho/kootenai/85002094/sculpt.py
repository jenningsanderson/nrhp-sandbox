#!/usr/bin/env python3
"""Cougar Gulch School III (85002094), Cougar Gulch Rd., Post Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 21x30ft one-story wood-frame school, shed-roofed rear (south) addition, corrugated metal gable roof, painted clapboard, shingled gable ends with figure-four brackets, open eaves exposed rafters, boarded window bank over half of east facade, front porch removed, brick chimney offset back from north ridge, small boarded attic opening centered in front gable above five-panel door. Photo from northeast.
MATCH: top candidate score29.5 dist10.5m area96.8m2 bbox8.8x11.3m fits documented school+rear addition; same point/candidate also listed for McGuires School (85002098, 50x60ft stone) which it cannot be, so identity assigned here by size/form convergence. Candidate 6facb8a7-2236-4c95-acbf-505974a5b948 v4 score29.5 dist10.5m area96.8m2.
Anchor = footprint ring vertex-mean [-116.92226897999998, 47.63668018], never NRHP point. Frame u at 90deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002094"; NAME="Cougar Gulch School III"; GERS="6facb8a7-2236-4c95-acbf-505974a5b948"
ANG=90; EAVE=3.4; TOTAL=6.0
WALL=[0.93, 0.93, 0.91, 1]; ROOF=[0.62, 0.64, 0.65, 1]; ACCENT=[0.55, 0.52, 0.48, 1]; TEXTURE="clapboard"
ANCHOR=(-116.92226897999998,47.63668018)
FOOTPRINTS=[{'gersId': '6facb8a7-2236-4c95-acbf-505974a5b948', 'version': 4, 'outline': [[-116.9223143, 47.6366393], [-116.922199, 47.6366403], [-116.922201, 47.6367415], [-116.9223163, 47.6367405], [-116.9223143, 47.6366393]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000085c88e32073b5dc0966c86657dd14740da59f44e053b5dc067e8e96d7dd14740aad55757053b5dc0c440d7be80d147405644f23a073b5dc0f4c473b680d1474085c88e32073b5dc0966c86657dd14740",-116.92226897999998,47.63668018)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-1,6.8,-5.1,3.5,0,EAVE); s.roof_gable(-1,6.8,-5.1,3.5,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(-4.5,-1,-4.6,3.0,0,2.7); s.roof_shed_u(-4.5,-1,-4.6,3.0,2.2,3.1,over=0.3)
    for u in (0.5,2.5,4.5,6.0): s.win(((u-0.7,-5.1),(u+0.7,-5.1)),0.5,1.1,1.0,2.9)
    s.win(((6.8,0.2),(6.8,-1.8)),0.5,1.05,0.15,2.55,'door')
    s.win(((6.8,0.1),(6.8,-1.7)),0.5,0.8,4.1,5.0)
    s.win(((-4.5,0.5),(-4.5,-1.5)),0.5,1.0,0.9,2.3)
    s.chimney(4.6,-0.8,3.4,6.5,w=0.65,mat='roof')
    s.brackets(((6.8,3.3),(6.8,-4.9)),3.35,n=6)
    s.band(-1,6.8,-5.1,3.5,0,0.35,mat='roof',off=0.05)
    s.steps(((6.8,0.2),(6.8,-1.8)),0.5,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
