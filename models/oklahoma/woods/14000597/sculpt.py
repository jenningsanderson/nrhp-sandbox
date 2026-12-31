#!/usr/bin/env python3
"""Waynoka Telephone Exchange Building (14000597), 200 S. Main St., Waynoka.
Evidence: Section 7 read; Photos PDF not digitized (placeholder), Text-embedded colour photos viewed. 1931 one-part Art Deco commercial block 67x33ft with 12x20ft south-west ell (L footprint), concrete-block skim stucco, flat roof concrete coping, walls 12ft with entrance towers east and north-west, shallow pointed pilasters, stepped lintels with three-part fluting, 18in reeded band below roofline all round, east main entry 12ft stepped surround with swag/medallion, 2 metal-sash 3x4 bays east, plain south with 2 windows + steel door, west 5 windows, north stepped ends + inset centre with enclosed bays/lintels remaining.
MATCH: score 90 point-in-footprint area 227m2 margin 66.2; L outline matches documented 20.4x10.1m + ell exactly in plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -8.7..11.7m, v -2.2..8.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000597"; NAME='Waynoka Telephone Exchange Building'; GERS="62b6a095-e0fc-4b77-ac66-806d15b4ebeb"
ANG=0; EAVE=3.7; TOTAL=4.6
U0=-8.7; U1=11.7; V0=-2.2; V1=8.0
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-98.88064028,36.58338413)
FOOTPRINTS=[{'gersId': '62b6a095-e0fc-4b77-ac66-806d15b4ebeb', 'version': 4, 'outline': [[-98.8805089, 36.5834532], [-98.8807395, 36.5834561], [-98.8807419, 36.5833333], [-98.8806707, 36.5833324], [-98.8806701, 36.5833659], [-98.8805106, 36.5833639], [-98.8805089, 36.5834532]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000905500425ab858c08f5f2e98ae4a4240e83235095eb858c06b1382b0ae4a4240e22d46135eb858c0791563aaaa4a4240e8c2a3e85cb858c03e59d6a2aa4a42402a841fe65cb858c0010ddbbbab4a424001b221495ab858c0611514abab4a4240905500425ab858c08f5f2e98ae4a4240",-98.88064028,36.58338413)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    s.walls(-9.1,-2.7,-5.7,-2.2,0,EAVE)  # SW ell
    s.box(10.4,12.0,4.6,8.0,0,5.0,mat='wall')  # east entry tower
    s.box(-8.7,-5.2,6.6,8.2,0,4.9,mat='wall')  # north-west entry tower
    # Stage 2: openings/features
    # Stage 5 fix: metal-sash bays, stepped entry surround, pointed pilasters, fluted lintels
    s.win(((12.0,4.6),(12.0,8.0)),0.5,1.45,0.1,3.25,'door')  # east main entry
    for k,w in enumerate((3.4,2.7,2.0)):
        s.box(11.95,12.12+k*0.14,6.3-w/2,6.3+w/2,0,3.55+k*0.45,mat='trim')  # stepped surround
    s.win(Rt,0.25,1.9,0.95,2.95); s.win(Rt,0.52,1.9,0.95,2.95)  # 2 metal-sash 3x4 bays E
    for t in (0.3,0.62): s.win(Bk,t,1.25,1.0,2.8)
    s.win(Bk,0.88,1.1,0.1,2.6,'door')  # south steel door
    for i in range(5): s.win(Lf,(i+0.5)/5,1.15,1.0,2.85)  # west 5 windows
    for i in range(4): s.win(F,0.14+i*0.24,1.5,0.95,2.95)  # north inset bays
    for seg in (F,Bk,Rt,Lf):
        for t in (0.08,0.3,0.52,0.74,0.94): s.win(seg,t,0.34,0.0,3.7,mat='trim')  # pointed pilasters
    for t in (0.25,0.52): s.win(Rt,t,2.15,2.98,3.28,mat='trim')  # fluted lintels
    s.win(Rt,0.82,0.55,3.05,3.55,'disc',mat='trim')  # swag/medallion read
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,3.15,3.6,mat='trim',off=0.07)  # reeded band
    for u in (-4,0,4,8): s.box(u-0.22,u+0.22,V1,V1+0.18,0,3.7,mat='wall')  # pointed pilasters N (approx)
    s.win(Rt,0.82,1.0,3.6,4.5,'disc')  # entry medallion E
    s.steps(Rt,0.82,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 4.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
