#!/usr/bin/env python3
"""Apache State Bank (72001060), Evans and Coblake, Apache.
Evidence read/viewed: 1901-02 Apache State Bank, two-story 50x100ft yellowish-brown sandstone corner bank at SW corner of Evans/Coblake, corner entrance under cut-stone BANK slab, corbel to conical corner tower/turret at NE corner with round bay windows below, ornamental cornice on street sides (rooftop railing gone by nomination), arched openings both floors on east long facade and north short facade, store entrances wrapping ground floor. Photos 1-3 viewed (NE view, turret detail, lightning-damaged SW corner).
MATCH: score 90.0 point-in-footprint (OSM), margin 53.4; outline 15.9x32.3m vs documented 50x100ft (15.2x30.5m), long axis N-S, turret NE corner. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 6.5deg from east, u -7.5..7.7m, v -13.5..17.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72001060"; NAME="Apache State Bank"; GERS="0040bac1-1b0d-477e-9c3c-9bbdca5ef3a3"
ANG=6.5; EAVE=7.6; TOTAL=12.0; U0,U1=-7.5,7.7; V0,V1=-13.5,17.0
WALL=[0.72, 0.6, 0.42, 1]; ROOF=[0.34, 0.32, 0.32, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-98.3660772,34.89313382)
FOOTPRINTS=[{'gersId': '0040bac1-1b0d-477e-9c3c-9bbdca5ef3a3', 'version': 1, 'outline': [[-98.3660082, 34.8933025], [-98.3661795, 34.8932772], [-98.3661334, 34.8930675], [-98.3661181, 34.8929983], [-98.3659468, 34.8930236], [-98.3660082, 34.8933025]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000005744a8ad6c9758c0af777fbc57724140cd3d247c6f9758c0982144e8567241404abec8ba6e9758c06ccf2c0950724140507e9c7a6e9758c01af1aec44d724140db8420ac6b9758c03147ea984e7241405744a8ad6c9758c0af777fbc57724140",-98.3660772,34.89313382)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: massing - two-story sandstone block, flat roof, NE corner turret
    s.walls(U0,U1,V0,V1,0,7.6)
    s.box(U0,U1,V0,V1,7.6,7.8,mat='roof')
    s.cyl(U1-0.4,V1-0.4,1.55,3.6,8.6,mat='wall',seg=12)  # corner turret drum
    s.cone(U1-0.4,V1-0.4,1.85,8.6,12.0,seg=12)           # conical tower roof
    # Stage 2: arched openings, east long + north short street facades
    for t in (0.10,0.24,0.38,0.52,0.66,0.80):
        s.win(E,t,1.5,0.3,3.3,'arch')
        s.win(E,t,1.15,4.3,6.9,'arch')
    for t in (0.22,0.50,0.78):
        s.win(N,t,1.5,0.3,3.3,'arch')
        s.win(N,t,1.15,4.3,6.9,'arch')
    s.win(E,0.94,1.4,0.15,3.1,'door')                    # corner bank entry (east side approx)
    for t in (0.25,0.55,0.85):
        s.win(Wd,t,1.1,4.3,6.9,'arch')
        s.win(S,t,1.1,4.3,6.9,'arch')
    s.win(S,0.5,1.4,0.3,3.0,'arch')
    # Stage 3: cornice, BANK slab, turret bay windows/finial, string course
    s.band(U0,U1,V0,V1,7.25,7.65,mat='trim',off=0.22)    # ornamental cornice
    s.band(U0,U1,V0,V1,3.75,4.05,mat='trim',off=0.12)
    s.box(U1-0.2,U1+0.35,V1-2.2,V1-0.2,3.35,3.75,mat='trim')  # BANK slab (lettering not modelled)
    s.box(U1-1.9,U1+0.5,V1-0.2,V1+0.35,3.35,3.75,mat='trim')
    s.cyl(U1-0.4,V1-0.4,1.35,4.1,6.9,mat='accent',seg=12)     # turret bay glazing band
    s.column(U1-0.4,V1-0.4,12.0,12.9,0.06,mat='accent')       # finial
    s.steps(E,0.94,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 12.0m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
