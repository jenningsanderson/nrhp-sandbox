#!/usr/bin/env python3
"""Rosedale (Rt. 437, Middletown).
Evidence: NPS Text Sec.7 + Photos pp.1,3,5,7,9,11 viewed (N facade, rear, barn, lane, fanlight door, ell; barns not modelled). c.1801 two-story white-painted common-bond brick main block approx.45x25 ft, five-bay symmetrical north facade, belt course + water table, slate gable with box cornice, two interior gable-end chimneys, two gabled facade dormers (semi-elliptical 6/6), 6/6 sash, red panelled/louvered shutters, central six-panel door with semi-circular fanlight and brick steps; contemporary two-story brick ell at east gable/NE with two doors, small veranda porches with zig-zag bargeboard, 6/6 windows; later one-story wood wing and 1960s rear (south) wings/screened porch in footprint south bar.
MATCH: REASSIGNED. Top candidate 1c9d6765 (score 90, point-in, 323 m2, 251 m N) rejected: named Rosedale footprint matches published coordinates 39.459718,-75.745256 / 1143 Bunker Hill Road and farm complex (barn/stable, tenant house candidates between); NRHP point is offset north. Chosen footprint 474 m2 is merged main+ell+rear wings. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002107"; NAME="Rosedale"; GERS="39f6bae1-8033-4fca-aad6-86b760db9fdb"
ANG=0; EAVE=6.0; TOTAL=9.0
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.35, 0.12, 0.1, 1]; TEXTURE="brick"
ANCHOR=(-75.7453009642857, 39.4597936)
FOOTPRINTS=[
 {'gersId': '39f6bae1-8033-4fca-aad6-86b760db9fdb', 'version': 2, 'outline': [[-75.7453869, 39.4597365], [-75.7454701, 39.4597365], [-75.7454717, 39.4596863], [-75.7453724, 39.4596904], [-75.7453735, 39.4596723], [-75.7451616, 39.4596744], [-75.7451589, 39.4598276], [-75.7451777, 39.4598276], [-75.745175, 39.4599063], [-75.745241, 39.4599037], [-75.7452421, 39.4598504], [-75.7452973, 39.4598478], [-75.7452957, 39.4598753], [-75.7453896, 39.4598753], [-75.7453869, 39.4597365]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f0000007a97416bb4ef52c0852348a5d8ba434056e938c8b5ef52c0852348a5d8ba4340fce5eeceb5ef52c0aa752c00d7ba4340d355702eb4ef52c080249122d7ba434086730d33b4ef52c045b0bb8ad6ba43400b8f47bab0ef52c07a67599cd6ba4340b274f4aeb0ef52c02ae67ba1dbba434058cdcefdb0ef52c02ae67ba1dbba4340ffb27bf2b0ef52c0b8dcaa35deba4340daa84e07b2ef52c09a67db1fdeba43408dc6eb0bb2ef52c0b986be60dcba4340045372f3b2ef52c09b11ef4adcba43405d56bcecb2ef52c07dde9e31ddba4340d3b19476b4ef52c07dde9e31ddba43407a97416bb4ef52c0852348a5d8ba4340",-75.7453009642857,39.4597936)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-7.5,5.2,5.0,12.4,0,6.0)  # main block, north facade v=12.4
    s.roof_gable(-7.5,5.2,5.0,12.4,6.0,9.0,axis="u",over=0.35)
    s.walls(5.2,12.0,-4.0,12.4,0,5.6)  # east/NE ell
    s.roof_gable(5.2,12.0,-4.0,12.4,5.6,8.2,axis="v",over=0.35)
    # Stage 5: merged south/west footprint read as low, segmented, subordinate
    # rear additions (Photo p.3), never one dominant 26.5 m bar; the two-story
    # house + ell (eaves 6.0/5.6, ridges 9.0/8.2) carry the silhouette.
    s.walls(-14.5,-7.0,-12.6,-6.6,0,2.55)  # low 1-story west wing
    s.roof_gable(-14.5,-7.0,-12.6,-6.6,2.55,3.55,axis="u",over=0.25)
    s.walls(-7.0,0.5,-11.6,-7.8,0,2.3)  # recessed low link, set back both faces
    s.roof_shed_v(-7.0,0.5,-11.6,-7.8,2.3,2.85,over=0.2)
    s.walls(0.5,12.0,-13.2,-7.4,0,2.45)  # screened porch / rear south wing
    s.roof_shed_v(0.5,12.0,-13.2,-7.4,2.45,3.05,over=0.25)
    s.walls(5.2,12.0,-7.4,-4.0,0,2.45)  # low link ell to screened porch
    s.roof_shed_v(5.2,12.0,-7.4,-4.0,2.45,2.95,over=0.2)
    s.box(-7.65,5.35,4.85,12.55,0,0.3,mat='trim'); s.box(5.05,12.15,-4.15,12.55,0,0.3,mat='trim')
    s.box(-14.65,-6.85,-12.75,-6.45,0,0.3,mat='trim'); s.box(0.35,12.15,-13.35,-7.25,0,0.3,mat='trim')
def openings(s):
    F=((-7.5,12.4),(5.2,12.4))
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.0,1.1,3.1); s.win(F,t,1.0,4.0,5.7)
    s.win(F,0.5,1.15,0.35,3.15,"door"); s.win(F,0.5,1.1,3.2,3.85,"arch")  # door + fanlight
    s.win(F,0.5,1.0,4.0,5.7)
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,0.7,0.25,0.85)  # basement windows
    E=((12.0,-4.0),(12.0,12.4))  # ell east facade: two doors, windows between/above
    for t in (0.22,0.72): s.win(E,t,1.0,0.3,2.6,"door")
    for t in (0.42,0.57): s.win(E,t,0.95,1.1,2.9); s.win(E,t,0.95,3.9,5.4)
    s.win(E,0.22,0.95,3.9,5.4); s.win(E,0.88,0.95,1.1,2.9); s.win(E,0.88,0.95,3.9,5.4)
    SP=((12.0,-13.2),(0.5,-13.2))  # screened-porch glazing, Photo p.3
    for t in (0.15,0.38,0.62,0.85): s.win(SP,t,2.2,0.55,2.3)
    SW=((-7.0,-12.6),(-14.5,-12.6))  # west-wing south windows
    for t in (0.3,0.7): s.win(SW,t,1.0,0.8,2.2)
    NP=((0.5,-7.4),(12.0,-7.4))  # porch courtyard face, no longer blank
    for t in (0.2,0.5,0.8): s.win(NP,t,1.4,0.7,2.25)
    W=((-14.5,-12.6),(-14.5,-6.6)); s.win(W,0.5,1.0,0.85,2.2)
def refine(s):
    s.chimney(-6.7,8.7,6.0,9.55,w=0.95); s.chimney(4.4,8.7,6.0,9.55,w=0.95)
    s.chimney(8.6,10.8,5.6,8.7,w=0.8)  # ell chimney
    s.dormer(-3.6,10.9,"N",6.35,w=1.15,h=1.45,depth=1.5); s.dormer(1.4,10.9,"N",6.35,w=1.15,h=1.45,depth=1.5)
    s.band(-7.5,5.2,5.0,12.4,3.35,3.6,mat='trim',off=0.09)  # belt course
    s.band(-7.5,5.2,5.0,12.4,0.3,0.95,mat='trim',off=0.09)  # water table
    for v in (-0.4,7.8):  # ell veranda porches
        s.roof_shed_u(12.0,13.3,v-1.3,v+1.3,3.15,2.75,over=0.1)
        s.column(13.05,v-1.15,0.25,2.75,0.08); s.column(13.05,v+1.15,0.25,2.75,0.08)
    s.steps(((-7.5,12.4),(5.2,12.4)),0.5,w=2.0,top=0.4,n=3)
    for t in (0.12,0.31,0.5,0.69,0.88):  # dark shutters, Photos pp.1,3
        u=-7.5+12.7*t
        for h0,h1 in ((1.1,3.1),(4.0,5.7)):
            if t==0.5 and h0<2: continue  # centre ground bay is the door
            s.box(u-0.88,u-0.56,12.4,12.52,h0,h1,mat='accent')
            s.box(u+0.56,u+0.88,12.4,12.52,h0,h1,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story main block 45x25 ft in text; eave 6.0/ridge 9.0 m from Photos pp.1,3,11; Overture height 4.71 m below ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
