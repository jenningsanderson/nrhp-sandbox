#!/usr/bin/env python3
"""Lake Village Post Office (98000916), 206 S. Cokley St., Lake Village.
Evidence: One-story Colonial Revival brick post office with full basement, brick atop poured-concrete foundation, eastern portion hipped asphalt roof with central cupola (12-pane stationary windows all sides, bell-cast pyramid roof, weather vane), flat roof with low parapet behind hip, rear addition flat roof + loading dock with flat shed roof, east front central door flanked by wood half-columns and concrete stairs, twin 8/12 double-hung windows flanking, 'UNITED STATES POST OFFICE' in brick below cornice, recessed areas with twin 6/6 windows and metal railings, north facade 8/12 + 2/2 half windows + recess, west facade 2/2 half + two 8/12, south four 8/12 on original + twin 20-pane on addition.
MATCH: Nearest candidate (67.1m2, 18.8m, score 21.2) explicitly rejected as a small shed; chosen 601.8m2 footprint at 21.0m (score 19.0) by size/form convergence for 1-story post office + addition/dock. identity_held: assumptive, no name/address evidence in candidate data.
Frame: u along front facade at -90deg, front at +v, W=19.0m D=30m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000916"; NAME="Lake Village Post Office"; GERS="87a22cae-62bb-4976-a042-06904242f094"
ANG=-90; EAVE=4.9; TOTAL=6.0; W=19.0; D=30
U0=-9.5; U1=9.5; V0=-10; V1=20
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-91.28384013,33.3304621)
FOOTPRINTS=[
 {'gersId': '87a22cae-62bb-4976-a042-06904242f094', 'version': 4, 'outline': [[-91.2838059, 33.3305214], [-91.2839864, 33.330548], [-91.2840056, 33.3304567], [-91.2839406, 33.3304471], [-91.2839548, 33.3303797], [-91.2838429, 33.3303633], [-91.2838337, 33.3304067], [-91.283636, 33.3303777], [-91.2836006, 33.3305459], [-91.2837948, 33.3305745], [-91.2838059, 33.3305214]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000005cba38e029d256c067d075864eaa404090204bd52cd256c00de198654faa404060f8d2252dd256c03e9fb7674caa40406cc031152cd256c06ec72f174caa4040b4e2c0502cd256c09361cbe149aa4040ea2c697b2ad256c03aa6385849aa40402cc0d2542ad256c08c7049c44aaa4040f8fd9b1727d256c0f26904d149aa40401088218326d256c0d729fb534faa40409731aab129d256c01e32e54350aa40405cba38e029d256c067d075864eaa4040",-91.28384013,33.3304621)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V1-13,V1,0,EAVE)  # eastern historic portion
    s.roof_hip(U0,U1,V1-13,V1,EAVE,6.6,inset=5.5,over=0.35)
    s.walls(U0,U1,V0,V1-11,0,4.5)  # flat-roof rear + addition
    s.roof_shed_v(U0,U1,V0,V1-11,4.5,4.9,over=0.2)
    s.box(U0,U1,V0-3.2,V0,0,1.1,mat='trim')  # loading dock
    # Openings/features

    s.win(F,0.5,1.7,0.3,3.1,'door')
    for t in (0.18,0.3,0.7,0.82): s.win(F,t,1.15,1.0,3.7)
    for t in (0.06,0.94): s.win(F,t,1.0,1.2,3.2)
    for seg in (Lf,Rt):
        for t in (0.72,0.84,0.94): s.win(seg,t,1.1,1.0,3.7)
        for t in (0.25,0.45): s.win(seg,t,1.3,1.2,3.4)
    s.win(Bk,0.75,3.2,1.1,3.6)  # roll-up bay door simplified
    s.win(Bk,0.3,1.6,1.2,3.4)
    # Materials/refinement

    s.walls(-1.7,1.7,V1-8.2,V1-4.8,6.2,8.0)  # cupola
    for seg in (((-1.7,V1-4.8),(1.7,V1-4.8)),((1.7,V1-8.2),(-1.7,V1-8.2)),((-1.7,V1-8.2),(-1.7,V1-4.8)),((1.7,V1-4.8),(1.7,V1-8.2))):
        s.win(seg,0.5,1.5,6.55,7.75)
    s.pyramid(0,V1-6.5,2.1,2.1,8.0,9.3,mat='roof')  # bell-cast pyramid simplified
    s.column(0,V1-6.5,9.3,10.1,0.04,mat='trim')  # weather vane post
    for u in (-1.35,1.35): s.column(u,V1+0.25,0.3,3.5,0.18)  # half columns flanking door
    s.box(U0,U1,V1,V1+0.14,4.15,4.65,mat='trim')  # cornice / lettering band, lettering not modelled
    s.roof_shed_v(U0,U1,V0-3.2,V0,2.9,3.6,over=0.2)  # dock shed roof
    s.steps(F,0.5,w=3.0,top=0.55,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 6.0m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
