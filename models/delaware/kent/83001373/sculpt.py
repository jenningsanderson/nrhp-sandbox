#!/usr/bin/env python3
"""Alfred L. Hudson House (DE 90, Kenton).
Evidence: Text K-1378: 1880s Gothic Revival/Queen Anne, '5-bay, center-hall, 2-story plan with rear wing', cross gables front facade and east side rear wing, 2/2 windows, double 1/1 center second floor and cross gables, brackets heavy cornice, front and rear porches square classical posts, brick foundation full basement, balloon frame weatherboard now aluminum siding. Photos SE/W: front cross gable, screened front porch, east gable side, rear wing cross gable, rear porch/enclosed section, finial.
MATCH: TOP candidate chosen: named 'Alfred L. Hudson House' OSM score46.7 dist143.5m area158.6m2 south toward Road 90, complex outline = main+porch+rear wing; ML rectangles north (27fdc9db/aa7c3408) are farm buildings behind house. Identity high (name+form+road side).
Frame u at 51 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001373"; NAME="Alfred L. Hudson House"; GERS="0c7b9269-f9a3-4912-9b41-99c7af6ecd91"
ANG=51; EAVE=6.4; TOTAL=10.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.34, 0.33, 0.34, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-75.62225715999999, 39.26828411333334)
FOOTPRINTS=[
 {'gersId': '0c7b9269-f9a3-4912-9b41-99c7af6ecd91', 'version': 1, 'outline': [[-75.6223109, 39.26837], [-75.6223647, 39.2683235], [-75.6222654, 39.2682592], [-75.6223191, 39.2682176], [-75.6222789, 39.2681948], [-75.6222574, 39.2682093], [-75.6222333, 39.268199], [-75.6221848, 39.2682454], [-75.6222037, 39.2682571], [-75.6221795, 39.2682807], [-75.6222225, 39.268309], [-75.6222009, 39.2683264], [-75.6222546, 39.2683575], [-75.6222708, 39.2683422], [-75.6223109, 39.26837]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f00000070dc18f1d3e752c01f9dbaf259a24340d52bc0d2d4e752c0c79fa86c58a24340ac9b4132d3e752c0f26c455156a24340468b7d13d4e752c0161b4ef454a243406a1fe16ad3e752c0887a0b3554a243406aacb310d3e752c0d5fdadae54a24340dc7e9eabd2e752c0f3e8465854a243405f0432e0d1e752c0b62682dd55a24340d0bc772fd2e752c0bcb5a73f56a24340772ff7c9d1e752c0f152a00557a243407715527ed2e752c07a1c06f357a24340ac42b923d2e752c0a353fc8458a243404732f504d3e752c07311df8959a243405ed0e748d3e752c07f91860959a2434070dc18f1d3e752c01f9dbaf259a24340",-75.62225715999999,39.26828411333334)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.8,4.1,-7.7,5.1,0,0.4,mat='trim')
    s.walls(-8.6,3.9,-5.0,4.9,0,6.4); s.roof_gable(-8.6,3.9,-5.0,4.9,6.4,9.6,axis="u",over=0.4)
    s.walls(0.6,6.5,-0.5,9.8,0,6.0); s.roof_gable(0.6,6.5,-0.5,9.8,6.0,8.8,axis="v",over=0.35)
    s.box(-8.6,-0.5,-7.5,-5.0,0,0.4,mat='trim'); s.roof_shed_v(-8.6,-0.5,-7.5,-5.0,3.35,3.8,over=0.15)
    s.walls(-8.6,-3.0,4.9,6.2,0,2.7); s.roof_shed_v(-8.6,-3.0,4.9,6.2,3.2,2.7,over=0.12)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((3.9,-5.0),(-8.6,-5.0),[0.12,0.31,0.69,0.88],0.95,0.9,3.0)
    W((3.9,-5.0),(-8.6,-5.0),[0.12,0.31,0.69,0.88],0.95,4.0,6.0)
    W((3.9,-5.0),(-8.6,-5.0),[0.46,0.54],0.75,4.0,6.0)
    W((3.9,-5.0),(-8.6,-5.0),[0.5],1.15,0.4,3.0,"door")
    W((3.9,-5.0),(3.9,-0.5),[0.5],0.9,0.9,2.9); W((3.9,-5.0),(3.9,-0.5),[0.5],0.9,4.0,6.0)
    W((6.5,-0.5),(6.5,9.8),[0.25,0.55,0.85],0.9,0.9,2.9); W((6.5,-0.5),(6.5,9.8),[0.25,0.85],0.9,3.9,5.7)
    W((-8.6,4.9),(-8.6,-5.0),[0.35,0.7],0.9,1.0,2.9); W((-8.6,4.9),(-8.6,-5.0),[0.35,0.7],0.9,4.0,6.0)
    W((0.6,9.8),(6.5,9.8),[0.35,0.7],0.9,1.0,2.9)
def refine(s):
    s.band(-8.6,3.9,-5.0,4.9,6.05,6.4,mat='trim',off=0.1); s.band(0.6,6.5,-0.5,9.8,5.7,6.0,mat='trim',off=0.09)
    s.brackets(((3.9,-5.05),(-8.6,-5.05)),6.05,n=13)
    s.dormer(-2.35,-5.0,"S",6.1,w=3.6,h=2.7,depth=4.0)
    s.win(((-1.3,-5.05),(-3.4,-5.05)),0.65,0.7,7.1,8.5); s.win(((-1.3,-5.05),(-3.4,-5.05)),0.35,0.7,7.1,8.5)
    s.dormer(6.5,7.3,"E",5.8,w=3.0,h=2.3,depth=3.2)
    for u in (-8.6,-5.9,-3.2,-0.5): s.column(u,-7.3,0.4,3.35,0.1)
    s.rail(((-8.6,-7.35),(-0.5,-7.35)),0.4,1.15,n=14)
    s.chimney(3.2,-0.25,8.2,10.0,w=0.8,mat='wall'); s.chimney(1.2,9.2,7.4,9.2,w=0.75,mat='wall')
    s.box(-2.42,-2.28,-5.05,-4.9,9.55,10.2,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 9.6m, cross-gable finial 10.2m from Photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
