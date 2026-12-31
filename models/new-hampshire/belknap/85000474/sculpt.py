#!/usr/bin/env python3
"""New Hampton Community Church (85000474), Main St., New Hampton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed). Greek Revival wooden church, west gable to Main St, 1-story high main block over exposed basement, flush-board 3-bay west facade, recessed entry behind distyle-in-antis pedimented portico (2 Doric columns), 3-stage tower above portico (base, clock stage with round black clock, open belfry, low hip cap + weathervane), clapboard sides with wide pilasters, entablature/box cornice, metal gable roof, 2 brick chimneys near east end, 3 tall double 6/6 windows each side + blank west bay, side entry NE, semicircular stained-glass rear window, 1-story hip kitchen addition at rear basement. Photo 1 (west front) viewed.
MATCH: ASSUMPTIVE identity_held: nearest candidate 23.0m, score17.0, 262.8m2 rectangular 22.1x11.9m E-W block SW of NRHP point - size/orientation converge with west-gable church on Main St; named candidate 8d692726 is New Hampton Town Office (rejected, wrong identity, 59.3m). No name/address convergence in footprint data, so flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 101deg, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000474"; NAME="New Hampton Community Church"; GERS="2cba1159-19fe-48b3-9cb0-799e4c8dc763"
ANG=101; EAVE=6.8; TOTAL=17.2
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.25, 0.25, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-71.648412275,43.606321600)
FOOTPRINTS=[
 {'gersId': '2cba1159-19fe-48b3-9cb0-799e4c8dc763', 'version': 4, 'outline': [[-71.6485608, 43.6063559], [-71.6485328, 43.60625], [-71.6482637, 43.6062873], [-71.6482918, 43.6063932], [-71.6485608, 43.6063559]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ed5d280582e951c04a1ef4119dcd45408898b78f81e951c09a99999999cd4540c6ab07277de951c075bd7ed29acd4540f5d0e39c7de951c02642d94a9ecd4540ed5d280582e951c04a1ef4119dcd4540",-71.648412275,43.606321600)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # --- stage 1 massing
    s.walls(-6,6,-9,11,0,EAVE)
    s.roof_gable(-6,6,-9,11,EAVE,9.5,axis="v",over=0.35)
    s.walls(-4,4,-11,-9,0,3.0)  # rear kitchen addition
    s.roof_hip(-4,4,-11,-9,3.0,4.2,1.2,over=0.25)
    s.walls(-2.6,2.6,8.2,11.2,EAVE,10.6)  # tower base
    s.walls(-2.1,2.1,8.7,11.0,10.6,13.0)  # clock stage
    s.walls(-1.8,1.8,9.0,10.9,13.0,15.8)  # belfry
    s.pyramid(0,9.95,2.0,1.15,15.8,17.2)
    # --- stage 2 openings
    F=((-6,11),(6,11)); Bk=((6,-9),(-6,-9)); Lf=((-6,-9),(-6,11)); Rt=((6,11),(6,-9))
    for u in (-4.2,4.2): s.win(F,(u+6)/12,1.5,1.6,5.6)
    s.win(F,0.5,1.8,0.7,3.6,'door')
    for t in (0.32,0.52,0.72):
        s.win(Lf,t,1.5,1.8,5.6); s.win(Rt,t,1.5,1.8,5.6)
    s.win(Lf,0.12,1.0,0.7,3.0,'door')
    s.win(Bk,0.5,1.6,2.2,5.2,'arch'); s.win(Bk,0.28,0.9,2.0,4.6); s.win(Bk,0.5,0.8,7.2,8.8)
    s.win(((-2.1,11.0),(2.1,11.0)),0.5,1.5,11.0,12.5,'disc')  # clock
    for seg in (((-1.8,10.9),(1.8,10.9)),((1.8,9.0),(-1.8,9.0)),((-1.8,9.0),(-1.8,10.9)),((1.8,10.9),(1.8,9.0))):
        s.win(seg,0.5,1.1,13.4,15.4,'arch')
    # --- stage 3 refinement
    s.band(-6,6,-9,11,0,1.0,mat='accent',off=0.07)
    s.band(-6,6,-9,11,6.2,EAVE,mat='trim',off=0.12)
    s.band(-2.6,2.6,8.2,11.2,10.25,10.6,mat='trim',off=0.12)
    s.band(-2.1,2.1,8.7,11.0,12.7,13.0,mat='trim',off=0.12)
    s.band(-1.8,1.8,9.0,10.9,15.45,15.8,mat='trim',off=0.12)
    s.column(-1.6,11.35,0.7,6.2,0.28); s.column(1.6,11.35,0.7,6.2,0.28)
    s.roof_gable(-3.1,3.1,9.2,11.6,6.2,7.9,axis="v",over=0.15)
    s.steps(F,0.5,w=2.4,top=0.7,n=4)
    s.chimney(-2.5,-7.5,8.2,10.3,0.7,mat='accent'); s.chimney(2.5,-7.5,8.2,10.3,0.7,mat='accent')
    for u in (-5.7,-2.9,2.9,5.7): s.box(u-0.28,u+0.28,11.0,11.18,1.0,6.2,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 17.2m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
