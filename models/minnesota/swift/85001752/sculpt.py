#!/usr/bin/env python3
"""Murdock, Sabin S., House (85001752), Clara Ave., Murdock.
Evidence: 1878 Victorian house, clapboard, fieldstone foundation, hipped roof with overhanging bracketed eaves, hipped-roof front porch on slender square columns (later partly enclosed, photo shows enclosed porch across front), paired narrow 1/1 windows in pedimented dog-eared frames evenly spaced on main facade, 2/2 side/rear, central entrance with transom, corner pilasters, one-story rear wing hipped. Photos viewed.
MATCH: GERS a48dac62-cc8e-4a87-92af-7933d9265320 v1 score 33.5 dist 6.5m area 67.1m2 sources ['OpenStreetMap'] evidence ['dist 6.5m']. awaiting judge; identity_held: score 33.5/dist 6.5m assumptive nearest, footprint depth truncated vs porch+rear wing
Anchor = footprint ring vertex-mean (-95.39001905,45.22446250), never NRHP point [-95.39008532899999, 45.224361689000034].
Frame: u at 54.7deg, modelled bounds u -5.6..5.6 v -3..3 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001752"; NAME="Murdock, Sabin S., House"; GERS="a48dac62-cc8e-4a87-92af-7933d9265320"
ANG=54.7; EAVE=6.2; TOTAL=8.4
U0,U1,V0,V1=-5.6,5.6,-3,3
WALL=[0.55, 0.52, 0.46, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="clapboard"
ANCHOR=(-95.39001905,45.22446250)
FOOTPRINTS=[{'gersId': 'a48dac62-cc8e-4a87-92af-7933d9265320', 'version': 1, 'outline': [[-95.3899467, 45.2244883], [-95.390009, 45.2245192], [-95.3900914, 45.2244367], [-95.3900291, 45.2244058], [-95.3899467, 45.2244883]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b8eb00e3f4d857c0d56a5908bc9c464053094fe8f5d857c07ca98e0bbd9c4640db5ceb41f7d857c0d6427f57ba9c4640413f9d3cf6d857c030044a54b99c4640b8eb00e3f4d857c0d56a5908bc9c4640",-95.39001905,45.22446250)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,8.4,3.2,over=0.55)
    s.walls(U0,U1,V1,V1+1.7,0,3.15); s.roof_hip(U0,U1,V1-0.4,V1+1.7,3.15,4.0,2.2,over=0.3)
    s.walls(-2.2,2.2,V0-2.6,V0,0,3.1); s.roof_hip(-2.2,2.2,V0-2.6,V0+0.3,3.1,4.5,1.4,over=0.3)
    # Stage 2: openings/features
    F=((U0,V1+1.7),(U1,V1+1.7)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
    for t in (0.12,0.3,0.7,0.88):
        s.win(F,t,1.35,0.75,2.85)
    s.win(F,0.5,1.15,0.25,2.9,'door')
    for t in (0.18,0.5,0.82):
        s.win(((U0,V1),(U1,V1)),t,1.55,3.9,5.85)
    for seg in (Lf,Rt):
        for t in (0.3,0.7):
            s.win(seg,t,0.95,1.2,2.9); s.win(seg,t,0.95,4.0,5.8)
    for t in (0.25,0.75):
        s.win(Bk,t,0.95,4.0,5.8)
    # Stage 3: materials/refinement
    s.brackets(((U0,V1),(U1,V1)),6.15,n=10)
    s.band(U0,U1,V0,V1,5.95,6.2,mat='trim',off=0.07)
    for u in (U0+0.15,U1-0.15):
        s.box(u-0.14,u+0.14,V1-0.05,V1+0.12,0,6.2,mat='trim')
    s.chimney(2.8,-0.8,7.2,9.2,0.7)
    s.steps(F,0.5,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.4m from two-story hipped form + photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
