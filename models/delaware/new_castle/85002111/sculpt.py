#!/usr/bin/env python3
"""Misty Vale (Rt. 423, Odessa).
Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed (N facade with wraparound screened porch and cross gable; W view two gables + east addition). Mid-19th-c. 2.5-story five-bay frame vernacular Victorian cross-gable house, white aluminium siding, stone foundation, frame three-bay gable wing parallel to main block (south) as one unit, hipped-roof frame addition east, enclosed porch south wing; two interior chimneys main (corbelled caps), one south wing; composition-shingle gables, boxed cornices, two pedimented dormers south wing, 2/2 sash north section, segmental-arched gable attic windows, 6/6 south wing, double-leaf centre front door with transom, one-story six-by-four-bay wraparound porch north+east on 4x4 posts.
MATCH: REASSIGNED. Top candidate d926779e (score 35.5, dist 4.5 m, 194 m2) rejected as likely outbuilding/north of house; named Misty Vale footprint 125 m S matches published coordinates 39.488894,-75.639342 / 216 Manchester Way, 283 m2 L-plan (main+parallel south wing, SE notch). Anchor unverified.
Frame u at -17 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002111"; NAME="Misty Vale"; GERS="ef7e7678-4add-4fe8-92cd-9d592ca1a314"
ANG=-17; EAVE=6.0; TOTAL=9.6
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="siding"
ANCHOR=(-75.63934363333334, 39.4888897)
FOOTPRINTS=[
 {'gersId': 'ef7e7678-4add-4fe8-92cd-9d592ca1a314', 'version': 2, 'outline': [[-75.63927, 39.4888581], [-75.6392294, 39.4889582], [-75.6394147, 39.489003], [-75.6394806, 39.4888405], [-75.6393462, 39.488808], [-75.6393209, 39.4888704], [-75.63927, 39.4888581]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000017d4b7cce9e852c03ef1f7e692be434012e96d22e9e852c0360eab2e96be43403a45a22bece852c0ac527aa697be43404bdb0940ede852c0eb3a545392be43409af4520cebe852c0f702b34291be43408e4935a2eae852c0c1fd254e93be434017d4b7cce9e852c03ef1f7e692be4340",-75.63934363333334,39.4888897)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-9.5,5.0,-1.0,8.5,0,6.0)  # main block, north facade v=8.5
    s.roof_gable(-9.5,5.0,-1.0,8.5,6.0,9.1,axis="u",over=0.4)
    s.walls(-1.2,3.4,-1.0,8.6,0,6.0)  # cross-gable bay
    s.roof_gable(-1.2,3.4,-1.0,8.6,6.0,9.6,axis="v",over=0.4)
    s.walls(-9.5,2.4,-8.6,-1.0,0,5.4)  # parallel south wing
    s.roof_gable(-9.5,2.4,-8.6,-1.0,5.4,8.1,axis="u",over=0.35)
    s.walls(5.0,7.1,-1.0,4.5,0,3.4)  # east hipped addition / enclosed porch
    s.roof_hip(5.0,7.1,-1.0,4.5,3.4,4.8,inset=1.0,over=0.25)
    s.box(-9.65,5.15,-1.15,8.65,0,0.3,mat='trim'); s.box(-9.65,2.55,-8.75,-0.85,0,0.3,mat='trim'); s.box(4.85,7.25,-1.15,4.65,0,0.3,mat='trim')
def openings(s):
    F=((-9.5,8.5),(5.0,8.5))
    for t in (0.12,0.32,0.72,0.9): s.win(F,t,0.95,1.2,3.1); s.win(F,t,0.95,4.0,5.7)
    s.win(F,0.52,1.5,0.3,3.0,"door")  # double-leaf centre door
    s.win((( -1.2,8.6),(3.4,8.6)),0.5,0.8,6.7,8.3,"arch")  # cross-gable attic window
    W=((-9.5,8.5),(-9.5,-8.6))
    for t in (0.18,0.45,0.75): s.win(W,t,0.9,1.2,3.0); s.win(W,t,0.9,4.0,5.6)
    S=((2.4,-8.6),(-9.5,-8.6))  # south wing 6/6 + centre door
    for t in (0.18,0.82): s.win(S,t,0.95,1.1,2.9); s.win(S,t,0.95,3.8,5.2)
    s.win(S,0.5,1.05,0.25,2.85,"door")
    E=((7.1,-1.0),(7.1,4.5)); s.win(E,0.5,1.1,0.9,2.7)
def refine(s):
    s.chimney(-6.5,3.7,6.0,9.6,w=0.85); s.chimney(4.2,3.7,6.0,9.6,w=0.85); s.chimney(-3.5,-4.8,5.4,8.6,w=0.8)
    # wraparound porch north + east (screened in Photo p.1): flat/shed roof on posts
    s.roof_shed_v(-9.5,7.1,8.5,10.15,3.55,3.25,over=0.1)
    s.roof_shed_u(5.0,7.1,4.5,8.5,3.55,3.25,over=0.1)
    for u in (-9.2,-6.5,-3.8,-1.1,1.6,4.3,6.9): s.column(u,9.95,0.25,3.25,0.09)
    for v in (5.2,6.8,8.4): s.column(6.9,v,0.25,3.25,0.09)
    s.band(-9.5,7.1,8.5,10.15,0.3,3.1,mat='accent',off=0.02)  # porch screening band (approx.)
    s.dormer(-6.0,-7.2,"S",5.75,w=1.05,h=1.35,depth=1.4); s.dormer(-1.0,-7.2,"S",5.75,w=1.05,h=1.35,depth=1.4)
    s.steps(((-9.5,10.15),(5.0,10.15)),0.55,w=2.2,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2.5-story cross-gable main block eave 6.0/cross ridge 9.6 m from Photos pp.1,3; Overture height 5.07 m below ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
