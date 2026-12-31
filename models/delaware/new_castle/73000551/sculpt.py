#!/usr/bin/env python3
"""Woodstock (73000551). Evidence: NPS Text Sec.7 + Photos p.3 viewed. Brick; two-story east wing said 1743, two-and-a-half-story west wing 1833, porches front/side/rear + kitchen shed 1930s, widow's walk with balustrade on taller wing, large nine-over-nine windows, side-hall double-pile larger section. MATCH top candidate, exact name Woodstock, polygon-overlap 1.00, score 55 (dist is to park-polygon point, 345 m, not building). Footprint: straight north wall, deeper west/main block, shallower east wing set back on south, south porch protrusion. Anchor unverified.
Frame u at 7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean (closing vertex included), never the NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="73000551"; NAME="Woodstock"; GERS="d1456d62-bcb2-4f5d-9dc8-0578d538f245"
ANG=7; EAVE=7.2; TOTAL=11.0
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.58995079090909, 39.72179082727273)
FOOTPRINTS=[
 {'gersId': 'd1456d62-bcb2-4f5d-9dc8-0578d538f245', 'version': 2, 'outline': [[-75.5898402, 39.7218853], [-75.590103, 39.7218543], [-75.5900843, 39.7217553], [-75.5900387, 39.7217594], [-75.5900279, 39.7217285], [-75.5899367, 39.7217367], [-75.5899394, 39.7217615], [-75.5899126, 39.7217635], [-75.5899126, 39.72178], [-75.5898231, 39.7217893], [-75.5898402, 39.7218853]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000006e371cf1bfe552c0487bcdbc66dc434060915f3fc4e552c00d7dc1b865dc43408498f0f0c3e552c07a9b487a62dc4340f5f7ad31c3e552c0514aad9c62dc4340908e6104c3e552c0aa0b789961dc4340734ddc85c1e552c0576941de61dc4340cd672f91c1e552c086014bae62dc4340e51fc720c1e552c027f911bf62dc4340e51fc720c1e552c015747b4963dc4340393b63a9bfe552c0260d7f9763dc43406e371cf1bfe552c0487bcdbc66dc4340",-75.58995079090909,39.72179082727273)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-10.9,4.2,-1.6,9.7,0,7.2); s.roof_gable(-10.9,4.2,-1.6,9.7,7.2,10.0,axis="u",over=0.35)
    s.walls(4.2,11.8,-0.6,10.0,0,5.6); s.roof_gable(4.2,11.8,-0.6,10.0,5.6,8.2,axis="u",over=0.35)
    s.box(-6.4,1.6,-5.2,-1.6,0,0.22,mat='trim')  # low terrace filling south footprint protrusion; portico only at centre (stage 5, Photo p.3)
    s.box(-5.0,-1.7,-4.1,-1.6,3.05,3.28,mat='trim')  # small central portico flat roof / balcony floor
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    # Stage 5 (Photo p.3): taller west block 3 upper bays, door centred below middle bay; lower east wing 2 bays.
    W((-10.9,-1.6),(4.2,-1.6),[0.22,0.78],1.15,0.95,2.75); W((-10.9,-1.6),(4.2,-1.6),[0.22,0.50,0.78],1.15,4.15,6.45)
    s.win(((-10.9,-1.6),(4.2,-1.6)),0.50,1.25,0.1,2.7,"door")
    W((4.2,-0.6),(11.8,-0.6),[0.33,0.67],1.05,0.9,2.5); W((4.2,-0.6),(11.8,-0.6),[0.33,0.67],1.05,3.55,5.15)
    # North (unseen): same documented 3+2 rhythm per block, heights capped by each block's eave.
    W((4.2,9.7),(-10.9,9.7),[0.22,0.50,0.78],1.05,0.95,2.65); W((4.2,9.7),(-10.9,9.7),[0.22,0.50,0.78],1.05,4.15,6.45)
    W((11.8,10.0),(4.2,10.0),[0.33,0.67],1.05,0.9,2.5); W((11.8,10.0),(4.2,10.0),[0.33,0.67],1.05,3.55,5.15)
    W((-10.9,9.7),(-10.9,-1.6),[0.3,0.65],1.0,1.0,2.6); W((-10.9,9.7),(-10.9,-1.6),[0.3,0.65],1.0,4.2,6.3)
    W((11.8,-0.6),(11.8,10.0),[0.35,0.65],1.0,0.95,2.55); W((11.8,-0.6),(11.8,10.0),[0.5],1.0,3.6,5.1)
def refine(s):
    s.band(-10.9,4.2,-1.6,9.7,6.95,7.2,mat='trim',off=0.10); s.band(4.2,11.8,-0.6,10.0,5.35,5.6,mat='trim',off=0.10)
    s.chimney(-6.5,4.05,8.6,11.0,w=1.0); s.chimney(8.5,4.7,7.0,9.2,w=0.9)
    s.box(-4.2,1.2,3.1,5.0,9.85,10.05,mat='roof')  # widow's-walk platform on ridge
    for a,b in [((-4.2,3.1),(1.2,3.1)),((1.2,5.0),(-4.2,5.0)),((-4.2,5.0),(-4.2,3.1)),((1.2,3.1),(1.2,5.0))]: s.rail((a,b),10.05,10.95,n=10)
    for u in (-4.85,-1.85): s.column(u,-3.95,0.22,3.05,0.10)  # portico columns
    s.rail(((-5.0,-4.1),(-1.7,-4.1)),3.28,4.15,n=8); s.rail(((-5.0,-4.1),(-5.0,-1.7)),3.28,4.15,n=5); s.rail(((-1.7,-1.7),(-1.7,-4.1)),3.28,4.15,n=5)  # balcony rail over portico
    s.box(8.0,11.6,-2.3,-0.6,2.95,3.12,mat='trim'); s.rail(((8.0,-2.3),(11.6,-2.3)),3.12,4.0,n=8); s.rail(((11.6,-2.3),(11.6,-0.7)),3.12,4.0,n=4)  # end side balcony (stage 5: moved from block junction)
    for u in (8.2,11.4): s.column(u,-2.1,0,2.95,0.09)
    # Light shutters (Photo p.3) flanking the 3 west + 2 east front bays, both floors (door bay ground floor excepted).
    for u,h0,h1 in [(-7.58,0.95,2.75),(0.88,0.95,2.75),(-7.58,4.15,6.45),(-3.35,4.15,6.45),(0.88,4.15,6.45)]:
        s.box(u-0.95,u-0.62,-1.78,-1.58,h0,h1,mat='trim'); s.box(u+0.62,u+0.95,-1.78,-1.58,h0,h1,mat='trim')
    for u in (6.71,9.29):
        for h0,h1 in [(0.9,2.5),(3.55,5.15)]:
            s.box(u-0.88,u-0.58,-0.78,-0.58,h0,h1,mat='trim'); s.box(u+0.58,u+0.88,-0.78,-0.58,h0,h1,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main (west, 1833) eave 7.2/ridge 10.0 m, widow walk rail to 11.0; east 1743 wing eave 5.6/ridge 8.2, from Text storeys + Photo proportions; Overture height 4.51 m below eaves, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
