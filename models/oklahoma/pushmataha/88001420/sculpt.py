#!/usr/bin/env python3
"""Snow School (88001420), US 271, Snow.
MATCH: score 39.0, dist 14.0 m, area 283.6 m2, margin 14.8; footprint 11.6x24.4 m vs nomination 8.2x22.9 m and candidate named 'Snow Post Office' -- identity_held (possible reuse/offset). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 24.4m at 81.6deg, v 11.6m, front facade at +v (inferred where noted).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001420"; NAME='Snow School'; GERS="c4e9291b-659e-4db3-865e-e83317c7728d"
ANG=81.57; EAVE=3.6; TOTAL=5.5
U0=-12.22; U1=12.22; V0=-5.81; V1=5.81; CU=0.000; CV=0.002
WALL=[0.52, 0.44, 0.36, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.86, 0.84, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-95.41271722,34.39698580)
FOOTPRINTS=[{'gersId': 'c4e9291b-659e-4db3-865e-e83317c7728d', 'version': 3, 'outline': [[-95.4126352, 34.3970875], [-95.4127603, 34.3971027], [-95.4127992, 34.3968841], [-95.4126742, 34.3968689], [-95.4126352, 34.3970875]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006b4b789d68da57c0401361c3d332414094652daa6ada57c09fd3e242d432414028f4554d6bda57c0b5e62219cd324140ca390c4169da57c05626a199cc3241406b4b789d68da57c0401361c3d3324140",-95.41271722,34.39698580)
T,_th=uv_transform(ANG)
_ca,_sa=math.cos(math.radians(-ANG)),math.sin(math.radians(-ANG))
UVPTS=[(x*_ca-y*_sa-CU,x*_sa+y*_ca-CV) for x,y in PTS]
F=((U0,4.1),(U1,4.1)); Bk=((U1,-4.1),(U0,-4.1)); Lf=((U0,-4.1),(U0,4.1)); Rt=((U1,4.1),(U1,-4.1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,-4.1,4.1,0,EAVE)  # stage5: 27ft/8.2m width spec
    s.roof_hip(U0,U1,-4.1,4.1,EAVE,TOTAL,3.4,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.5,1.9,0.15,2.85,'door')  # recessed two-door entry
    for t in (0.16,0.84): s.win(F,t,1.0,1.25,3.15)
    for t in (0.14,0.24,0.34,0.62,0.72,0.82): s.win(Bk,t,1.25,1.15,3.3)  # rear classroom groups
    s.win(Lf,0.5,0.95,1.25,3.15); s.win(Rt,0.5,0.95,1.25,3.15)
    # Stage 3: materials/refinement
    s.steps(F,0.5,w=2.4,top=0.45,n=3)
    # Stage 5 fix (judge largest discrepancy)
    s.box(-2.0,2.0,4.1,5.15,0,3.4,mat='wall'); s.roof_gable(-2.2,2.2,3.9,5.35,3.4,4.65,axis='v',over=0.2)
    s.win(((-2.0,5.15),(2.0,5.15)),0.5,1.9,0.12,2.9,'door')
    s.box(-1.25,1.25,5.15,5.28,2.95,3.42,mat='accent')
    for i in range(4): s.box(-0.95+i*0.55,-0.62+i*0.55,5.28,5.34,3.05,3.32,mat='wall')  # SNOW lettering ticks
    for u in (-9.5,-6.5,6.5,9.5): s.box(u-0.35,u+0.35,4.1,4.75,0,2.6,mat='wall')  # stone buttresses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.5m from nomination dims/photo proportion; Overture height 3.722825050354004 noted, not sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
