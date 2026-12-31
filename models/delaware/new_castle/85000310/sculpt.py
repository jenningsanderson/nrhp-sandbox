#!/usr/bin/env python3
"""Talley, William, House (1813 Foulk Rd., Wilmington).
Evidence: NPS Text Sec.7 + Photos 1-6 viewed (facade/N side, S side, addition/well house, rear, facade, barn not modelled). c.1770 2.5-story one-room-deep uncoursed fieldstone main block, steep cedar-shingle gable, two inside-end stuccoed brick chimneys, 4-bay facade (4 upper 6/6 windows; two central first-floor doors, outer windows, panelled/louvered shutters), small 1-story shed porch on square posts over central bays, only two small windows in each gable peak, shed-roof addition at north end (stucco first floor, cedar-shake second, large shed dormer) linked by passage to 1-story German-sided well house with cedar gable.
MATCH: REASSIGNED. Top candidate 26d2d826 Delaware MRI and CT (score 37.5, dist 2.5 m, 1144 m2) rejected by name/use/size; chosen named William Talley House footprint 48.7 m from NRHP point, 220 m2, stepped main+addition+well-house plan matching Photos 1-4. Anchor unverified.
Frame u at 57 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000310"; NAME="Talley, William, House"; GERS="271d1e8f-6404-449d-ac7f-aa17537cc5c1"
ANG=57; EAVE=5.6; TOTAL=8.8
WALL=[0.42, 0.36, 0.3, 1]; ROOF=[0.38, 0.32, 0.26, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-75.51530234166667, 39.80980505)
FOOTPRINTS=[
 {'gersId': '271d1e8f-6404-449d-ac7f-aa17537cc5c1', 'version': 2, 'outline': [[-75.5153052, 39.8099183], [-75.5153498, 39.8098692], [-75.5153293, 39.8098585], [-75.5154038, 39.8097868], [-75.5153293, 39.8097473], [-75.5153659, 39.8097064], [-75.5152918, 39.8096673], [-75.5152077, 39.8097661], [-75.515264, 39.8097929], [-75.5152399, 39.8098156], [-75.5152908, 39.8098424], [-75.5152506, 39.8098898], [-75.5153052, 39.8099183]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000005c5da9c2fae052c049772167abe743400240ba7dfbe052c0d30440cba9e74340eb8abe27fbe052c09df17d71a9e74340fc4e3860fce052c0c25d0718a7e74340eb8abe27fbe052c01cc3adcca5e74340507e41c1fbe052c053ae9575a4e743406839758afae052c00012972da3e743406f89b729f9e052c06974626aa6e743409833db15fae052c03904334ba7e743400906c6b0f9e052c033e59e09a8e74340807b4386fae052c003756feaa8e74340a40fa7ddf9e052c0972e0e78aae743405c5da9c2fae052c049772167abe74340",-75.51530234166667,39.80980505)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-12.2,0.7,-9.0,-1.6,0,5.6)  # stone main block, facade v=-9 (SE)
    s.roof_gable(-12.2,0.7,-9.0,-1.6,5.6,8.8,axis="u",over=0.35)
    s.walls(-6.5,3.9,-1.6,6.1,0,5.1)  # north/rear addition (stucco+shake)
    s.roof_gable(-6.5,3.9,-1.6,6.1,5.1,7.7,axis="u",over=0.3)
    s.walls(4.0,10.3,1.5,7.2,0,3.0)  # well house
    s.roof_gable(4.0,10.3,1.5,7.2,3.0,4.7,axis="u",over=0.3)
    s.box(-12.35,0.85,-9.15,-1.45,0,0.3,mat='trim'); s.box(-6.65,4.05,-1.75,6.25,0,0.3,mat='trim'); s.box(3.85,10.45,1.35,7.35,0,0.3,mat='trim')
def openings(s):
    F=((-12.2,-9.0),(0.7,-9.0))
    for t in (0.14,0.86): s.win(F,t,0.95,1.0,2.9)  # outer first-floor windows
    for t in (0.38,0.62): s.win(F,t,1.05,0.25,2.75,"door")  # two central doors
    for t in (0.14,0.38,0.62,0.86): s.win(F,t,0.9,3.7,5.25)  # four upper windows
    for u in (-12.2,0.7):  # two small gable-peak windows each end
        for v in (-7.2,-3.6): s.win(((u,-9.0),(u,-1.6)),(v+9.0)/7.4,0.6,6.1,7.1)
    R=((0.7,-1.6),(-12.2,-1.6))
    for t in (0.2,0.45,0.8): s.win(R,t,0.9,1.1,2.8); s.win(R,t,0.9,3.7,5.2)
    A=((-6.5,6.1),(3.9,6.1))
    for t in (0.25,0.55,0.85): s.win(A,t,1.1,1.0,2.7); s.win(A,t,0.9,3.6,4.9)
    s.win(((10.3,1.5),(10.3,7.2)),0.5,0.9,0.9,2.4); s.win(((4.0,7.2),(10.3,7.2)),0.5,0.9,0.9,2.4)
    s.win(((4.0,1.5),(10.3,1.5)),0.4,0.95,0.2,2.4,"door")
def refine(s):
    s.chimney(-11.4,-5.3,5.6,9.35,w=1.0); s.chimney(-0.1,-5.3,5.6,9.35,w=1.0)  # inside-end chimneys
    s.roof_shed_v(-9.2,-2.4,-10.7,-9.0,2.95,3.45,over=0.12)  # entrance porch shed roof
    for u in (-9.0,-6.9,-4.8,-2.6): s.column(u,-10.45,0.25,2.95,0.09)
    s.steps(((-12.2,-10.7),(0.7,-10.7)),0.5,w=3.4,top=0.3,n=2)
    s.dormer(-1.3,4.4,"N",5.0,w=3.2,h=1.35,depth=1.6)  # large shed dormer, addition (gable approx.)
    s.band(-12.2,0.7,-9.0,-1.6,5.35,5.6,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2.5-story stone main block eave 5.6/ridge 8.8 m from Photos 1,2,5 proportions; Overture height 4.92 m below ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
