#!/usr/bin/env python3
"""Eudora City Hall (06000910), 239 S. Main St., Eudora.
Evidence: 1930s Art Deco two-story city hall, yellow brick front / red brick sides+rear, flat roof with parapet, cast-concrete foundation, 6/6 double-hung wood windows, west front three bays: northernmost bay main entrance (plate-glass door, sidelights, transom 'CITY HALL 239', fluted pilasters, rosette panels, pentagonal stacked-V panel) projecting slightly, center bay triple 6/6 band on 1st floor, southern bay large entrance, single 6/6 above each bay with 'CITY HALL' stone panel and chevron pilaster caps, south facade blank, rear/east five bays with 6/6 windows and a metal door.
MATCH: Chosen score 38.9, dist 1.1m, area 1050.1m2, but footprint is merged/oversize (34x38m) for a 3-bay-front 2-story hall; modelled the documented 19x20m west-front portion within it. identity_held: merged footprint, sub-mass placement inferred from NRHP point at west edge.
Frame: u along front facade at 90deg, front at +v, W=19m D=20m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000910"; NAME="Eudora City Hall"; GERS="bdb63763-29ce-43d5-9f37-bf1976ebbfeb"
ANG=90; EAVE=7.4; TOTAL=7.9; W=19; D=20
U0=-14; U1=5; V0=-7; V1=13
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-91.26165264,33.1104615)
FOOTPRINTS=[
 {'gersId': 'bdb63763-29ce-43d5-9f37-bf1976ebbfeb', 'version': 2, 'outline': [[-91.2616413, 33.1105018], [-91.2616398, 33.1105917], [-91.2617498, 33.1105929], [-91.2617512, 33.1105053], [-91.2617887, 33.1105057], [-91.2617928, 33.1102496], [-91.2614308, 33.1102456], [-91.2614267, 33.1104994], [-91.2616413, 33.1105018]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001bb226bbbed056c0179348ec248e40403f15dcb4bed056c0c25a6bde278e404003af3b82c0d056c0bc557ce8278e404015ec1a88c0d056c070c4a409258e4040973d6425c1d056c0c3c2ff0c258e404002959636c1d056c0d432ada81c8e4040b20a4048bbd056c092431f871c8e404047b30d37bbd056c0239d26d8248e40401bb226bbbed056c0179348ec248e4040",-91.26165264,33.1104615)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')  # flat parapet roof
    s.box(U1-5.6,U1,V1,V1+0.5,0,EAVE)  # slightly projecting northern entrance bay
    # Openings/features

    s.win(F,0.85,2.0,0.2,3.0,'door'); s.win(F,0.15,2.4,0.2,3.0,'door')
    for t in (0.42,0.5,0.58): s.win(F,t,1.0,1.0,3.0)
    for t in (0.15,0.5,0.85): s.win(F,t,1.1,4.3,6.5)
    for t in (0.12,0.32,0.5,0.68,0.88):
        s.win(Bk,t,1.0,1.0,3.0); s.win(Bk,t,1.0,4.3,6.5)
    s.win(Bk,0.68,1.1,0.2,2.6,'door')
    for t in (0.3,0.55,0.8):
        s.win(Rt,t,1.0,1.0,3.0); s.win(Rt,t,1.0,4.3,6.5)
    # south (Lf) facade blank per nomination
    # Materials/refinement

    s.box(U0,U1,V1,V1+0.14,6.55,6.85,mat='trim')  # stone course
    s.box(-2.6,0.6,V1,V1+0.16,6.9,7.35,mat='trim')  # CITY HALL stone panel (lettering not modelled)
    for u in (U0+0.3,-4.5,U1-0.3):
        s.box(u-0.35,u+0.35,V1,V1+0.3,0,7.4,mat='trim')  # engaged pilasters
    s.box(U1-4.6,U1-1.2,V1+0.5,V1+0.66,3.3,4.3,mat='accent')  # pentagonal/diamond panel over main entrance, simplified
    s.steps(F,0.85,w=2.6,top=0.4,n=2); s.steps(F,0.15,w=3.0,top=0.4,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 7.9m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
