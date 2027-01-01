#!/usr/bin/env python3
"""Eason, T. T., Mansion (87000417), , Enid.
Evidence: 2.5-story red-brick hipped-roof mansion, raised basement, full-width front porch, east sun porch, west two-story porte-cochere, hipped dormers, three brick chimneys, banded 1/1 windows. Photos viewed (north front, NE).
MATCH: score 34.7 dist 5.3m, 324m2; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (21.9m at -91.3deg), v depth 16.3m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000417"; NAME='Eason, T. T., Mansion'; GERS="5c3b032b-060f-42f7-b4b6-8a4097f9c21e"
ANG=-91.29; EAVE=7.2; TOTAL=10.4; W=21.9; D=16.3
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-97.894122, 36.39641121666667)
FOOTPRINTS=[{'gersId': "5c3b032b-060f-42f7-b4b6-8a4097f9c21e", 'version': 5, 'outline': [[-97.8942132, 36.3963371], [-97.8941274, 36.3963371], [-97.8941274, 36.3963673], [-97.8940308, 36.396363], [-97.8940254, 36.3965314], [-97.8942078, 36.3965314], [-97.8942132, 36.3963371]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b26900ca3a7958c08258912cbb324240485d2162397958c08258912cbb324240485d2162397958c0175ae729bc32424078e7f5cc377958c0172cd505bc324240c6b24fb6377958c0266b798ac132424000355ab33a7958c0266b798ac1324240b26900ca3a7958c08258912cbb324240",-97.894122,36.39641121666667)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,5.0)
    s.walls(u1,u1+2.6,v0,v1,0,3.3,sides='NS')
    s.box(u1-0.2,u1+2.9,v0-0.3,v1+0.3,3.3,3.6,mat='roof')  # front porch (north)
    # Stage 2: openings/features
    s.win(F,0.16,2.6,1.2,3.1,'rect')
    s.win(F,0.32,2.6,1.2,3.1,'rect')
    s.win(F,0.68,2.6,1.2,3.1,'rect')
    s.win(F,0.84,2.6,1.2,3.1,'rect')
    s.win(F,0.16,2.6,4.4,6.5,'rect')
    s.win(F,0.32,2.6,4.4,6.5,'rect')
    s.win(F,0.68,2.6,4.4,6.5,'rect')
    s.win(F,0.84,2.6,4.4,6.5,'rect')
    s.win(F,0.5,1.9,0.3,3.0,'door')
    s.win(Rt,0.3,2.2,1.2,3.1,'rect')
    s.win(Rt,0.55,2.2,1.2,3.1,'rect')
    s.win(Rt,0.8,2.2,1.2,3.1,'rect')
    s.win(Rt,0.3,2.2,4.4,6.5,'rect')
    s.win(Rt,0.55,2.2,4.4,6.5,'rect')
    s.win(Rt,0.8,2.2,4.4,6.5,'rect')
    s.win(Bk,0.25,2.4,4.4,6.5,'rect')
    s.win(Bk,0.5,2.4,4.4,6.5,'rect')
    s.win(Bk,0.75,2.4,4.4,6.5,'rect')
    s.win(Lf,0.35,2.0,4.4,6.5,'rect')
    s.win(Lf,0.65,2.0,4.4,6.5,'rect')
    # Stage 3: materials/refinement
    s.dormer(u1-2.2,0,'E',7.6,w=3.4,h=1.6,depth=1.8)
    for u,v in ((-7,3),(-7,-3),(7,2)): s.chimney(u,v,8.6,11.0,0.85)
    for t in (0.06,0.25,0.5,0.75,0.94): s.column(u1+2.6,v0+(v1-v0)*t,0,3.3,0.13,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
