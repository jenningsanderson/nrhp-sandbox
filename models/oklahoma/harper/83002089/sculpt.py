#!/usr/bin/env python3
"""Page Soddy (83002089), SE of Buffalo, Buffalo.
Evidence read/viewed: 1902 one-story sod house 16x34 ft, 30-inch sod walls concrete-coated and whitewashed, shingled hipped roof, front door east, back door west, 2x2 double-hung window in each end, concrete slab porch west; photo shows small white hip-roof cottage in trees.
MATCH: only candidate 23.0 m, 6.8x5.7 m vs nomination 10.4x4.9 m, score 17.0; assumptive nearest<=25 m rural site; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 6.8m at -82.7deg, v depth 5.7m, centre offset (-0.0,-0.0) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002089"; NAME="Page Soddy"; GERS="05490fd8-07b7-4714-8f82-63fad2ab605f"
ANG=-82.7; EAVE=2.7; TOTAL=4.1; W=6.8; D=5.7; CU=-0.0; CV=-0.0
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.38, 0.33, 0.28, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-99.54784765,36.76857165)
FOOTPRINTS=[
 {'gersId': '05490fd8-07b7-4714-8f82-63fad2ab605f', 'version': 4, 'outline': [[-99.5478842, 36.7685991], [-99.5478745, 36.7685378], [-99.5478111, 36.7685442], [-99.5478208, 36.7686055], [-99.5478842, 36.7685991]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b03fe48810e358c0161e8f7461624240fef3346010e358c0b15e56725f624240b1b849560fe358c0e74306a85f6242406304f97e0fe358c04b033faa61624240b03fe48810e358c0161e8f7461624240",-99.54784765,36.76857165)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.0)
    s.win(Rt,.5,1.0,.95,2.25); s.win(Lf,.5,1.0,.95,2.25)
    s.win(F,.5,1.05,.1,2.35,'door'); s.win(Bk,.5,1.05,.1,2.35,'door')
    s.box(U0-1.5,U0,V0+.7,V1-.7,0,.18,mat='trim')
    s.band(U0,U1,V0,V1,.25,.5,mat='accent',off=.05)
    # stage-5 fix: thick sod walls/whitewash bands, slab porch
    s.band(U0,U1,V0,V1,0,2.7,mat='trim',off=.16)
    s.band(U0,U1,V0,V1,.55,.95,mat='accent',off=.2)
    s.band(U0,U1,V0,V1,2.25,2.6,mat='accent',off=.2)
    s.box(U0-1.9,U0,V0+.5,V1-.5,0,.28,mat='accent')
    s.box(U0,U1,V1,V1+.18,0,EAVE,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.7m/total 4.1m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
