#!/usr/bin/env python3
"""Tushek, John, Building (93000811), 108 Main St., Lake Village.
Evidence: Two-story brick Beaux-Arts vernacular commercial building, asphalt roof, east elevation three bays on 2nd floor / two tripartite retail display bays on 1st with single-pane transoms and wood bulkheads, double-leaf entrance near north end of east elevation, south elevation six bays (double windows at ends flanking four singles), 2nd-story windows with decorative metal crowns and wood louvered shutters, small oculus above each window beneath corbelled brick cornice and raised/stepped brick parapet, stone 'Tushek' sign at center of cornice, water table between floors, beveled corner entrance at far east end of south elevation.
MATCH: Chosen score 90.0 point-in-footprint but area 1481.1m2 is a merged commercial block (39x59m); modelled documented 24m (6-bay south) x 15m (3-bay east) corner building at SE portion around NRHP point. identity_held: merged footprint.
Frame: u along front facade at 168deg, front at +v, W=24.0m D=15.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000811"; NAME="Tushek, John, Building"; GERS="3d62fce1-b849-46db-81b5-0b3a8d0255c3"
ANG=168; EAVE=7.6; TOTAL=8.7; W=24.0; D=15.0
U0=-21.5; U1=2.5; V0=3.5; V1=18.5
WALL=[0.55, 0.34, 0.27, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-91.28260882,33.33152902)
FOOTPRINTS=[
 {'gersId': '3d62fce1-b849-46db-81b5-0b3a8d0255c3', 'version': 2, 'outline': [[-91.2828188, 33.3312467], [-91.2825274, 33.3311941], [-91.2823973, 33.3316967], [-91.2825877, 33.3317311], [-91.2826104, 33.3316436], [-91.2827113, 33.3316619], [-91.2828188, 33.3312467]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006a2c06b419d256c037b4b74a66aa404055cecded14d256c067107a9164aa4040a3fe1fcc12d256c07758970975aa40401e70b8ea15d256c076c8282a76aa40409b60ee4916d256c0bff6274c73aa40406bed22f117d256c024eaaae573aa40406a2c06b419d256c037b4b74a66aa4040",-91.28260882,33.33152902)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')  # flat roof behind raised parapet
    # Openings/features

    for t in (0.08,0.24,0.4,0.56,0.72,0.88):
        s.win(F,t,1.25,4.4,6.9); s.win(F,t,0.62,7.05,7.6,'disc')  # oculus over each south bay
    for t in (0.18,0.42,0.66):
        s.win(F,t,3.4,0.55,3.3)  # tripartite display windows south
    s.win(F,0.92,1.7,0.2,3.0,'door')  # beveled-corner entrance simplified on south face
    for t in (0.2,0.5,0.8):
        s.win(Lf,t,1.25,4.4,6.9); s.win(Lf,t,0.62,7.05,7.6,'disc')
    for t in (0.32,0.68): s.win(Lf,t,3.2,0.55,3.3)
    s.win(Lf,0.9,1.8,0.2,3.0,'door')
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.1,4.4,6.9); s.win(Rt,t,1.1,4.4,6.9); s.win(Rt,t,1.1,1.0,3.0)
    # Materials/refinement

    s.band(U0,U1,V0,V1,3.55,3.85,mat='trim',off=0.1)  # water table
    s.band(U0,U1,V0,V1,7.6,8.15,mat='wall',off=0.14)  # corbelled cornice / raised parapet band
    s.box(-13.5,-5.5,V1,V1+0.18,8.15,8.65,mat='trim')  # stone Tushek sign panel, lettering not modelled
    s.box(U0,U0+0.18,V0,V1,8.15,8.65,mat='trim')
    for t in (0.08,0.24,0.4,0.56,0.72,0.88):
        u=U0+(U1-U0)*t; s.box(u-0.85,u+0.85,V1,V1+0.14,6.9,7.12,mat='accent')  # window crowns

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.7m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
