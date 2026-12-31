#!/usr/bin/env python3
"""Loup City Township Carnegie Library (07001326), 652 N St., Loup City.
Evidence: 1917 Neoclassical Revival one-story brick-veneer library, 32x52ft, clay-tile hipped roof, concrete-block foundation, raised basement; facade central entrance under closed pediment with modillions, modillioned eaves, decorative brick quoins/pilasters flanking entrance and at corners; arched entrance opening with 16-light arched window, modern glass door; 1/1 double-hung windows with divided-light transoms, two pairs on main facade flanking entrance over decorative sill rising to cornice, more modest windows other elevations, basement door west. Photos PDF not digitized; text only. Front assumed south long facade (not stated).
MATCH: score 90.0 point-in-footprint, area 166.4m2, 16.3x10.4m vs documented 15.8x9.8m; margin 67.6 over near-duplicate shifted footprint east (rejected).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.7deg; model rect u -8.0..8.0, v -5.1..5.1 metres in that frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07001326"; NAME="Loup City Township Carnegie Library"; GERS="4c8245f3-5a4e-4ebd-8ced-48575d1544e3"
ANG=-0.7; EAVE=4.9; TOTAL=7.1
U0,U1,V0,V1=-8.0,8.0,-5.1,5.1
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.55, 0.32, 0.22, 1]; ACCENT=[0.22, 0.25, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-98.96695487,41.27612025)
FOOTPRINTS=[{'gersId': '4c8245f3-5a4e-4ebd-8ced-48575d1544e3', 'version': 4, 'outline': [[-98.9670522, 41.2760748], [-98.9668591, 41.276073], [-98.9668576, 41.2761657], [-98.9670506, 41.2761675], [-98.9670522, 41.2760748]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009721e92ee4bd58c0f89f466b56a34440c295fd04e1bd58c080272d5c56a34440e6f8b2fee0bd58c073e3cc6559a34440f0243328e4bd58c0ea5be67459a344409721e92ee4bd58c0f89f466b56a34440",-98.96695487,41.27612025)
T,_th=uv_transform(ANG)
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.4,over=0.4)
    # Stage 2: openings/features
    s.win(S,0.5,1.6,0.5,3.6,'arch')
    for t in (0.14,0.26,0.74,0.86): s.win(S,t,1.05,1.5,4.5)
    for t in (0.2,0.4,0.6,0.8): s.win(N,t,0.95,1.7,4.2)
    for t in (0.3,0.7): s.win(E,t,0.95,1.7,4.2); s.win(W,t,0.95,1.7,4.2)
    s.win(W,0.5,1.0,0.2,2.3,'door')
    # Stage 3: materials/refinement
    s.box(-2.0,2.0,V0-0.9,V0+0.1,4.55,4.85,mat='trim')
    s.roof_gable(-2.1,2.1,V0-1.0,V0+0.15,4.85,5.9,axis='v',over=0.12,gable='trim')
    for u in (-1.75,1.75): s.column(u,V0-0.75,0.45,4.55,0.17)
    for u in (U0+0.25,U1-0.25,-2.25,2.25): s.box(u-0.28,u+0.28,V0-0.1,V0+0.12,0,4.8,mat='trim')
    s.band(U0,U1,V0,V1,4.55,4.9,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,0.0,0.8,mat='accent',off=0.06)
    s.steps(S,0.5,w=2.6,top=0.55,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 7.1m: 11.5ft reading-room ceiling + raised basement + hipped clay-tile roof; Overture 4.85m approx eave only.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
