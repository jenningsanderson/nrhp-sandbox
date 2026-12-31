#!/usr/bin/env python3
"""Albion State Bank (79002024), Off U.S. 271, Albion.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok2-4. Albion State Bank: one-story irregularly rectangular red brick, approx 40x25 ft, 14 ft ceilings; front (south) one large oval-arch window and double-door entry at southeast corner, board panels in arch tops, three concrete steps, painted 'Armstrong Grocery' lettering low on front and high on east; west two smaller windows, east two large oval-arch windows near front plus rear door, rear center door flanked by medium windows. Photos 1-3 viewed.
MATCH: score 34.9, dist 5.1 m, area 142.8 m2, margin 20.8; footprint 12.9x11.1 m wider than nomination 40x25 ft -- irregular plan/addition, footprint fit flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 12.9m at -90.3deg, v 11.1m, front facade at +v (inferred where noted).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79002024"; NAME='Albion State Bank'; GERS="52782c61-91dc-433f-8a8b-d1365ecb8ab9"
ANG=-90.32; EAVE=5.2; TOTAL=5.65
U0=-6.46; U1=6.46; V0=-5.53; V1=5.53; CU=0.000; CV=0.000
WALL=[0.42, 0.15, 0.11, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-95.09979595,34.66341925)
FOOTPRINTS=[{'gersId': '52782c61-91dc-433f-8a8b-d1365ecb8ab9', 'version': 4, 'outline': [[-95.0998559, 34.663478], [-95.0998567, 34.6633611], [-95.099736, 34.6633605], [-95.0997352, 34.6634774], [-95.0998559, 34.663478]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000234000a64c657c0c8cedbd8ec54414056325b0d64c657c024f83a04e9544140f78e1a1362c657c0a77a32ffe8544140a490bf0f62c657c04b51d3d3ec5441400234000a64c657c0c8cedbd8ec544140",-95.09979595,34.66341925)
T,_th=uv_transform(ANG)
_ca,_sa=math.cos(math.radians(-ANG)),math.sin(math.radians(-ANG))
UVPTS=[(x*_ca-y*_sa-CU,x*_sa+y*_ca-CV) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V1-7.62),(U0,V1-7.62)); Lf=((U0,V1-7.62),(U0,V1)); Rt=((U1,V1),(U1,V1-7.62))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V1-7.62,V1,0,EAVE)  # stage5: 25ft depth spec, front-aligned
    s.box(U0-0.15,U1+0.15,V1-7.77,V1+0.15,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.38,2.2,0.7,4.5,'arch')  # large oval-arch front window
    s.win(F,0.86,1.7,0.25,3.4,'arch')  # corner double-door entry
    for t in (0.25,0.55): s.win(Rt,t,1.8,0.8,4.4,'arch')
    s.win(Rt,0.88,1.0,0.15,2.7,'door')
    for t in (0.35,0.7): s.win(Lf,t,1.3,1.2,3.9,'arch')
    s.win(Bk,0.5,1.05,0.15,2.9,'door')
    for t in (0.2,0.8): s.win(Bk,t,1.3,1.1,3.7)
    # Stage 3: materials/refinement
    s.band(U0,U1,V1-7.62,V1,EAVE-0.15,EAVE+0.25,mat='wall',off=0.14)  # brick parapet/cornice
    s.box(U0+0.6,U1-0.6,V1,V1+0.09,0.45,1.05,mat='accent')  # Armstrong Grocery painted sign band, lettering not modelled
    s.box(U1,U1+0.09,V0+0.6,V1-0.6,4.35,4.95,mat='accent')
    s.chimney(U0+1.6,V0+1.2,EAVE,TOTAL+0.9,0.65,mat='wall')
    s.steps(F,0.86,w=2.0,top=0.45,n=3)
    # Stage 5 fix (judge largest discrepancy)
    s.box(U0+0.5,U1-0.5,V1,V1+0.14,3.95,4.75,mat='accent')
    for i in range(14): s.box(U0+1.0+i*0.78,U0+1.42+i*0.78,V1+0.14,V1+0.2,4.12,4.58,mat='wall')  # Armstrong Grocery lettering ticks
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 5.65m from nomination dims/photo proportion; Overture height 3.329885244369507 noted, not sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
