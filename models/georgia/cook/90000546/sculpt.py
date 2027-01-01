#!/usr/bin/env python3
"""SOWEGA Building (90000546), 100 S. Hutchinson Ave., Adel.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). 1930 SOWEGA Building: three-story red brick Commercial Style, roof deck, buff terra-cotta beltcourse/window trim/parapet cups/quoins, light marble base, terra-cotta tracery under cornice and false-balcony balustrade, green terra-cotta watermelons in lozenges between 2nd/3rd floors, three ground commercial bays + foyer/elevator lobby, metal awning. Photos 1-2 viewed.
MATCH: Score90 point-in-footprint area447.0, margin54.5 over adjacent 471m2 candidate. GERS 6f72df29-5720-48f9-a36f-12e6ac7edbf6 v1 score 90.0 dist 0.0m area 447.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -72.1deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90000546"; NAME='SOWEGA Building'; GERS="6f72df29-5720-48f9-a36f-12e6ac7edbf6"
ANG=-72.1; EAVE=11.2; TOTAL=12.0
U0,U1,V0,V1=-12,12,-8.5,8.5
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.42, 0.27, 1]; TEXTURE="brick"
ANCHOR=(-83.42346322,31.13680414)
FOOTPRINTS=[{'gersId': '6f72df29-5720-48f9-a36f-12e6ac7edbf6', 'version': 1, 'outline': [[-83.4236094, 31.1369088], [-83.4235281, 31.1366913], [-83.4234029, 31.1367266], [-83.4233492, 31.1367417], [-83.4234265, 31.1369523], [-83.4236094, 31.1369088]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000ced1996a1cdb54c0dc8882740c233f40f89b9a151bdb54c0d1257733fe223f4005227a0819db54c0477eb38300233f406b323e2718db54c0dc7f098101233f40a070766b19db54c0ab9c514e0f233f40ced1996a1cdb54c0dc8882740c233f40",-83.42346322,31.13680414)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.25,U1+0.25,V0-0.25,V1+0.25,EAVE,EAVE+0.22,mat='roof')
    s.band(U0,U1,V0,V1,EAVE,EAVE+0.8,mat='trim',off=0.16)
    # Stage 5 fix: three commercial bays + foyer bay, green watermelon lozenges
    # (accent now the documented green terra-cotta; trim stays buff), false
    # balcony, quoins, parapet cups and cornice tracery.
    for t in (0.15,0.38,0.85): s.win(F,t,4.3,0.35,3.45)
    s.win(F,0.62,2.2,0.2,3.45,'door')
    for u in (-9.6,-3.2,1.8,6.4,10.4): s.box(u-0.28,u+0.28,V1,V1+0.3,0,3.6,mat='trim')
    s.rail(((U0+0.6,V1+0.42),(U1-0.6,V1+0.42)),3.85,4.75,n=25)
    for fl,(h0,h1) in enumerate(((4.3,6.7),(7.9,10.3))):
        for t in [i/7 for i in range(1,7)]: s.win(F,t,1.3,h0,h1)
        for t in (0.2,0.4,0.6,0.8): s.win(Rt,t,1.3,h0,h1); s.win(Lf,t,1.3,h0,h1)
    s.win(Rt,0.5,2.0,0.3,3.4,'door')
    for h in (3.65,7.25,10.65): s.band(U0,U1,V0,V1,h,h+0.35,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,0,0.9,mat='trim',off=0.07)
    for t in [i/7 for i in range(1,7)]:
        s.win(F,t,1.45,6.82,7.98,'disc',mat='trim')
        s.win(F,t,1.05,7.02,7.78,'disc')
    for t in [i/13 for i in range(1,13)]:
        s.win(F,t,0.5,10.78,11.18,'disc',mat='trim')
    s.box(U0+0.4,U1-0.4,V1,V1+1.9,3.5,3.68,mat='roof')
    for u in range(-11,12,2): s.cyl(u,V1+0.15,0.34,EAVE+0.8,EAVE+1.25,mat='trim')
    for u in (U0+0.35,U1-0.35):
        for v in (V0+0.35,V1-0.35):
            for h in (0.4,2.2,4.0,5.8,7.6,9.4):
                s.box(u-0.5,u+0.5,v-0.5,v+0.5,h,h+0.95,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2m/total 12.0m from nomination form, photo proportion and footprint scale; Overture height None noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
