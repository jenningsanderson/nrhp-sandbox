#!/usr/bin/env python3
"""Stroud Trading Company Building (79001999), Main St. and 2nd Ave., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1901 two-story red brick Stroud Trading Co, sandstone trim, Romanesque/false-front, decorative entablature/parapet, Masonic emblem on east wall, seven tall upper windows front, altered storefront with awning (photos).
MATCH: score 90.0 dist 0.0m; GERS 0478d89d-e27e-40a9-afdf-9358565acdef v1. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -7.65..7.65 v -16.36..16.36, front N.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79001999"; NAME="Stroud Trading Company Building"; GERS="0478d89d-e27e-40a9-afdf-9358565acdef"
ANG=0.00; EAVE=7.6; TOTAL=8.6
U0=-7.65; U1=7.65; V0=-16.36; V1=16.36
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.78, 0.7, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-96.65531130,35.74929440)
FOOTPRINTS=[{'gersId': '0478d89d-e27e-40a9-afdf-9358565acdef', 'version': 1, 'outline': [[-96.6553902, 35.7494424], [-96.655396, 35.7491486], [-96.6552324, 35.7491464], [-96.6552266, 35.7494402], [-96.6553902, 35.7494424]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009cc7bce9f12958c02d1e83baeddf4140787b1002f22958c00e6cf019e4df4140e551e053ef2958c044f57b07e4df4140099e8c3bef2958c063a70ea8eddf41409cc7bce9f12958c02d1e83baeddf4140",-96.65531130,35.74929440)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=N,S,W,E
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.083,1.0,1.05,2.95); s.win(Lf,0.083,1.0,4.15,6.95)
    s.win(Lf,0.250,1.0,1.05,2.95); s.win(Lf,0.250,1.0,4.15,6.95)
    s.win(Lf,0.417,1.0,1.05,2.95); s.win(Lf,0.417,1.0,4.15,6.95)
    s.win(Lf,0.583,1.0,1.05,2.95); s.win(Lf,0.583,1.0,4.15,6.95)
    s.win(Lf,0.750,1.0,1.05,2.95); s.win(Lf,0.750,1.0,4.15,6.95)
    s.win(Lf,0.917,1.0,1.05,2.95); s.win(Lf,0.917,1.0,4.15,6.95)
    s.win(Rt,0.083,1.0,1.05,2.95); s.win(Rt,0.083,1.0,4.15,6.95)
    s.win(Rt,0.250,1.0,1.05,2.95); s.win(Rt,0.250,1.0,4.15,6.95)
    s.win(Rt,0.417,1.0,1.05,2.95); s.win(Rt,0.417,1.0,4.15,6.95)
    s.win(Rt,0.583,1.0,1.05,2.95); s.win(Rt,0.583,1.0,4.15,6.95)
    s.win(Rt,0.750,1.0,1.05,2.95); s.win(Rt,0.750,1.0,4.15,6.95)
    s.win(Rt,0.917,1.0,1.05,2.95); s.win(Rt,0.917,1.0,4.15,6.95)
    s.win(Bk,0.083,1.0,1.05,2.95); s.win(Bk,0.083,1.0,4.15,6.95)
    s.win(Bk,0.250,1.0,1.05,2.95); s.win(Bk,0.250,1.0,4.15,6.95)
    s.win(Bk,0.417,1.0,1.05,2.95); s.win(Bk,0.417,1.0,4.15,6.95)
    s.win(Bk,0.583,1.0,1.05,2.95); s.win(Bk,0.583,1.0,4.15,6.95)
    s.win(Bk,0.750,1.0,1.05,2.95); s.win(Bk,0.750,1.0,4.15,6.95)
    s.win(Bk,0.917,1.0,1.05,2.95); s.win(Bk,0.917,1.0,4.15,6.95)
    for i in range(7):
     t=(i+0.5)/7; s.win(F,t,1.05,4.35,7.15)
    s.win(F,0.5,1.7,0.25,3.3,'door')
    for t in (0.16,0.84): s.win(F,t,3.2,0.6,3.3)
    s.box(U0,U1,V1,V1+1.15,3.45,3.65,mat='roof')
    s.band(U0,U1,V0,V1,7.55,8.25,mat='trim',off=0.14)
    s.box((U0+U1)/2-2.2,(U0+U1)/2+2.2,V1-0.15,V1+0.25,8.25,9.05,mat='wall')
    s.win(E,0.72,1.0,6.55,7.45,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination form, photo proportion and footprint height None.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
