#!/usr/bin/env python3
"""Frederick Hotel (02000770), 810 O St., Loup City.
Evidence: 1913 Commercial-style two-story red brick hotel, 50x80ft, SE corner of 8th and O; stone belt course between floors and below cornice; six 1/1 double-hung windows retained on primary east facade second floor, 2/2 windows on secondary north facade, first-floor windows replaced in original masonry openings; two entrances with extended brick porches (later glass-enclosed sides) separated by basement stair; sign 'THE FREDERICK' over east entrance. Photos 1-3 viewed (main, side, rear).
MATCH: score 90.0 point-in-footprint but chosen GERS footprint is a merged 1985.5m2 L-shaped block (62x34.7m), far larger than documented 50x80ft (372m2) hotel - footprintProblem too-big/merged. Hotel modeled as the SE-corner 24.4x15.2m sub-rectangle of that footprint (east primary + north secondary facades, NRHP point inside it); rest of merged footprint is not the hotel and is not modeled. Identity of sub-rectangle inferred from corner/dimensions/facades, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg; model rect u 2.4..26.8, v -20.0..-4.8 metres in that frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000770"; NAME="Frederick Hotel"; GERS="b63df942-3795-4c8a-8a76-234ce80180ad"
ANG=0.0; EAVE=7.7; TOTAL=8.2
U0,U1,V0,V1=2.4,26.8,-20.0,-4.8
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-98.96920815,41.27510713)
FOOTPRINTS=[{'gersId': 'b63df942-3795-4c8a-8a76-234ce80180ad', 'version': 4, 'outline': [[-98.9696289, 41.2752371], [-98.9696276, 41.2749247], [-98.9688873, 41.2749265], [-98.9688883, 41.2751583], [-98.9691082, 41.2751578], [-98.9691086, 41.2752384], [-98.9696289, 41.2752371]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006ab05f660ebe58c0ac9223f83aa3444022d3eb600ebe58c06aae89bb30a34440a0c0e03f02be58c0e126a3ca30a34440887e124402be58c08adc1d6338a34440445266de05be58c0a21eec5e38a344406ed113e005be58c03b4d0b033ba344406ab05f660ebe58c0ac9223f83aa34440",-98.96920815,41.27510713)
T,_th=uv_transform(ANG)
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.25,U1+0.25,V0-0.25,V1+0.25,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    for i in range(6): s.win(E,0.1+i*0.16,1.0,4.5,6.8)
    for t in (0.36,0.5,0.64): s.win(E,t,1.7,0.7,3.4)  # between porches; no door/window overlap (fix)
    for t in (0.158,0.842): s.win(E,t,1.5,0.2,3.0,'door')  # paired entrances at the two porches v=-17.6,-7.2
    for i in range(8): s.win(N,0.08+i*0.12,0.95,4.5,6.8)
    for i in range(5): s.win(N,0.14+i*0.18,1.1,1.0,3.2)
    for i in range(6): s.win(S,0.1+i*0.16,0.95,4.5,6.8); s.win(W,0.15+i*0.14,0.95,4.5,6.8)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,3.85,4.15,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,7.15,7.5,mat='trim',off=0.09)
    s.box(U1,U1+0.18,-14.6,-10.2,3.55,4.25,mat='accent')  # sign slab, lettering not modelled
    # Fix round: extended BRICK porches, glass-enclosed sides, entry open,
    # paired doors behind them, basement stair between the porches.
    for v in (-17.6,-7.2):
     s.box(U1,U1+1.7,v-1.4,v+1.4,3.1,3.38,mat='wall')          # brick porch roof slab
     s.box(U1,U1+1.7,v-1.4,v+1.4,0.0,0.35,mat='wall')          # brick porch base/deck
     for sv in (v-1.4,v+1.25):                                  # enclosed sides:
      s.box(U1,U1+1.7,sv,sv+0.15,0.35,1.0,mat='wall')           #  brick knee wall
      s.box(U1+0.1,U1+1.6,sv+0.02,sv+0.13,1.0,3.1,mat='accent') #  glass above
     for cv in (v-1.32,v+1.32):                                 # brick outer piers, front open
      s.box(U1+1.45,U1+1.7,cv-0.14,cv+0.14,0.35,3.1,mat='wall')
     s.steps(((U1+1.7,v-1.4),(U1+1.7,v+1.4)),0.5,w=1.8,top=0.35,n=2)
    # Basement stair between porches: dark open stairwell + rails, no door there
    s.box(U1,U1+1.5,-13.3,-11.5,0.0,0.45,mat='accent')
    s.rail(((U1+1.5,-13.3),(U1+1.5,-11.5)),0.45,1.25,n=5)
    s.rail(((U1,-13.3),(U1+1.5,-13.3)),0.45,1.25,n=4)
    s.rail(((U1,-11.5),(U1+1.5,-11.5)),0.45,1.25,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.7m/total 8.2m parapet from two-story form/photo; Overture height 4.27m is merged-footprint value, rejected.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
