#!/usr/bin/env python3
"""Galloway--Walker House (107 John St., Christiana Hundred, Newport).
Evidence: NPS Text Section 7 + Photos viewed (cache-NC33). '1-1/2-story gambrel roofed dwelling' mid-18th c., west side of South John Street facing east; northern three bays original brick (painted, English bond, beveled water table), late-19th-c. full-height frame addition against south gambrel end extending to four bays, weatherboarded with Victorian glazed door; east central entrance flanked by 6/12 sash, shed dormer 6/6 on lower gambrel slope above southern bay, west elevation two smaller windows, 'modern shed-roofed porch projects from the eave ... to span the east facade, and wraps around the north end' (enclosed there), north second story two sash, brick chimney exits from peak, south end two sash each level + exterior furnace flue. Photo p.1 north/east viewed.
MATCH: Top candidate chosen by exact name 'Galloway-Walker House' (name-sim 1.00, score 36.7) over nearer 1241 m2 unnamed candidate (dist 11 m, oversize/merged). NRHP point 28.3 m off. Footprint depth includes east porch; brick/frame split at v=-2.8 and porch strip u>5.2 inferred from text/photo. Anchor = footprint ring vertex-mean, unverified.
Frame u at 7 deg from east, v 90 deg CCW; no procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; inferred splits are labelled in the docstring/README.
"""
import math, sys
from pathlib import Path
REF="93000633"; NAME="Galloway--Walker House"; GERS="7ef14e05-5cf8-4ecd-9e20-59cb397ec5d3"
ANG=7; EAVE=3.4; TOTAL=7.8
WALL=[0.84, 0.81, 0.74, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.6105956875, 39.712327862500004)
FOOTPRINTS=[
 {'gersId': '7ef14e05-5cf8-4ecd-9e20-59cb397ec5d3', 'version': 2, 'outline': [[-75.61065, 39.7122977], [-75.6106433, 39.7122565], [-75.6105025, 39.7122699], [-75.6105239, 39.7123891], [-75.6106004, 39.7123834], [-75.610595, 39.7123648], [-75.6106299, 39.7123617], [-75.6106205, 39.7122998], [-75.61065, 39.7122977]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000005bd3bce314e752c00d422f922cdb434061c1a2c714e752c085ee92382bdb434014e8137912e752c06d36fba82bdb43404afbd5d212e752c07143e7902fdb43402b3bb31314e752c04d9b16612fdb434079060dfd13e752c02a690fc52edb43406d9d6e8f14e752c024360eab2edb43401971016814e752c042f9cca32cdb43405bd3bce314e752c00d422f922cdb4340",-75.6105956875,39.712327862500004)
T,_th=uv_transform(ANG)

def gambrel_v(s,u0,u1,v0,v1,eave,mid,ridge):
    um=(u0+u1)/2; prof=[(u0,eave),(u0+1.05,mid),(um,ridge),(u1-1.05,mid),(u1,eave)]
    for (ua,ha),(ub,hb) in zip(prof,prof[1:]):
        s.B.roof_quad("roof",(s.T(ua,v0-0.3),ha),(s.T(ua,v1+0.3),ha),(s.T(ub,v1+0.3),hb),(s.T(ub,v0-0.3),hb))
    for v in (v0,v1):
        for (ua,ha),(ub,hb) in zip(prof,prof[1:]):
            s.B.g.triangle("wall",P(s.T(ua,v),ha),P(s.T(ub,v),hb),P(s.T(um,v),eave))
def massing(s):
    s.walls(-5.0,5.2,-2.8,6.1,0,3.4); gambrel_v(s,-5.0,5.2,-2.8,6.1,3.4,5.3,6.8)  # original brick, painted; same depth as frame addition (stage-5: no west step)
    s.walls(-5.0,5.2,-7.3,-2.8,0,3.4,mat='trim'); gambrel_v(s,-5.0,5.2,-7.3,-2.8,3.4,5.3,6.8)  # frame south addition
    s.box(5.15,7.3,-7.35,6.15,2.62,2.88,mat='roof')  # east porch roof slab
    s.box(-5.05,7.15,6.05,7.05,2.62,2.88,mat='roof')  # porch wrap, north end
    s.seg((7.15,7.0),(-5.0,7.0),0,2.62,mat='trim')  # enclosed north porch wall
    s.seg((-5.0,7.0),(-5.0,6.1),0,2.62,mat='trim')  # enclosed porch west return
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((5.2,-2.8),(5.2,6.1),[0.2,0.8],1.1,0.85,2.85)  # east 6/12 flanking entrance
    s.win(((5.2,-2.8),(5.2,6.1)),0.5,1.25,0.15,2.75,"door")
    s.win(((5.2,-7.3),(5.2,-2.8)),0.5,1.15,0.15,2.7,"door")  # frame addition glazed door
    W((-5.0,6.1),(-5.0,-2.8),[0.3,0.72],0.95,0.95,2.75)  # west brick windows, flush with addition
    W((-5.0,-2.8),(-5.0,-7.3),[0.5],0.95,0.95,2.75)
    W((-5.0,6.1),(5.2,6.1),[0.32,0.68],0.95,3.9,5.3)  # north second story
    W((7.15,7.0),(-5.0,7.0),[0.22,0.5,0.78],1.0,0.95,2.3)  # enclosed north porch fenestration
    W((5.2,-7.3),(-5.0,-7.3),[0.32,0.68],0.95,0.9,2.7); W((5.2,-7.3),(-5.0,-7.3),[0.32,0.68],0.9,3.9,5.3)
def refine(s):
    s.band(-5.0,5.2,-2.8,6.1,0.5,0.72,mat='trim',off=0.07)  # water table
    s.dormer(4.55,-1.2,"E",3.55,w=1.05,h=1.25,depth=1.25)  # shed dormer, east slope (gable approx.)
    for v in (-6.9,-3.6,0.2,3.8,5.9): s.column(7.05,v,0,2.55,0.09)
    s.chimney(0.1,5.55,5.2,7.8,w=0.85,mat='accent')  # brick peak chimney, north (u=0.1 is gambrel peak)
    s.box(3.4,4.15,-7.75,-7.3,0,5.6,mat='accent')  # south furnace flue
    s.steps(((5.2,2.8),(5.2,0.6)),0.5,w=1.9,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4/gambrel ridge 6.8, chimney 7.8 m from 1.5 stories + photo; Overture height 3.31 m is eave-scale.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
