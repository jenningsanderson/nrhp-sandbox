#!/usr/bin/env python3
"""Tamaha Jail and Ferry Landing (80003266), NE of Stigler, Stigler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok2-4. Tamaha Jail c.1895: small sandstone-block jail, 8x12 ft, front door, small window left of door, windows on each end; ferry landing has no remaining structures and is not modelled. Photo 2 viewed (front of jail); photo 1 is landing/river.
MATCH: nearest candidate 1547ed26 (241.7 m2, 20.2 m) explicitly rejected as far too large for 8x12 ft jail; chosen named 'Tamaha Jail' candidate, 67.6 m, 16.3 m2, 4.4x3.7 m -- name+size convergence, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 4.5m at 148.5deg, v 3.7m, front facade at +v (inferred where noted).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003266"; NAME='Tamaha Jail and Ferry Landing'; GERS="21b9a1b1-2df9-4c00-98e7-c80bf2ce0947"
ANG=148.53; EAVE=2.6; TOTAL=2.95
U0=-2.23; U1=2.23; V0=-1.84; V1=1.84; CU=-0.000; CV=-0.000
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.2, 0.17, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-94.98204440,35.39872245)
FOOTPRINTS=[{'gersId': '21b9a1b1-2df9-4c00-98e7-c80bf2ce0947', 'version': 1, 'outline': [[-94.9820129, 35.3987261], [-94.9820545, 35.398747], [-94.9820759, 35.3987188], [-94.9820343, 35.3986979], [-94.9820129, 35.3987261]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000270a24cd9be57c0e3c7f37409b34140f0181efbd9be57c0663046240ab34140252ce054dabe57c07226b73709b34140378364a6d9be57c0f0bd648808b341400270a24cd9be57c0e3c7f37409b34140",-94.98204440,35.39872245)
T,_th=uv_transform(ANG)
_ca,_sa=math.cos(math.radians(-ANG)),math.sin(math.radians(-ANG))
UVPTS=[(x*_ca-y*_sa-CU,x*_sa+y*_ca-CV) for x,y in PTS]
F=((-1.83,1.22),(1.83,1.22)); Bk=((1.83,-1.22),(-1.83,-1.22)); Lf=((-1.83,-1.22),(-1.83,1.22)); Rt=((1.83,1.22),(1.83,-1.22))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-1.83,1.83,-1.22,1.22,0,EAVE)  # stage5: 12x8ft spec inside oversize footprint
    s.box(-2.0,2.0,-1.39,1.39,EAVE,TOTAL,mat='roof')  # near-flat cap as photographed
    # Stage 2: openings/features
    s.win(F,0.62,0.85,0.05,2.15,'door')
    s.win(F,0.28,0.55,1.45,1.95)  # small window left of door
    s.win(Lf,0.5,0.55,1.2,1.95); s.win(Rt,0.5,0.55,1.2,1.95)
    # Stage 3: materials/refinement
    s.band(-1.83,1.83,-1.22,1.22,EAVE-0.22,EAVE,mat='accent',off=0.05)
    s.steps(F,0.62,w=1.2,top=0.18,n=1)
    # Stage 5 fix (judge largest discrepancy)
    for h in (0.65,1.3,1.95): s.band(-1.83,1.83,-1.22,1.22,h,h+0.09,mat='accent',off=0.04)  # sandstone coursing
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.6m/total 2.95m from nomination dims/photo proportion; Overture height None noted, not sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
