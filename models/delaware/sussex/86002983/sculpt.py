#!/usr/bin/env python3
"""Building at 218 High Street (218 High St., Seaford).
Evidence: NPS Text p.1 + Photos pp.1,3 viewed. 'two-bay, two-story, front gable, frame house...converted to a store around 1910. The moulded cornice returns at the front gable end. A lunette is in the attic gable end. On the second story facade, there are two six-over-six...windows. A multi-paned showcase window and recessed doorway are on the first story...Six-over-six...windows are on the first and second stories of the west side. A screened porch with arched supports is to the west. To the rear is a transverse wing. The dwelling/store is covered with aluminum siding.' Photos: pale siding, dark shutters, storefront with door west + wide showcase east, screened porch west set back, brick neighbour east.
MATCH: Top candidate chosen: score 35.4, dist 4.6 m, area 232.5 m2, 8.5x27.6 m rectangle whose south (front) end sits on the High St frontage at the NRHP point, immediately east of the 214 High St Cox store merged block (b96b9430, 809.5 m2, rejected as the Cox/merged block) and west of the brick neighbour footprint f3192b56 (148.9 m2, rejected: that is the brick building east in Photos) and Bon Appetit 172f5cea further east. Identity confident by frontage sequence 214-218-brick neighbour. Footprint is a plain rectangle: porch and transverse rear wing are inside it, split inferred.
Frame u at 116 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002983"; NAME="Building at 218 High Street"; GERS="0d7dab7e-7cf7-4df6-b8fb-c9c49aa3b575"
ANG=116; EAVE=6.2; TOTAL=8.7
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.15, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-75.61194095, 38.641266599999994)
FOOTPRINTS=[
 {'gersId': '0d7dab7e-7cf7-4df6-b8fb-c9c49aa3b575', 'version': 2, 'outline': [[-75.6119675, 38.6413952], [-75.612055, 38.6413617], [-75.6119144, 38.641138], [-75.6118269, 38.6411715], [-75.6119675, 38.6413952]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c1adbb792ae752c0dbe7e73c195243409c16bce82be752c01734e32318524340e5fc039b29e752c0861c5bcf105243400994032c28e752c04ad05fe811524340c1adbb792ae752c0dbe7e73c19524340",-75.61194095,38.641266599999994)
T,_th=uv_transform(ANG)

def massing(s):
    s.prism([(-13.9,-4.4),(13.9,-4.4),(13.9,4.4),(-13.9,4.4)],0,0.25,mat='trim',cap='trim')
    # Stage-5 re-proportioning vs Photos pp.1,3: main block shortened (was one very
    # long 18.8 m volume), transverse rear wing lower with a clear roof step.
    s.walls(-13.8,2.2,-4.2,2.0,0,6.2,sides="WE")  # two-story front-gable main block (front u=-13.8, SSE)
    for a in (-13.8,-9.8,-5.8,-1.8):  # long side walls in bays (west v=2, east party wall v=-4.2)
        s.seg((a,2.0),(min(a+4,2.2),2.0),0,6.2); s.seg((min(a+4,2.2),-4.2),(a,-4.2),0,6.2)
    s.roof_gable(-13.8,2.2,-4.2,2.0,6.2,8.7,axis="u",over=0.35)
    s.walls(-11.0,-1.0,2.0,4.2,0,3.1)  # screened west porch, front portion only, set back
    s.roof_shed_v(-11.0,-1.0,2.0,4.2,3.55,3.1,over=0.2)  # slope down to west
    s.walls(2.2,13.8,-4.2,4.2,0,4.2,sides="WE")  # transverse rear wing, full footprint width, lower
    for a in (2.2,6.1,10.0):
        s.seg((a,4.2),(min(a+3.9,13.8),4.2),0,4.2); s.seg((min(a+3.9,13.8),-4.2),(a,-4.2),0,4.2)
    s.roof_gable(2.2,13.8,-4.2,4.2,4.2,6.2,axis="v",over=0.35)
def openings(s):
    F=((-13.8,-4.2),(-13.8,2.0))  # front facade, v+ = west
    s.win(F,0.72,1.1,0.25,3.1,"door")  # recessed doorway, west bay
    s.win(F,0.145,1.2,0.7,3.2)  # showcase: narrow pane + wide pane, post between (Photo p.1)
    s.win(F,0.427,2.0,0.7,3.2)
    for t in (0.28,0.74): s.win(F,t,1.0,3.9,5.7)  # two 6/6 second-story
    s.win(F,0.5,1.1,6.7,7.7,"disc")  # attic lunette
    for u in (-10.5,-6.5,-2.5):  # west side: three 6/6 upper (Photo p.3), regular rhythm
        s.win(((u,2.0),(u+1.6,2.0)),0.5,0.95,3.9,5.7)
    for u in (-10.5,-2.5): s.win(((u,2.0),(u+1.6,2.0)),0.5,0.95,1.0,2.8)  # west lower, aligned bays
    for t in (0.28,0.72): s.win(((-11.0,4.2),(-1.0,4.2)),t,3.2,0.35,2.9,"arch")  # two porch arches (Photo p.3)
    # east side: blank party wall against brick neighbour (Photos pp.1,3) -- no invented windows
    s.win(((13.8,-4.2),(13.8,4.2)),0.5,1.0,1.2,3.2)  # rear wing gable window, inferred
def refine(s):
    s.band(-13.8,2.2,-4.2,2.0,3.25,3.5,mat='trim',off=0.09)  # storefront cornice line
    s.band(-13.8,2.2,-4.2,2.0,5.95,6.2,mat='trim',off=0.09)  # moulded cornice / returns line
    for t in (0.16,0.40,0.62,0.86):  # dark shutters flanking facade windows (boxes on front plane)
        v=-4.2+6.2*t; s.box(-14.02,-13.8,v-0.28,v+0.28,3.9,5.7,mat='accent')
    for v in (-4.2,2.0): s.box(-14.05,-12.9,v-0.14,v+0.14,5.95,6.25,mat='trim')  # moulded cornice returns
    for u in (-10.5,-6.5,-2.5):  # dark shutters, west upper windows (Photo p.3)
        for sg in (-1,1): s.box(u+0.8+sg*0.72-0.2,u+0.8+sg*0.72+0.2,2.0,2.12,3.9,5.7,mat='accent')
    s.steps(((-13.8,-4.2),(-13.8,2.0)),0.72,w=1.6,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2 m / ridge 8.7 m from two-story facade proportions in Photos pp.1,3; Overture height 4.05 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
