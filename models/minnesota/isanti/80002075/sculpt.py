#!/usr/bin/env python3
"""Linden Barn (80002075), Co. Hwy. 19, Isanti, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1914 large round barn, concrete-block walls 18ft high, conical variation of gambrel raised-seam metal roof terminating in cupola, six ground doorways and small square windows evenly spaced around, smaller square second-floor windows under roofline at wider intervals, adjacent redwood silo with gambrel hexagonal roof (photo).
MATCH: score 24.2 dist 15.8m nearest by far (next 56.1m), 18.8x19.1m round footprint area262m2; assumptive nearest<=25m on Co Hwy 19, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 18.8m, v north depth 19.1m, rooted in Overture footprint bbox 18.8x19.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002075"; NAME='Linden Barn'; GERS="56629190-405d-49bf-8811-14265a6132dd"
ANG=0.0; EAVE=5.5; TOTAL=10.5; W=18.75; D=19.10
U0=-12.87; U1=5.88; V0=-10.64; V1=8.46
WALL=[0.66, 0.62, 0.56, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="concrete"
ANCHOR=(-93.17660939,45.52112225)
FOOTPRINTS=[
 {'gersId': '56629190-405d-49bf-8811-14265a6132dd', 'version': 4, 'outline': [[-93.1765468, 45.5211988], [-93.1767744, 45.5211774], [-93.1767455, 45.521026], [-93.1765716, 45.5210424], [-93.1765892, 45.5211347], [-93.1765576, 45.5211376], [-93.176556, 45.5211295], [-93.176534, 45.5211316], [-93.1765468, 45.5211988]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a90df38a4c4b57c0735b6ca4b6c2464048b19245504b57c00835e8f0b5c24640c58d5bcc4f4b57c0cf2edffab0c24640c1d9f7f24c4b57c028ea7184b1c24640eab4c93c4d4b57c0c7a7b68ab4c246400e773fb84c4b57c0a45b0aa3b4c24640687a89b14c4b57c08cbd175fb4c24640742843554c4b57c0c174b570b4c24640a90df38a4c4b57c0735b6ca4b6c24640",-93.17660939,45.52112225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.cyl(-3.5,-1.1,8.6,0,EAVE,mat='wall',seg=24); s.cone(-3.5,-1.1,9.3,EAVE,8.6,seg=24); s.cone(-3.5,-1.1,5.2,8.6,TOTAL,seg=24)
    s.cyl(U1-0.8,0,2.0,0,8.8,mat='accent',seg=12); s.cone(U1-0.8,0,2.35,8.8,10.4,seg=6)
    # STAGE2 openings/features
    import math as _m
    for i in range(6):
     a=_m.radians(i*60+15); u=-3.5+8.62*_m.cos(a); v=-1.1+8.62*_m.sin(a); s.box(u-0.75,u+0.75,v-0.18,v+0.18,0.1,2.9,mat='accent')
    for i in range(12):
     a=_m.radians(i*30); u=-3.5+8.62*_m.cos(a); v=-1.1+8.62*_m.sin(a); s.box(u-0.42,u+0.42,v-0.16,v+0.16,3.4,4.25,mat='accent')
    for i in range(6):
     a=_m.radians(i*60+45); u=-3.5+8.62*_m.cos(a); v=-1.1+8.62*_m.sin(a); s.box(u-0.35,u+0.35,v-0.16,v+0.16,4.65,5.3,mat='accent')
    # STAGE3 materials/refinement
    s.cyl(-3.5,-1.1,1.15,TOTAL-0.2,TOTAL+1.25,mat='wall',seg=8); s.cone(-3.5,-1.1,1.55,TOTAL+1.25,TOTAL+2.5,seg=8)
    s.column(-3.5,-1.1,TOTAL+2.5,TOTAL+3.5,0.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 10.5m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
