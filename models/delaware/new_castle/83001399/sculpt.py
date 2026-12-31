#!/usr/bin/env python3
"""Morrow, James, House (1210 Ogletown Rd., Newark).
Evidence: NPS Text (White Clay Creek Hundred MRA N-224) + Photos p.1 viewed (SE view: facade, east endwall, east shed wing). Stuccoed 1.5-story gambrel dwelling, late 1860s, five-bay centre-hall double-pile on raised basement; transom-topped paneled centre doors behind recent one-bay flat-roof porch with semicircular stairs; 2/2 sash + louvered shutters, basement 6/6; asphalt gambrel, three gable dormers facade and rear, molded box cornice/partial returns/scroll brackets/paneled frieze; two stuccoed interior end chimneys with corbeled caps at EACH endwall; 20th-c. one-story shed-roof frame wing at east endwall (Photo p.1) added stage-5 (not in Overture footprint; ~5.4x7.0 m from photo proportions, south window+door, east door+paired window).
MATCH: top candidate, exact name 'James Morrow House', polygon-overlap 1.00, score 46.7, dist 261.8 m from NRHP point (point sits in the farm parcel/industrial park, footprint is the named house); huge unnamed candidates (3697/1571 m2) are neighbouring warehouses, rejected by size/name. Footprint = main block 14.6x11.8 m + centre porch protrusion south. Anchor unverified.
Frame u at -17.8 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001399"; NAME="Morrow, James, House"; GERS="be8763ce-c925-40b4-961d-465cea752969"
ANG=-17.8; EAVE=4.7; TOTAL=9.0
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.15, 0.18, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-75.72614885, 39.686476025)
FOOTPRINTS=[
 {'gersId': 'be8763ce-c925-40b4-961d-465cea752969', 'version': 1, 'outline': [[-75.7260362, 39.6865359], [-75.726198, 39.6865762], [-75.7262406, 39.6864749], [-75.7261794, 39.6864596], [-75.7261874, 39.6864405], [-75.7261412, 39.686429], [-75.7261312, 39.6864528], [-75.7260768, 39.6864393], [-75.7260362, 39.6865359]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000093ad896077ee52c0d5038b68e0d74340eb1a2d077aee52c0219b9abae1d74340c181dab97aee52c02f83d668ded74340da8129b979ee52c03b037ee8ddd743401b71b7da79ee52c030134548ddd74340ce91f01879ee52c05303cde7dcd74340bc26ffee78ee52c0b21f73afddd743409998d30a78ee52c03618343eddd7434093ad896077ee52c0d5038b68e0d74340",-75.72614885,39.686476025)
T,_th=uv_transform(ANG)

def _gambrel(s,u0,u1,vc,half,eave,breakh,ridge):
    # four roof planes + gambrel end profiles, axis u
    prof=[(vc-half,eave),(vc-half*0.78,breakh),(vc,ridge),(vc+half*0.78,breakh),(vc+half,eave)]
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad("roof",(s.T(u0-0.35,v0),h0),(s.T(u1+0.35,v0),h0),(s.T(u1+0.35,v1),h1),(s.T(u0-0.35,v1),h1))
    for u in (u0,u1):
        for i in range(1,len(prof)-1):
            s.B.g.triangle("wall",P(s.T(u,prof[0][0]),prof[0][1]),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
def massing(s):
    s.box(-7.6,7.3,-2.7,9.4,0,0.35,mat='trim')                 # raised-basement plinth
    s.walls(-7.45,7.17,-2.53,9.26,0,1.35,mat='trim')           # exposed raised basement
    s.walls(-7.45,7.17,-2.53,9.26,1.35,4.7)                    # stuccoed first story, 5-bay double pile
    _gambrel(s,-7.45,7.17,3.36,6.15,4.7,6.9,8.1)               # asphalt gambrel, ridge along u
    s.box(-1.94,2.21,-4.75,-2.45,3.85,4.12,mat='roof')         # recent flat-roof centre porch (footprint protrusion)
    s.box(-1.94,2.21,-4.75,-2.45,0,0.9,mat='trim')             # porch deck over basement entry level
    s.walls(7.17,12.6,-0.4,6.6,0,3.15,mat='trim')             # stage-5: east one-story frame wing, pale siding (Photo p.1)
    s.roof_shed_u(7.17,12.6,-0.4,6.6,4.05,3.15,over=0.25)     # shed roof falling east from endwall
def openings(s):
    south=((7.17,-2.53),(-7.45,-2.53)); north=((-7.45,9.26),(7.17,9.26))
    for u in (-5.8,-2.9,3.0,5.9): s.win(south,(7.17-u)/14.62,0.95,1.85,3.85)   # facade 2/2 sash, shutters=accent
    s.win(south,(7.17-0.14)/14.62,1.5,0.95,3.55,"door")        # transom-topped paneled centre doors
    s.win(south,(7.17-0.14)/14.62,1.5,3.6,4.05)                # transom
    for u in (-5.8,-2.9,3.0,5.9): s.win(south,(7.17-u)/14.62,0.8,0.35,1.2)     # basement 6/6
    for u in (-5.8,-2.9,0.14,3.0,5.9): s.win(north,(u+7.45)/14.62,0.95,1.85,3.85)
    east=((7.17,-2.53),(7.17,9.26)); west=((-7.45,9.26),(-7.45,-2.53))
    for t in (0.32,0.68): s.win(west,t,0.8,2.0,3.7); s.win(west,t,0.7,5.0,6.3)
    s.win(east,0.10,0.8,2.0,3.7)                              # east endwall sash south of wing (Photo p.1)
    for t in (0.32,0.68): s.win(east,t,0.7,5.0,6.3)           # gambrel-level sash above wing roof
    s.win(((12.6,-0.4),(7.17,-0.4)),0.38,0.85,1.15,2.55)      # wing south window
    s.win(((12.6,-0.4),(7.17,-0.4)),0.72,0.95,0.15,2.45,"door")  # wing south door
    s.win(((12.6,-0.4),(12.6,6.6)),0.22,0.95,0.15,2.45,"door")   # wing east door (Photo p.1)
    s.win(((12.6,-0.4),(12.6,6.6)),0.68,1.5,1.15,2.55)        # wing east paired window
def refine(s):
    s.band(-7.45,7.17,-2.53,9.26,4.35,4.72,mat='trim',off=0.12)  # molded box cornice / paneled frieze
    for u in (-6.2,-4.4,-2.6,2.9,4.7,6.4): s.box(u-0.09,u+0.09,-2.78,-2.5,3.95,4.35,mat='trim')  # scroll brackets, facade
    for u in (-4.4,0.14,4.6):
        s.dormer(u,-2.15,"S",5.05,w=1.05,h=1.25,depth=1.5)     # three facade gable dormers
        s.dormer(u,8.85,"N",5.05,w=1.05,h=1.25,depth=1.5)      # three rear gable dormers
    for u in (-6.85,6.55):
        for v in (0.1,6.6): s.chimney(u,v,5.6,9.0,w=0.95,mat='wall')  # two stuccoed chimneys per endwall, corbeled caps
    for u,v in ((-1.75,-4.55),(2.0,-4.55)): s.column(u,v,0.9,3.85,0.11)  # porch columns
    s.steps(((2.21,-4.75),(-1.94,-4.75)),0.5,w=2.4,top=0.9,n=4)         # porch stair (semicircular sides simplified)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Raised basement + 1.5 stories: eave 4.7 m, gambrel ridge 8.0 m, chimneys 9.0 m from Photo p.1 proportions; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
