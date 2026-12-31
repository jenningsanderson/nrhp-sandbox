#!/usr/bin/env python3
"""Downing, Lewis, Jr., House (87001425), 33 Pleasant St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1851 two-and-half-story frame Italianate house, rectangular plan with two cross-gables, eave brackets, east side entrance porch, 3 corbeled chimneys, octagonal louvered window in five attic gables, corner pilasters, first-floor bay windows, 6/6 sash; north Pleasant St gable front 1 bay with bay window below and paired windows above; rear ell/screen porch south. Photos viewed north/east.
MATCH: Chosen 2e2be624 score90 dist0 point-in-footprint area297.4m2 11.3x27.1m house+ell merged; rejected f1174d89 47.5m2 at 9.8m (garage/barn, second contributing building, not modelled separately). Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 11.3m at 30.0deg, v depth 27.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001425"; NAME="Downing, Lewis, Jr., House"; GERS="2e2be624-fcfe-4ed9-9058-466658aed4b4"
ANG=30.0; EAVE=7.8; TOTAL=10.8; W=11.3; D=27.1
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.3, 0.34, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.537882,43.2030733)
FOOTPRINTS=[
 {'gersId': '2e2be624-fcfe-4ed9-9058-466658aed4b4', 'version': 2, 'outline': [[-71.538026, 43.203153], [-71.537856, 43.202943], [-71.537738, 43.202993], [-71.537908, 43.203204], [-71.538026, 43.203153]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000074999a046fe251c0ca8ae1ea009a4540467d923b6ce251c0dff94509fa99454041f4a44c6ae251c09128b4acfb9945406f10ad156de251c04c35b396029a454074999a046fe251c0ca8ae1ea009a4540",-71.537882,43.2030733)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1
    s.walls(-W2,W2,0,13.55,0,EAVE); s.roof_gable(-W2,W2,0,13.55,EAVE,TOTAL,axis='v',over=0.4)
    s.roof_gable(-W2,W2,1.2,5.4,EAVE,TOTAL-0.3,axis='u',over=0.4)  # cross gable 1 (stage-5)
    s.roof_gable(-W2,W2,7.6,11.8,EAVE,TOTAL-0.3,axis='u',over=0.4)  # cross gable 2 (stage-5: two documented cross-gables)
    s.walls(-3.9,3.9,-13.55,0,0,5.4); s.roof_gable(-3.9,3.9,-13.55,0,5.4,7.6,axis='v',over=0.35)  # rear ell, subordinated (stage-5)
    s.walls(3.9,5.1,-5.0,2.5,0,4.9); s.roof_shed_u(3.9,5.1,-5.0,2.5,4.4,5.2,over=0.2)  # east side porch, shortened
    # stage 2
    N=((-W2,13.55),(W2,13.55))
    s.box(-2.5,2.5,13.55,14.55,0.5,3.9,mat='wall')
    for t in (0.22,0.5,0.78): s.win(((-2.5,14.55),(2.5,14.55)),t,1.05,1.15,3.45)
    s.win(N,0.38,0.95,4.6,6.9); s.win(N,0.62,0.95,4.6,6.9); s.win(N,0.5,0.95,8.5,9.45,'disc')
    for seg in (((W2,0),(W2,13.55)),((-W2,13.55),(-W2,0))):
     for t in (0.22,0.52,0.82): s.win(seg,t,1.0,4.6,6.9)
    # octagonal attic windows: north + both ends of both cross-gables = five documented gables
    for t in (0.244,0.716): s.win(((W2,0),(W2,13.55)),t,0.9,8.5,9.45,'disc')
    for t in (0.284,0.756): s.win(((-W2,13.55),(-W2,0)),t,0.9,8.5,9.45,'disc')
    s.box(W2,W2+0.95,7.6,10.6,0.5,3.9,mat='wall'); s.box(-W2-0.95,-W2,7.6,10.6,0.5,3.9,mat='wall')
    s.win(((W2+0.95,7.6),(W2+0.95,10.6)),0.5,1.05,1.15,3.45); s.win(((-W2-0.95,10.6),(-W2-0.95,7.6)),0.5,1.05,1.15,3.45)
    s.win(((W2,0),(W2,13.55)),0.16,1.3,0.4,3.1,'door')
    for t in (0.25,0.55,0.85):
     s.win(((3.9,-13.55),(3.9,0)),t,0.95,1.2,3.2); s.win(((3.9,-13.55),(3.9,0)),t,0.95,3.9,5.1)
     s.win(((-3.9,0),(-3.9,-13.55)),t,0.95,1.2,3.2)
    s.win(((3.9,-13.55),(-3.9,-13.55)),0.5,1.1,0.4,2.8,'door'); s.win(((3.9,-13.55),(-3.9,-13.55)),0.5,0.85,6.1,6.95,'disc')
    # stage 3
    s.band(-W2,W2,0,13.55,7.35,7.8,mat='trim',off=0.1)
    s.brackets(((W2+0.2,0),(W2+0.2,13.55)),7.45,n=16); s.brackets(((-W2-0.2,13.55),(-W2-0.2,0)),7.45,n=16)
    # stage-5: duplicate protruding east porch removed (enclosed east porch above remains)
    s.pyramid(0,14.05,2.65,0.65,3.9,4.55)  # north bay-window cap
    s.pyramid(W2+0.47,9.1,0.6,1.65,3.9,4.55); s.pyramid(-W2-0.47,9.1,0.6,1.65,3.9,4.55)  # side bay caps
    for u,v in ((-W2,0),(W2,0),(-W2,13.55),(W2,13.55)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,7.5,mat='trim')  # corner pilasters
    for u in (-1.36,1.36):  # shutters flanking north paired windows
     s.box(u-0.85,u-0.55,13.5,13.62,4.6,6.9,mat='accent'); s.box(u+0.55,u+0.85,13.5,13.62,4.6,6.9,mat='accent')
    s.chimney(0,11.5,9.4,11.6,w=0.85,mat='roof'); s.chimney(0,6.7,9.6,11.8,w=0.85,mat='roof'); s.chimney(0,-6.0,6.8,8.6,w=0.8,mat='roof')  # brick-tone chimneys, ell chimney lowered with ell
    s.steps(((W2,0),(W2,13.55)),0.16,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 10.8m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
