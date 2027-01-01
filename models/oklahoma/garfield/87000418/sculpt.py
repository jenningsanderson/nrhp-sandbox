#!/usr/bin/env python3
"""McCristy--Knox Mansion (87000418), , Enid.
Evidence: Three-story buff-brick mansion, raised basement, hipped roof with decks, two-story projecting portico with paired columns, full-width one-story veranda wrapping sides, gabled third-story front, two corbelled chimneys. Photos viewed (north front, NW).
MATCH: score 90 point-in-footprint, 378m2; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (22.0m at 90.0deg), v depth 18.3m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000418"; NAME='McCristy--Knox Mansion'; GERS="49776f09-25c2-4405-b9d5-0eb820325f3b"
ANG=90.00; EAVE=9.6; TOTAL=13.2; W=22.0; D=18.3
WALL=[0.76, 0.62, 0.44, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-97.89484443333333, 36.39646663333334)
FOOTPRINTS=[{'gersId': "49776f09-25c2-4405-b9d5-0eb820325f3b", 'version': 5, 'outline': [[-97.8948945, 36.396458], [-97.8948945, 36.3963716], [-97.8947175, 36.3963716], [-97.8947175, 36.3965703], [-97.8949213, 36.3965703], [-97.8949213, 36.396458], [-97.8948945, 36.396458]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b3b794f3457958c0691ec022bf324240b3b794f3457958c01788f94dbc3242402b6a300d437958c01788f94dbc3242402b6a300d437958c04f88cad0c23242409afffc63467958c04f88cad0c23242409afffc63467958c0691ec022bf324240b3b794f3457958c0691ec022bf324240",-97.89484443333333,36.39646663333334)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,5.5)
    s.walls(u1,u1+3.0,v0,v1,0,3.6,sides='NS')
    s.box(u1-0.2,u1+3.3,v0-0.3,v1+0.3,3.6,3.95,mat='roof')  # veranda (north)
    s.box(u1,u1+3.2,-4.2,4.2,3.95,7.6,mat='wall')  # portico upper
    s.roof_gable(u1-0.4,u1+3.6,-4.6,4.6,7.6,9.4,axis='u')
    # Stage 2: openings/features
    s.win(F,0.18,1.5,1.3,3.3,'rect')
    s.win(F,0.82,1.5,1.3,3.3,'rect')
    s.win(F,0.18,1.5,4.8,7.0,'rect')
    s.win(F,0.5,1.5,4.8,7.0,'rect')
    s.win(F,0.82,1.5,4.8,7.0,'rect')
    s.win(F,0.5,1.7,0.3,3.3,'door')
    s.win(F,0.42,1.3,8.0,9.4,'rect')
    s.win(F,0.58,1.3,8.0,9.4,'rect')
    s.win(Rt,0.25,1.5,4.8,7.0,'rect')
    s.win(Rt,0.5,1.5,4.8,7.0,'rect')
    s.win(Rt,0.75,1.5,4.8,7.0,'rect')
    s.win(Lf,0.25,1.5,1.3,3.3,'rect')
    s.win(Lf,0.5,1.5,1.3,3.3,'rect')
    s.win(Lf,0.75,1.5,1.3,3.3,'rect')
    s.win(Bk,0.3,1.5,4.8,7.0,'rect')
    s.win(Bk,0.6,1.5,4.8,7.0,'rect')
    # Stage 3: materials/refinement
    for v in (-3.8,-3.1,3.1,3.8): s.column(u1+3.0,v,0,7.6,0.17,mat='trim')
    for t in (0.08,0.3,0.7,0.92): s.column(u1+3.0,v0+(v1-v0)*t,0,3.6,0.13,mat='trim')
    s.chimney(-8,0,10.6,13.4,0.9); s.chimney(4,-5,10.8,13.6,0.9)
    s.steps(Rt,0.5,w=3.0,top=0.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 13.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
