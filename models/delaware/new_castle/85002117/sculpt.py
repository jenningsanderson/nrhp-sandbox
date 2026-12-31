#!/usr/bin/env python3
"""Vail, A. M., House (Rt. 299, Odessa).
Evidence: NPS Text Sec.7 + Photos pp.1,3,5 viewed (barn not modelled; south facade; rear/service wing + shed). Late Federal five-bay two-story timber-frame weatherboard house (asbestos shingle at porch removal), centre-hall, stone-nogged, 6/6 sash, panelled shutters first floor/louvered second, tetra-style Greek Revival porch across south elevation removed early 20th c. (not modelled), interior chimney piles at each gable end, later frame rear/service additions (cooking/servants) with own gable-end chimney, smoke house/granary/barn outbuildings not modelled.
MATCH: top candidate chosen, point-in-footprint, score 90, 357 m2. Footprint is a clean 29.1x12.2 m rectangle merging main block + in-line service wing (Photo p.5); modelled subdivided west main / east lower wing. Anchor unverified.
Frame u at -16 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002117"; NAME="Vail, A. M., House"; GERS="b89b9efd-6b9c-47d1-b062-365043a44d2e"
ANG=-16; EAVE=6.0; TOTAL=8.8
WALL=[0.78, 0.76, 0.7, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.92, 0.92, 0.9, 1]; TEXTURE="siding"
ANCHOR=(-75.7005905, 39.45308675)
FOOTPRINTS=[
 {'gersId': 'b89b9efd-6b9c-47d1-b062-365043a44d2e', 'version': 4, 'outline': [[-75.700733, 39.453177], [-75.700773, 39.453071], [-75.700448, 39.452997], [-75.700408, 39.453102], [-75.700733, 39.453177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000978e39cfd8ec52c0522635b401ba4340de3aff76d9ec52c00de2033bfeb943401c23d923d4ec52c0d31742cefbb94340d576137cd3ec52c048e00f3fffb94340978e39cfd8ec52c0522635b401ba4340",-75.7005905,39.45308675)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-14.5,-1.0,-6.0,6.0,0,6.0)  # main block, south facade v=-6
    s.roof_gable(-14.5,-1.0,-6.0,6.0,6.0,8.8,axis="u",over=0.4)
    # Stage 5: rear service wing narrower (8.0 m vs main 12.0 m), lower
    # (eave 4.7/ridge 6.7 vs 6.0/8.8) and recessed on the south face,
    # near-flush at the rear, per Photo p.5 -- not a second equal house.
    s.walls(-1.0,11.0,-2.8,5.2,0,4.7)  # rear service wing
    s.roof_gable(-1.0,11.0,-2.8,5.2,4.7,6.7,axis="u",over=0.35)
    s.walls(11.0,14.5,-1.5,4.2,0,2.7)  # small end shed/utility (Photo p.5)
    s.roof_gable(11.0,14.5,-1.5,4.2,2.7,4.0,axis="v",over=0.25)
    s.box(-14.65,-0.85,-6.15,6.15,0,0.3,mat='trim'); s.box(-1.15,11.15,-2.95,5.35,0,0.3,mat='trim'); s.box(10.85,14.65,-1.65,4.35,0,0.3,mat='trim')
def openings(s):
    F=((-14.5,-6.0),(-1.0,-6.0))  # five-bay south facade
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.0,1.1,3.1); s.win(F,t,1.0,4.0,5.7)
    s.win(F,0.5,1.1,0.3,3.0,"door"); s.win(F,0.5,1.0,4.0,5.7)
    R=((-1.0,6.0),(-14.5,6.0))
    for t in (0.18,0.42,0.68,0.88): s.win(R,t,0.95,1.1,3.0); s.win(R,t,0.95,4.0,5.6)
    W=((-14.5,6.0),(-14.5,-6.0))  # gable end, Photo p.5: single offset
    s.win(W,0.62,0.9,1.2,3.0); s.win(W,0.62,0.9,4.0,5.6)  # windows below
    for t in (0.38,0.62): s.win(W,t,0.55,6.5,7.3)  # two small attic windows
    SF=((11.0,-2.8),(-1.0,-2.8))  # wing south face behind sun porch
    for t in (0.3,0.62): s.win(SF,t,0.95,3.3,4.5)  # two upper windows, p.5
    s.win(SF,0.88,1.0,0.25,2.55,"door")
    SR=((11.0,5.2),(-1.0,5.2))
    for t in (0.25,0.55,0.85): s.win(SR,t,0.95,1.0,2.6); s.win(SR,t,0.9,3.3,4.5)
def refine(s):
    s.chimney(-13.7,0,6.0,9.3,w=1.0); s.chimney(-1.8,0,6.0,9.3,w=1.0); s.chimney(10.2,1.2,4.7,7.2,w=0.9)
    s.band(-14.5,-1.0,-6.0,6.0,5.75,6.0,mat='trim',off=0.08)
    s.roof_shed_v(0.5,8.5,-4.6,-2.8,2.55,2.95,over=0.1)  # sun porch, wing south face, Photo p.5
    for u in (1.0,3.5,6.0,8.2): s.column(u,-4.45,0.25,2.55,0.08)
    SP=((8.5,-4.6),(0.5,-4.6))
    for t in (0.18,0.5,0.82): s.win(SP,t,1.8,0.6,2.4)  # sun-porch glazing
    for t in (0.12,0.31,0.69,0.88):  # pale shutters, Photo p.3
        u=-14.5+13.5*t
        for h0,h1 in ((1.1,3.1),(4.0,5.7)):
            s.box(u-0.85,u-0.56,-6.12,-6.0,h0,h1,mat='trim')
            s.box(u+0.56,u+0.85,-6.12,-6.0,h0,h1,mat='trim')
    s.steps(((-14.5,-6.0),(-1.0,-6.0)),0.5,w=1.9,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story five-bay main block eave 6.0/ridge 8.8 m from Photos pp.3,5; Overture height 5.36 m below ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
