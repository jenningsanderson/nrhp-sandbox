#!/usr/bin/env python3
"""Girl Scout Little House (15000142), 448 W. 6th Ave., Ashland.
Evidence read/viewed: 1937 WPA one-story native-stone 20x40ft side-gable, faces south, green shingle roof, exposed rafter tails, 8 multi-light double-hung windows (2/side), limestone lintels/sills, battered exterior stone chimney centred on west gable, 3 doors (S centre, N opposite, E kitchen) each with bracketed shed hood, stepped stone wingwalls + inscribed stone at south entry. Photos in Text PDF viewed; Photos PDF not digitized.
MATCH: score 90.0 point-in-footprint, margin 71.7, area 83.7m2; 12.8x6.9m fits 40x20ft plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east 12.4m, v north 6.6m, front (south) at v0; anchor footprint vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000142"; NAME='Girl Scout Little House'; GERS="71629fb6-6a7a-40a8-adfc-87dbadc4059e"
ANG=0.0; EAVE=2.9; TOTAL=5.6
WALL=[0.45, 0.36, 0.28, 1]; ROOF=[0.32, 0.42, 0.36, 1]; ACCENT=[0.16, 0.18, 0.17, 1]; TEXTURE="stone"
ANCHOR=(-99.7716717, 37.1908374)
FOOTPRINTS=[{'gersId': '71629fb6-6a7a-40a8-adfc-87dbadc4059e', 'version': 4, 'outline': [[-99.7716015, 37.1908686], [-99.7717436, 37.190866], [-99.7717419, 37.1908062], [-99.7715998, 37.1908088], [-99.7716015, 37.1908686]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000da0242eb61f158c0aa6add616e9842406db9443f64f158c08cf50d4c6e984240fc5c233864f158c0e06f6a566c98424069a620e461f158c0fee4396c6c984240da0242eb61f158c0aa6add616e984240",-99.7716717,37.1908374)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-6.2,6.2,-3.3,3.3,0,2.9)
    s.roof_gable(-6.2,6.2,-3.3,3.3,2.9,5.0,axis='u',over=0.45)
    # Stage 2: openings/features
    S=((6.2,-3.3),(-6.2,-3.3)); N=((-6.2,3.3),(6.2,3.3)); E=((6.2,-3.3),(6.2,3.3)); W=((-6.2,3.3),(-6.2,-3.3))
    s.win(S,0.5,1.0,0.1,2.25,'door'); s.win(N,0.5,1.0,0.1,2.25,'door'); s.win(E,0.82,0.95,0.1,2.2,'door')
    for t in (0.22,0.78): s.win(S,t,1.05,1.0,2.35); s.win(N,t,1.05,1.0,2.35)
    for t in (0.28,0.55): s.win(E,t,1.0,1.0,2.35)
    for t in (0.25,0.75): s.win(W,t,1.0,1.0,2.35)
    # Stage 3: materials/refinement
    s.box(-6.85,-6.05,-0.6,0.6,0,5.6,mat='wall')  # battered west chimney (stepped below)
    s.box(-6.95,-6.0,-0.75,0.75,0,1.2,mat='wall'); s.box(-6.8,-6.1,-0.5,0.5,5.45,5.65,mat='trim')
    s.box(-0.8,0.8,-4.2,-3.3,2.42,2.58,mat='roof'); s.box(-0.8,0.8,3.3,4.2,2.42,2.58,mat='roof')
    s.box(6.2,7.1,1.25,2.85,2.38,2.54,mat='roof')  # east door shed hood
    for x in (-1.05,0.7): s.box(x,x+0.35,-4.05,-3.3,0,0.95,mat='wall')  # stepped wingwalls
    for x in (-1.05,0.7): s.box(x,x+0.35,-4.35,-4.05,0,0.55,mat='wall')
    s.box(-1.75,-0.85,-3.42,-3.3,1.35,1.95,mat='trim')  # inscribed Girl Scout stone (lettering not modelled)
    s.band(-6.2,6.2,-3.3,3.3,2.72,2.9,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.9m/ridge 5.0m/chimney 5.6m from photo proportion vs 2.25m door; no Overture height used.',photo_credit="NRHP nomination text/photos (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
