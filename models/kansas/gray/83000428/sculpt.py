#!/usr/bin/env python3
"""Cimarron Hotel (83000428), 203 N. Main St., Cimarron.
Evidence read/viewed: NPS nomination Section 7 + photos embedded in Text PDF / Photos PDF (see README). 1886-87 Second Empire three-story brick hotel, 5 bays front x 8 bays deep, 43 ft 2 in x 79 ft 2 in; segmentally arched second-floor windows (all but rear) with brick archivolts/drip moldings; three entrances on east (front) facade (lobby, stair hall, shop); full-width wooden front porch on square columns with simple wood balustrade at second-floor level; mansard roof with gabled dormers (3 east + 3 west faces, 8 north + 8 south), bracketed cornice/deep entablature, silver-painted metal roof. Photos/drawing viewed: east front with porch/balcony, south+east facades.
MATCH: Chosen score 36.6, dist 3.4 m, area 282.5 m2, margin 15.3 over 245.4 m2 footprint 18.7 m N (rejected: north neighbour, would put hotel across street line). 24.0x13.9 m footprint matches 79x43 ft nomination dims. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.0m at -5.3deg, v depth 13.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000428"; NAME="Cimarron Hotel"; GERS="a236c8c0-a501-4c7e-9536-2d5e60749f6a"
ANG=-5.3; EAVE=7.0; TOTAL=10.5; W=24.0; D=13.9
WALL=[0.52,0.30,0.24,1]; ROOF=[0.66,0.67,0.69,1]; ACCENT=[0.85,0.82,0.75,1]; TEXTURE="brick"
ANCHOR=(-100.3484588,37.80818525)
FOOTPRINTS=[
 {'gersId': 'a236c8c0-a501-4c7e-9536-2d5e60749f6a', 'version': 2, 'outline': [[-100.3485993, 37.8081415], [-100.3483305, 37.8081223], [-100.3483183, 37.808229], [-100.3485871, 37.8082482], [-100.3485993, 37.8081415]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000253a70734f1659c02b85402e71e74240c26c020c4b1659c08bd5308d70e742404bc6d6d84a1659c0e256410c74e74240ae9344404f1659c0830651ad74e74240253a70734f1659c02b85402e71e74240",-100.3484588,37.80818525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12.0,12.0,-6.6,6.6,0,7.0)
    # Stage 5 (judge fix): true mansard frustum, not a shallow hip. Steep lower
    # face 7.0->9.6 m over 1.6 m run (~58deg), flat-ish upper cap to 10.5 m.
    lo=[(-12.35,-6.95),(12.35,-6.95),(12.35,6.95),(-12.35,6.95)]
    hi=[(-10.7,-5.3),(10.7,-5.3),(10.7,5.3),(-10.7,5.3)]
    for i in range(4):
        a,b,c,d=lo[i],lo[(i+1)%4],hi[(i+1)%4],hi[i]
        s.B.roof_quad('roof',(s.T(*a),7.0),(s.T(*b),7.0),(s.T(*c),9.6),(s.T(*d),9.6))
    s.roof_hip(-10.7,10.7,-5.3,5.3,9.6,10.5,inset=2.4,over=0.08)  # upper mansard cap
    # Stage 2: openings/features
    E=((12.0,-6.6),(12.0,6.6)); Wd=((-12.0,6.6),(-12.0,-6.6)); S=((-12.0,-6.6),(12.0,-6.6)); N=((12.0,6.6),(-12.0,6.6))
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(E,t,1.0,4.1,6.4,'arch')
    for t in (0.22,0.5,0.78): s.win(E,t,1.3,0.2,3.2,'door')
    s.win(E,0.08,1.1,0.7,3.0,'arch'); s.win(E,0.92,1.1,0.7,3.0,'arch')
    for i in range(8):
        t=(i+0.5)/8
        s.win(S,t,1.0,0.8,3.1,'arch'); s.win(S,t,1.0,4.1,6.4,'arch')
        s.win(N,t,1.0,0.8,3.1,'arch'); s.win(N,t,1.0,4.1,6.4,'arch')
    for t in (0.2,0.5,0.8): s.win(Wd,t,1.0,4.1,6.4); s.win(Wd,t,1.0,0.8,3.1)
    # Stage 3: materials/refinement
    s.band(-12.0,12.0,-6.6,6.6,6.55,7.05,mat='accent',off=0.14)  # bracketed cornice/entablature
    s.brackets(S,6.55,n=16); s.brackets(N,6.55,n=16); s.brackets(E,6.55,n=8)
    for i in range(8):
        u=-10.5+i*3.0
        s.dormer(u,-6.2,'S',7.15,w=1.1,h=1.7,depth=1.6); s.dormer(u,6.2,'N',7.15,w=1.1,h=1.7,depth=1.6)
    for v in (-4.0,0.0,4.0):
        s.dormer(11.6,v,'E',7.15,w=1.1,h=1.7,depth=1.6); s.dormer(-11.6,v,'W',7.15,w=1.1,h=1.7,depth=1.6)
    s.box(12.0,14.0,-6.6,6.6,0.25,0.5,mat='trim')  # front porch deck
    s.box(12.0,14.1,-6.7,6.7,3.65,3.9,mat='roof')  # porch roof / balcony floor
    for v in (-6.2,-3.1,0.0,3.1,6.2): s.column(13.8,v,0.5,3.65,0.13)
    # Stage 5: documented second-floor porch balustrade, made legible (dense
    # balusters + mid rail + side returns to facade + corner newel posts).
    s.rail(((13.85,-6.5),(13.85,6.5)),3.9,4.85,n=33)
    s.rail(((13.85,-6.5),(13.85,6.5)),4.32,4.42,n=2)
    s.rail(((12.05,-6.5),(13.85,-6.5)),3.9,4.85,n=5); s.rail(((13.85,6.5),(12.05,6.5)),3.9,4.85,n=5)
    for v in (-6.5,6.5): s.column(13.85,v,3.9,5.0,0.09)  # newel posts
    s.chimney(-8.0,0,9.6,11.2,0.8); s.chimney(6.0,0,9.6,11.2,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Brick block, steep mansard (hip) silver roof with 8+8 side and 3+3 end gabled dormers, bracketed cornice, east porch+balcony rail, 5-bay front/8-bay sides, arched windows, 3 entrances. Eave 7.0 m (2 brick floors), total 10.5 m mansard; Overture height 6.63 m approx eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
