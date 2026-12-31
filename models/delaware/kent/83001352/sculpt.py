#!/usr/bin/env python3
"""Rawley House (Main St., Leipsic).
Evidence: Text K-1593: west side of Main St, "two-story braced frame dwelling" 2nd quarter 19th c., asbestos shingle, gable roof flush vergeboard, symmetrical 3-bay facade, side-hall single-pile origin, later two-story lean-to making double-pile, 1-story lean-to north, 1-story frame ell rear; full-length tetra-style porch hipped roof squared columns sawn trim; south gable brick chimney with exposed exterior chimney back. Photos pp.1-2: white shingle, dark shutters, 3-bay east facade behind porch, steep roof, south gable 2 attic windows + exposed chimney base, rear ell left.
MATCH: REASSIGNED: top candidates are Leipsic Fire Station Garage (53.7, 348 m2) and Fire Company Station 53 (51.1, 1582 m2) - rejected by name/use/size. Chosen 3rd candidate exact name "Rawley House", score 43.0, dist 22.0 m, area 121.1 m2; footprint main double-pile block east + rear ell west matches text.
Frame u at 95 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001352"; NAME="Rawley House"; GERS="1e8115aa-b210-4855-8e26-16ba29121f5a"
ANG=95; EAVE=5.8; TOTAL=9.4
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.13, 0.13, 0.14, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.51390317142857, 39.24098802857144)
FOOTPRINTS=[
 {'gersId': '1e8115aa-b210-4855-8e26-16ba29121f5a', 'version': 1, 'outline': [[-75.5138039, 39.240962], [-75.513812, 39.2410324], [-75.513933, 39.241024], [-75.51393, 39.2409974], [-75.5140222, 39.2409911], [-75.5140172, 39.2409473], [-75.5138039, 39.240962]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000aac3c029e2e052c015cac2d7d79e4340b612ba4be2e052c061a35126da9e434073d53c47e4e052c08bc6dadfd99e4340bb9ba73ae4e052c0e4b5b700d99e4340c09a5ebde5e052c04490decbd89e434037e565a8e5e052c09ec7725cd79e4340aac3c029e2e052c015cac2d7d79e4340",-75.51390317142857,39.24098802857144)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.7,4.3,-8.4,10.3,0,0.3,mat='trim')
    s.walls(-3.6,4.2,-8.3,2.2,0,5.8)  # main double-pile block, facade east v=-8.3, gables N/S (u ends)
    s.roof_gable(-3.6,4.2,-8.3,2.2,5.8,9.0,axis="u",over=0.3)
    s.walls(-3.6,1.2,2.2,10.2,0,3.2)  # 1-story rear ell west
    s.roof_gable(-3.6,1.2,2.2,10.2,3.2,5.2,axis="u",over=0.3)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-3.6,-8.3),(4.2,-8.3),[0.2,0.5],0.95,0.9,2.7); W((-3.6,-8.3),(4.2,-8.3),[0.2,0.5,0.8],0.9,3.8,5.4)  # 3-bay east facade
    W((-3.6,-8.3),(4.2,-8.3),[0.8],1.1,0.3,2.7,"door")  # side-hall door
    W((-3.6,-8.3),(-3.6,2.2),[0.35,0.75],0.85,0.9,2.5); W((-3.6,-8.3),(-3.6,2.2),[0.5],0.85,3.8,5.3); W((-3.6,-8.3),(-3.6,2.2),[0.42,0.62],0.55,6.6,7.6)  # south gable + attic
    W((4.2,2.2),(4.2,-8.3),[0.35,0.7],0.85,0.9,2.5); W((4.2,2.2),(4.2,-8.3),[0.5],0.85,3.8,5.3)
    W((-3.6,10.2),(1.2,10.2),[0.3,0.7],0.9,0.9,2.4); W((-3.6,2.2),(-3.6,10.2),[0.5],0.85,0.9,2.4)

def refine(s):
    s.chimney(-3.3,-3.05,7.6,9.4,w=0.9,mat='wall')  # south gable chimney
    s.box(-3.85,-3.45,-3.9,-2.2,0,3.4,mat='wall')  # exposed exterior chimney back, south wall
    s.chimney(-1.2,6.2,4.8,6.4,w=0.7,mat='wall')  # rear ell chimney (Photo p.1)
    # full-length porch, hipped roof, squared columns (east of facade, outside footprint)
    s.box(-3.6,4.2,-10.1,-8.3,0,0.35,mat='trim'); s.roof_hip(-3.6,4.2,-10.1,-8.3,2.85,3.55,inset=1.6,over=0.15)
    for u in (-3.3,-0.7,1.9,3.9): s.column(u,-9.9,0.35,2.85,0.09)
    s.rail(((-3.6,-10.0),(4.2,-10.0)),0.35,1.05,n=12)
    for u in (-2.04,0.3,2.64):  # dark shutters, facade both floors
        for du in (-0.72,0.72):
            (s.box(u+du-0.2,u+du+0.2,-8.42,-8.3,0.9,2.7,mat='accent') if u!=2.64 else None); s.box(u+du-0.2,u+du+0.2,-8.42,-8.3,3.8,5.4,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8/ridge 9.0 m, south chimney 9.4 m from Photos pp.1-2 steep gable; no Overture height for chosen candidate.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
