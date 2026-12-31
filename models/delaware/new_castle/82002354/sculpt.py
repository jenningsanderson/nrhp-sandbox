#!/usr/bin/env python3
"""Bloomfield (US 13, St. Georges).
Evidence: two-and-a-half story, five-bay, cross-gable frame house with asymmetrical floor plan and porch on three sides; off-center facade entrance, inside end brick chimney west, interior brick chimney east, irregular second-story fenestration, steeply pitched cross gable, bracketed; rear addition two-bay section extends beyond main block east; steep central gable, deep one-story veranda, bracketed overhanging cornice (Text pp.26,28). Photos p.1 facade facing southwest: white clapboard, paired round-arch attic windows in central cross gable, dark shutters, wraparound porch; p.3 rear cross gable + lower service wing. Tenant house candidate rejected (named tenant house, 73.7m2).
MATCH: top candidate score 59.0 dist 6.0m area 196.1m2 name 'Bloomfield' evidence ['dist 6.0m', "name-sim 1.00 'Bloomfield'"]; anchor unverified.
Frame u at -39 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="82002354"; NAME='Bloomfield'; GERS="6c1a6827-46be-43f3-8ae1-2802866772b7"
ANG=-39; EAVE=6.2; TOTAL=10.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.15, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-75.6562316, 39.55569962)
FOOTPRINTS=[
 {'gersId': '6c1a6827-46be-43f3-8ae1-2802866772b7', 'version': 2, 'outline': [[-75.6562736, 39.5557719], [-75.6563466, 39.5557024], [-75.6561686, 39.5555912], [-75.6560956, 39.5556607], [-75.6562736, 39.5557719]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000009b4efc6200ea52c095449b8823c74340d0752b9501ea52c08427994121c74340606a95aafee952c003f9c89c1dc743402b436678fde952c01316cbe31fc743409b4efc6200ea52c095449b8823c74340",-75.6562316,39.55569962)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.8,6.0,-4.6,3.9,0,0.3,mat='trim'); s.box(6.0,11.7,-3.5,3.9,0,0.3,mat='trim')
    s.walls(-6.8,6.0,-4.6,3.9,0,6.2)  # main block, porch inset in footprint front/west
    s.roof_gable(-6.8,6.0,-4.6,3.9,6.2,9.8,axis="u",over=0.45)
    s.walls(-2.0,3.0,-4.6,3.9,0,6.2)  # cross-gable bay through main block
    s.roof_gable(-2.0,3.0,-4.6,3.9,6.2,10.4,axis="v",over=0.4)
    s.walls(6.0,11.7,-3.5,3.9,0,5.2)  # rear/service wing extending east
    s.roof_gable(6.0,11.7,-3.5,3.9,5.2,7.9,axis="u",over=0.35)
    s.box(-7.9,6.0,-6.0,-4.6,0,0.35,mat='trim'); s.box(-7.9,-6.8,-6.0,3.9,0,0.35,mat='trim'); s.box(6.0,11.7,-4.7,-3.5,0,0.35,mat='trim')  # porch decks 3 sides
    s.roof_shed_v(-7.9,6.0,-6.0,-4.6,3.1,3.7); s.roof_shed_u(-7.9,-6.8,-6.0,3.9,3.1,3.7)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    # front (SW, v=-4.6) five irregular bays, off-center door
    for u in (-5.4,-3.2,3.9,5.2): s.win(((u-0.5,-4.6),(u+0.5,-4.6)),0.5,0.95,0.9,2.9)
    s.win(((0.9,-4.6),(2.1,-4.6)),0.5,1.15,0.35,2.75,"door")
    for u in (-5.4,-3.2,-0.6,1.6,3.9,5.2): s.win(((u-0.5,-4.6),(u+0.5,-4.6)),0.5,0.9,3.9,5.8)
    for u in (-0.1,1.1): s.win(((u-0.35,-4.6),(u+0.35,-4.6)),0.5,0.62,7.4,9.3,"arch")  # paired round-arch attic, Photo p.1
    for u in (-0.1,1.1): s.win(((u-0.35,3.9),(u+0.35,3.9)),0.5,0.62,7.4,9.3,"arch")
    # rear (NE) per Photo p.3
    for u in (-5.0,-2.8,0.0,2.2): s.win(((u+0.5,3.9),(u-0.5,3.9)),0.5,0.9,3.9,5.8)
    for u in (-0.6,1.8): s.win(((u+0.5,3.9),(u-0.5,3.9)),0.5,0.9,0.9,2.9)
    s.win(((-3.6,3.9),(-2.5,3.9)),0.5,1.05,0.35,2.7,"door"); s.win(((-5.6,3.9),(-4.6,3.9)),0.5,0.9,0.9,2.9)
    # wing + ends
    for u in (7.6,9.8): s.win(((u-0.45,-3.5),(u+0.45,-3.5)),0.5,0.85,1.0,2.8); s.win(((u-0.45,-3.5),(u+0.45,-3.5)),0.5,0.85,3.6,5.0)
    W((-6.8,3.9),(-6.8,-4.6),[0.35,0.65],0.85,3.9,5.8); W((11.7,-3.5),(11.7,3.9),[0.5],0.85,1.0,2.8)

def refine(s):
    for u in (-7.6,-5.5,-3.4,-1.3,0.8,2.9,5.0): s.column(u,-5.85,0.35,3.15,0.11)
    for v in (-3.5,-0.5,2.5): s.column(-7.75,v,0.35,3.15,0.11)
    for u in (7.0,9.2,11.2): s.column(u,-4.55,0.35,3.0,0.10)
    s.roof_shed_v(6.0,11.7,-4.7,-3.5,3.0,3.55)
    s.chimney(-6.1,-0.3,7.5,10.6,0.85,mat='accent'); s.chimney(5.3,-0.3,7.5,10.6,0.85,mat='accent'); s.chimney(10.8,0.2,6.0,8.8,0.7,mat='accent')
    s.brackets(((-6.8,-4.75),(6.0,-4.75)),6.2,n=16); s.brackets(((-6.8,4.05),(6.0,4.05)),6.2,n=16)  # bracketed cornice
    for u in (-5.4,-3.2,-0.6,1.6,3.9,5.2):  # dark shutters, upper front
        s.box(u-0.85,u-0.55,-4.72,-4.58,3.9,5.8,mat='accent'); s.box(u+0.55,u+0.85,-4.72,-4.58,3.9,5.8,mat='accent')
    s.steps(((0.9,-6.0),(2.1,-6.0)),0.5,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2/ridge 9.8, cross-gable ridge 10.4 from Photos pp.1,3 proportions (2.5 story); Overture height 3.55 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
