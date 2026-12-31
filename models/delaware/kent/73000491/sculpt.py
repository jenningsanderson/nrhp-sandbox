#!/usr/bin/env python3
"""Tharp House (E of Farmington on U.S. 13, Farmington). Evidence: NPS Text Sec.7 + Photos pp.1-8 viewed (SE side-front, west side, NE side-front, front-door detail). Sec.7: two-story-and-attic structure with east frontage, composite of three distinct parts; south three-bay back portion (east facade Flemish bond, south gable/west English-garden-wall bond, former center-bay doorway now window); north section frame sheathed in cedar shingle, four-bay facade, entry visually in center of house facade due to close fenestration in northern three bays; rear wing (kitchen outbuilding joined to main body) with added modern core. Photos: white-painted brick/shingle, dark shutters, pedimented columned entry portico, pale shingle roofs, glass sun porch at rear-wing junction, chimneys at gables.
MATCH: Top candidate point-in-footprint, score 90, dist 0, but area 397.4 m2 as a plain 24.6x16.1 m ML rectangle - clearly merged/oversize (main block + rear wing + porches + yard corners). Stage-5: modelled at photo scale inside the rectangle -- east main block 7.7 m deep (7 bays: south 3 brick + north 4 shingle, seam/courses marked), portico short of the east edge, lower rear wing west, white-framed glazed sun porch at the junction; rectangle corners left as yard. Identity confident, footprint fit poor. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000491"; NAME="Tharp House"; GERS="0570f985-0e34-4a89-b881-c38ed415d65a"
ANG=0; EAVE=6.6; TOTAL=9.9
WALL=[0.9, 0.88, 0.83, 1]; ROOF=[0.62, 0.62, 0.6, 1]; ACCENT=[0.12, 0.13, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-75.57591485, 38.8715075)
FOOTPRINTS=[
 {'gersId': '0570f985-0e34-4a89-b881-c38ed415d65a', 'version': 4, 'outline': [[-75.5760601, 38.8714383], [-75.5757761, 38.8714307], [-75.5757696, 38.8715767], [-75.5760536, 38.8715843], [-75.5760601, 38.8714383]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f4812e2bdee452c0ad7d4b4a8b6f434061d4ff83d9e452c07d9d8a0a8b6f4340fc81bc68d9e452c0513a47d38f6f43408e2feb0fdee452c0811a0813906f4340f4812e2bdee452c0ad7d4b4a8b6f4340",-75.57591485,38.8715075)
T,_th=uv_transform(ANG)

def massing(s):
    # u east, v north. Stage-5: massing pulled in from the merged ML
    # rectangle (24.6x16.1 m) to photo scale -- main block 7.7 m deep
    # (was 9.4, stretched to the rectangle edges), corners left as yard.
    s.box(2.5,10.4,-8.0,8.0,0,0.45,mat='trim'); s.box(-11.7,2.7,-3.3,4.3,0,0.4,mat='trim')
    s.walls(2.6,10.3,-7.9,7.9,0,6.6)                    # main block: south brick 3 bays + north shingle 4 bays
    s.roof_gable(2.6,10.3,-7.9,7.9,6.6,9.9,axis="v",over=0.32)
    s.walls(-11.6,2.6,-3.2,4.2,0,5.0)                   # rear kitchen wing
    s.roof_gable(-11.6,2.6,-3.2,4.2,5.0,7.4,axis="u",over=0.3)
    # glass sun porch at junction (west photo): white framing, not a solid
    # dark box -- low trim base, accent glazing, trim posts/header.
    s.walls(-2.2,2.65,-6.1,-3.2,0,0.55,mat='trim')
    s.walls(-2.2,2.65,-6.1,-3.2,0.55,2.75,mat='accent',sides="SW")
    for u in (-2.2,-0.6,1.0,2.6): s.box(u-0.07,u+0.07,-6.17,-6.03,0.55,2.9,mat='trim')
    for v in (-6.1,-4.65,-3.25): s.box(-2.27,-2.13,v-0.07,v+0.07,0.55,2.9,mat='trim')
    s.band(-2.2,2.65,-6.1,-3.2,2.75,2.95,mat='trim',off=0.06)
    s.roof_shed_v(-2.2,2.65,-6.1,-3.2,3.0,3.5,over=0.15)
def openings(s):
    E=((10.3,-7.9),(10.3,7.9))                          # east frontage, 7 bays
    bays=[-6.3,-4.1,-1.9,0.55,2.65,4.75,6.85]
    for v in bays: s.win(E,(v+7.9)/15.8,1.0,4.0,6.05)
    for v in bays:
        if abs(v-0.55)<0.1: continue
        s.win(E,(v+7.9)/15.8,1.0,1.25,3.35)
    s.win(E,(0.55+7.9)/15.8,1.35,0.45,3.3,"door")       # entry, visually center
    for v in (-6.3,-1.9,2.65,6.85): s.win(((2.6,7.9),(2.6,-7.9)),(7.9-v)/15.8,0.9,1.3,3.2)
    S=((10.3,-7.9),(2.6,-7.9)); N=((2.6,7.9),(10.3,7.9))
    for t in (0.32,0.68):
        s.win(S,t,0.95,4.0,6.0); s.win(S,t,0.95,1.25,3.3)
        s.win(N,t,0.95,4.0,6.0); s.win(N,t,0.95,1.25,3.3)
    s.win(S,0.5,0.75,7.6,8.8); s.win(N,0.5,0.75,7.6,8.8)  # attic gable windows
    WS=((-11.6,-3.2),(2.6,-3.2)); WN=((2.6,4.2),(-11.6,4.2)); WW=((-11.6,4.2),(-11.6,-3.2))
    for t in (0.18,0.45,0.72): s.win(WS,t,0.9,1.2,3.1); s.win(WS,t,0.9,3.6,4.75)
    for t in (0.25,0.55,0.85): s.win(WN,t,0.9,1.2,3.1)
    s.win(WW,0.5,1.05,0.4,2.9,"door"); s.win(WW,0.5,0.75,5.6,6.7)
def refine(s):
    s.band(2.6,10.3,-7.9,7.9,6.3,6.6,mat='trim',off=0.09)
    s.band(-11.6,2.6,-3.2,4.2,4.75,5.0,mat='trim',off=0.08)
    # brick/shingle seam (Sec.7): junction strip + regular shingle courses
    # on the north section's east face only; south brick face left plain.
    s.box(10.28,10.4,-0.78,-0.58,0,6.6,mat='trim')
    for h in (1.1,2.2,3.3,4.4,5.5): s.box(10.3,10.36,-0.58,7.9,h,h+0.07,mat='trim')
    for v in (-6.3,-4.1,-1.9,0.55,2.65,4.75,6.85):       # dark shutters, east front
        for h0,h1 in ((1.25,3.35),(4.0,6.05)):
            if abs(v-0.55)<0.1 and h0<2: continue
            s.box(10.22,10.42,v-0.8,v-0.54,h0,h1,mat='accent'); s.box(10.22,10.42,v+0.54,v+0.8,h0,h1,mat='accent')
    # pedimented entry portico (front-door detail photo), stouter columns,
    # stopping short of the merged rectangle's east edge
    s.box(10.3,11.95,-0.8,1.9,0,0.4,mat='trim')
    for v in (-0.5,1.6): s.column(11.65,v,0.4,3.55,0.19)
    s.roof_gable(10.25,12.0,-0.9,2.0,3.55,4.75,axis="u",over=0.15)
    s.chimney(6.45,-7.4,8.0,10.75,w=0.95); s.chimney(6.45,7.4,8.0,10.75,w=0.95)
    s.chimney(-8.8,0.5,6.2,8.3,w=0.85); s.chimney(-1.2,0.5,6.2,8.1,w=0.8)
    s.steps(((10.3,-7.9),(10.3,7.9)),(0.55+7.9)/15.8,w=2.2,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.6/ridge 9.9 m (two-story-and-attic, Photos SE/NE proportions), rear wing eave 5.0/ridge 7.4 m. Overture height 4.19 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
