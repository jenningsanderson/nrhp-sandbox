#!/usr/bin/env python3
"""Main Office of the New Castle Leather Company (Eleventh and Poplar Sts., Wilmington).
Evidence: NPS Text Sec.7 + Photos pp.1,3,5,7,9 viewed (1917 view, north side from 11th St, NE corner/Poplar, NW corner entrance, front door). Completed 1917 administration/payroll office, Spanish Colonial design, red tile mansard/hip and flat roof, stucco walls over dark base, chamfered corner entrance, large multi-light industrial sash: tall ground and second floors, smaller third floor under deep eaves, few alterations since construction.
MATCH: top candidate chosen, exact name, point-in-footprint, score 113.5, 230 m2; footprint long rectangle with chamfered NE corner strip. Anchor unverified.
Frame u at -28 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003191"; NAME="Main Office of the New Castle Leather Company"; GERS="dcc265c2-1ece-47ff-8282-83d6ddd1efb7"
ANG=-28; EAVE=10.6; TOTAL=12.15
WALL=[0.85, 0.8, 0.72, 1]; ROOF=[0.55, 0.25, 0.18, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-75.54345063333334, 39.74483525)
FOOTPRINTS=[
 {'gersId': 'dcc265c2-1ece-47ff-8282-83d6ddd1efb7', 'version': 1, 'outline': [[-75.5435599, 39.7448977], [-75.5436002, 39.7448348], [-75.5433628, 39.7447379], [-75.5433239, 39.7448028], [-75.543336, 39.7448313], [-75.543521, 39.744907], [-75.5435599, 39.7448977]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000b17a76afc9e252c0cd2ecece58df434057467e58cae252c01b7629bf56df43403bf7c374c6e252c0bd4b4e9253df4340a7689bd1c5e252c010fcb9b255df434053af5b04c6e252c0c244cda156df43401cec4d0cc9e252c0dec7d11c59df4340b17a76afc9e252c0cd2ecece58df4340",-75.54345063333334,39.74483525)
T,_th=uv_transform(ANG)

def massing(s):
    s.prism([(-11.5,1.7),(-11.3,-6.1),(11.7,-6.0),(11.3,1.9),(8.9,4.2),(-9.0,4.2)],0,10.6)  # footprint prism
    s.roof_hip(-11.5,11.7,-6.1,4.2,10.6,11.9,inset=4.8,over=0.7)  # shallow red-tile hip, deep eaves
    s.prism([(-11.55,1.75),(-11.35,-6.15),(11.75,-6.05),(11.35,1.95),(8.95,4.25),(-9.05,4.25)],0,0.85,mat='accent')  # dark base
def openings(s):
    # Stage 5 (Photos pp.1,3,5,7): three wide industrial-sash bays on the
    # two lower floors, five small windows on the third; door in the
    # chamfered corner bay, not on the east short facade.
    L=((-11.3,-6.1),(11.7,-6.0))  # long street facade
    for t in (0.18,0.5,0.82):
        s.win(L,t,3.6,1.0,3.9); s.win(L,t,3.6,4.6,7.6)
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(L,t,1.15,8.6,10.0)
    N=((8.9,4.2),(-9.0,4.2))  # opposite long facade, same rhythm
    for t in (0.18,0.5,0.82):
        s.win(N,t,3.0,1.0,3.9); s.win(N,t,3.0,4.6,7.6)
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(N,t,1.0,8.6,10.0)
    E=((11.7,-6.0),(11.3,1.9))  # east short facade: window stack, no door
    s.win(E,0.5,2.4,1.0,3.9); s.win(E,0.5,2.4,4.6,7.6); s.win(E,0.5,1.1,8.6,10.0)
    W=((-11.5,1.7),(-11.3,-6.1))
    s.win(W,0.5,2.2,1.0,3.9); s.win(W,0.5,2.2,4.6,7.6); s.win(W,0.5,1.1,8.6,10.0)
    C=((11.3,1.9),(8.9,4.2))  # chamfered corner bay: entrance + stack
    s.win(C,0.5,1.5,0.25,3.6,"door"); s.win(C,0.5,1.5,3.7,4.3)  # door + transom
    s.win(C,0.5,1.6,4.6,7.6); s.win(C,0.5,1.0,8.6,10.0)
def refine(s):
    s.band(-11.4,11.6,-6.1,1.9,4.15,4.5,mat='trim',off=0.09)  # floor band
    s.band(-11.4,11.6,-6.1,1.9,7.95,8.3,mat='trim',off=0.09)
    s.band(-11.4,11.6,-6.1,1.9,10.25,10.6,mat='trim',off=0.14)  # eave cornice
    s.steps(((11.3,1.9),(8.9,4.2)),0.5,w=2.0,top=0.5,n=3)  # chamfer entrance steps
    s.box(-6.0,6.0,-3.0,0.5,11.8,12.15,mat='roof')  # low flat roof behind tile hip

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Three-story office eave 10.6/tile hip ridge 12.6 m from Photos pp.1,3,5,7; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
