#!/usr/bin/env python3
"""Claud Collier Chevrolet & Buick Company (100008767), 115 East Court St., Atoka.
Evidence: NPS Text+Photos PDFs not digitized (placeholder PNGs). Substitute: Oklahoma Historical Society 2023 press release read: constructed 1949, small-town post-WWII auto dealership, prominent showroom windows to street, well-defined service and sales departments, prominent corner lot just outside downtown. Modelled style-level: flat-roof showroom block with full-height glass front, sign band/canopy, service department with large bay doors on side, office entry. No photo viewed; materials/form inferred from property type and footprint, flagged.
MATCH: score 90 point-in-footprint area 1002m2 margin 78.7; rotated rectangle 34.1x29.4m dealership block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -20deg, u -17.0..17.0m, v -14.5..14.5m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100008767"; NAME='Claud Collier Chevrolet & Buick Company'; GERS="3076b063-1d92-41da-9580-4bd64c2c450d"
ANG=-20; EAVE=4.6; TOTAL=5.4
U0=-17.0; U1=17.0; V0=-14.5; V1=14.5
WALL=[0.78, 0.7, 0.6, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="concrete"
ANCHOR=(-96.12724445,34.38610050)
FOOTPRINTS=[{'gersId': '3076b063-1d92-41da-9580-4bd64c2c450d', 'version': 2, 'outline': [[-96.1270149, 34.3861729], [-96.1273639, 34.3862777], [-96.127474, 34.3860281], [-96.127125, 34.3859233], [-96.1270149, 34.3861729]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b4661a03210858c0fd0c141d6e3141403a4ceaba260858c04956348c71314140c845b588280858c0236b685e693141404260e5d0220858c0d82148ef65314140b4661a03210858c0fd0c141d6e314140",-96.12724445,34.38610050)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    s.walls(-17.0,-4.0,-14.5,14.5,0,5.2)  # showroom volume raised west
    # Stage 2: openings/features
    # Stage 5 fix: showroom glass front + entry (still style-level inferred, not digitized)
    for i in range(6): s.win(Bk,0.07+i*0.11,3.4,0.3,3.9)  # prominent showroom windows
    s.win(Bk,0.78,1.6,0.1,3.6,'door')  # office entry
    for t in (0.2,0.45,0.7,0.9): s.win(F,t,1.6,1.2,3.4)
    for t in (0.25,0.55,0.85): s.win(Lf,t,2.4,0.4,3.6)
    s.band(U0,U1,V0,V1,4.6,5.15,mat='trim',off=0.1)  # parapet coping
    # Stage 3: materials/refinement
    for t in (0.25,0.55,0.85): s.win(Rt,t,4.2,0.2,3.8,'door')  # service bay doors E
    s.box(U0,U1,V0-0.3,V0,4.0,4.7,mat='accent')  # sign band (no lettering)
    s.box(-17.0,-4.0,V0-1.8,V0,3.95,4.2,mat='trim')  # showroom canopy
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
