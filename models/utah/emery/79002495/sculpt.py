#!/usr/bin/env python3
"""Huntington Roller Mill and Miller's House (400 North St., Huntington).
Evidence: Huntington Roller Mill (1896) and Miller's House: mill is two-story frame tongue-and-groove board structure, gable roof, Greek pedimental lintels over 6/6 windows, second two-story gable addition at west gable end (c.1900s), one-story gable steam-engine structure south (c.1900), grain silos in 1979 photo. Miller's House (1.5-story U-shaped stuccoed frame, hip dormers) north is separate contributing building, NOT modelled.
MATCH: Nearest footprint 11.1 m, 442 m2 south = mill complex (merged trace, model at mill scale); 167 m2 footprint 12.6 m north = Miller's House, flagged not modelled. Score 28.9, identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="79002495"; NAME="Huntington Roller Mill and Miller's House"; GERS="75b78912-fbfd-453e-8e8d-a890089e2d48"
ANG=0; EAVE=6.8; TOTAL=10.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.4, 0.36, 0.33, 1]; ACCENT=[0.5, 0.44, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-110.97754135, 39.33373945)
FOOTPRINTS=[
 {'gersId': '75b78912-fbfd-453e-8e8d-a890089e2d48', 'version': 5, 'outline': [[-110.9775234, 39.3338], [-110.9775223, 39.3338359], [-110.9777423, 39.3338389], [-110.9777454, 39.3337079], [-110.9774864, 39.3337039], [-110.9774893, 39.333616], [-110.9774133, 39.333615], [-110.9774084, 39.333798], [-110.9775234, 39.3338]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c8844ebe8fbe5bc0d0b359f5b9aa43401667b1b98fbe5bc0885d8022bbaa43409d9a705493be5bc0fad0aa3bbbaa43402034716193be5bc05b75c2f0b6aa43403a121e238fbe5bc01a8634cfb6aa434028ec472f8fbe5bc00fb6d8edb3aa43403a8b83f08dbe5bc03f3a75e5b3aa43407c35f6db8dbe5bc030bc92e4b9aa4340c8844ebe8fbe5bc0d0b359f5b9aa4340",-110.97754135,39.33373945)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-11.2,9.2,-9.2,7.2,0,0.6,mat='trim')  # foundation tight to mill complex
    s.walls(-2.0,9.0,-4.0,7.0,0.6,6.8)  # 1896 mill main block
    s.roof_gable(-2.0,9.0,-4.0,7.0,6.8,10.0,axis='u',over=0.45)
    s.walls(-11.0,-2.0,-3.0,6.0,0.6,6.4); s.roof_gable(-11.0,-2.0,-3.0,6.0,6.4,9.2,axis='u',over=0.4)  # west two-story addition
    s.walls(-1.0,8.0,-9.0,-4.0,0.6,3.6); s.roof_gable(-1.0,8.0,-9.0,-4.0,3.6,5.6,axis='u',over=0.35)  # south engine house
    for t in (0.2,0.5,0.8): W((-2.0,-4.0),(9.0,-4.0),[t],1.05,4.4,6.3); W((-2.0,7.0),(9.0,7.0),[t],1.05,4.4,6.3); W((-2.0,7.0),(9.0,7.0),[t],1.05,1.4,3.4)
    W((9.0,-4.0),(9.0,7.0),[0.5],1.1,4.4,6.3); W((9.0,-4.0),(9.0,7.0),[0.5],2.4,0.6,3.4,'door')  # east loading door
    for t in (0.3,0.7): W((-11.0,-3.0),(-2.0,-3.0),[t],1.0,4.2,6.0); W((-11.0,6.0),(-2.0,6.0),[t],1.0,1.4,3.4)
    W((-1.0,-9.0),(8.0,-9.0),[0.3,0.7],1.0,1.3,3.1)
    s.cyl(6.2,-11.2,1.5,0,7.2,mat='accent',seg=16); s.cone(6.2,-11.2,1.62,7.2,8.2,mat='accent',seg=16)  # grain silos reduced to photo scale
    s.cyl(2.9,-11.2,1.3,0,6.4,mat='accent',seg=16); s.cone(2.9,-11.2,1.42,6.4,7.3,mat='accent',seg=16)
    for u in (0.2,3.5,6.8): s.box(u-0.75,u+0.75,-4.28,-4.02,6.32,6.62,mat='trim')  # pedimental lintels approx
    s.band(-2.0,9.0,-4.0,7.0,6.5,6.82,mat='trim',off=0.08)
    for t in (0.2,0.5,0.8): W((-2.0,-4.0),(9.0,-4.0),[t],1.05,1.4,3.4)  # mill ground-floor 6/6 (behind engine house, rhythm kept)
    for u in (0.2,3.5,6.8): s.box(u-0.75,u+0.75,6.98,7.26,6.32,6.62,mat='trim'); s.box(u-0.75,u+0.75,-4.28,-4.02,3.42,3.68,mat='trim')  # pedimental lintels both floors/elevations
    for u in (-1.2,1.85,5.15,8.2): s.box(u-0.09,u+0.09,-4.14,-3.98,0.6,6.8,mat='trim')  # tongue-and-groove vertical battens, south mill wall
    W((9.0,-4.0),(9.0,7.0),[0.28,0.72],1.05,1.4,3.4); W((-11.0,-3.0),(-11.0,6.0),[0.35,0.65],1.0,1.4,3.4); W((-11.0,-3.0),(-11.0,6.0),[0.35,0.65],1.0,4.2,6.0)  # regular 6/6 on gable ends
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8/ridge 10.0 m two-story mill photo proportion; Overture 3.9 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
