#!/usr/bin/env python3
"""Holderness Free Library (85000478), Junction of US 3 and NH 113, Holderness.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). One-story brick hip-roof library, long south side to Route 3, basement exposed rear; granite foundation/watertable, common-bond brick, quoins, projecting band above windows, brick crosses, bracketed flared eaves, slate hip with copper ridges, large north-slope chimney; 3-bay south front, central enclosed wooden porch (convex metal roof, fluted pillars, segmental pediment, sign panel), triple windows in side bays and east/west ends, rear recess/future door + chimney west of it. Photo 1 (west+south) viewed.
MATCH: Confident by exact name 'Holderness Free Library' (name-sim 1.00) at US3/NH113 junction despite NRHP point 67.2m NE (score 25.0); 295.1m2 OSM outline with south porch notch matches plan; post-office candidate 173m rejected by name.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -13.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000478"; NAME="Holderness Free Library"; GERS="ab158f59-e9fa-4fe3-ac15-a155be75e97c"
ANG=-13.0; EAVE=4.3; TOTAL=7.1
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.15, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-71.5875106375,43.731395275)
FOOTPRINTS=[
 {'gersId': 'ab158f59-e9fa-4fe3-ac15-a155be75e97c', 'version': 1, 'outline': [[-71.5873608, 43.7314499], [-71.5876302, 43.7314961], [-71.5876722, 43.7313684], [-71.5875282, 43.7313438], [-71.5875076, 43.7314065], [-71.5874867, 43.7314029], [-71.587502, 43.7313563], [-71.5873974, 43.7313383], [-71.5873608, 43.7314499]]},
]
U0,U1,V0,V1=-11.0,9.8,-5.2,7.8
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1)); UC=(U0+U1)/2
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f4bcc05197e551c0cc947b26a0dd454016c9b2bb9be551c0665309aaa1dd45402df1db6b9ce551c0f7a9cf7a9ddd4540931ee10f9ae551c0f19073ac9cdd4540b1097ab999e551c079ca6aba9edd454070d5d06199e551c08bd9379c9edd45406a15fda199e551c09e1c4f159ddd454059b043eb97e551c0f767507e9cdd4540f4bcc05197e551c0cc947b26a0dd4540",-71.5875106375,43.731395275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.6,over=0.65)
    s.walls(UC-2.1,UC+2.1,V0-1.7,V0,0,3.1,mat='trim')
    s.roof_hip(UC-2.1,UC+2.1,V0-1.7,V0,3.35,3.95,1.2,over=0.3)
    for u in (UC-6.2,UC+6.2):
        for du in (-1.15,0,1.15): s.win(F,(u+du-U0)/(U1-U0),0.85,1.15,3.35)
    for seg in (Lf,Rt):
        for dv in (-1.15,0,1.15): s.win(seg,0.5+dv/13.0,0.85,1.15,3.35)
    s.win(((UC-2.1,V0-1.7),(UC+2.1,V0-1.7)),0.5,1.15,0.15,2.7,'door')
    s.win(((UC-2.1,V0-1.7),(UC-2.1,V0)),0.5,1.0,1.1,2.8)
    s.win(((UC+2.1,V0),(UC+2.1,V0-1.7)),0.5,1.0,1.1,2.8)
    s.win(Bk,0.42,1.1,0.8,3.0,'door')
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.07)
    s.band(U0,U1,V0,V1,3.55,3.95,mat='accent',off=0.09)
    s.brackets((F[0],F[1]),EAVE,n=14); s.brackets((Bk[0],Bk[1]),EAVE,n=14)
    for u in (U0+0.35,U1-0.35):
        for v in (V0+0.35,V1-0.35): s.box(u-0.35,u+0.35,v-0.35,v+0.35,0.55,3.55,mat='accent')
    s.chimney(UC-2.6,V1-0.7,0,7.6,w=1.15,mat='wall')
    s.box(UC-2.3,UC+2.3,V0-1.85,V0-1.55,3.1,3.45,mat='trim')
    s.column(UC-1.85,V0-1.5,0,3.1,0.16); s.column(UC+1.85,V0-1.5,0,3.1,0.16)
    s.steps(((UC-2.1,V0-1.7),(UC+2.1,V0-1.7)),0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/hip ridge 7.1m from one-story form + Photo 1 proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
