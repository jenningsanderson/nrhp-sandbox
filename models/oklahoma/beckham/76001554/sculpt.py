#!/usr/bin/env python3
"""Whited Grist Mill (76001554), 306 E. 7th St., Elk City.
Evidence read/viewed: 1903-04 Whited Grist Mill, wooden building, mill room roughly 17x32ft, sheller room attached east under lean-to roof, lean-to over wagon scales beyond, south hammermill addition, separate 1928 storage building west (not modelled), painted sign across front 'CORN GROUND INTO MEAL OR CHOPS AT ANY TIME 1903', small square window in gable front. Photos 1-2 viewed (front from NW, east side lean-to).
MATCH: score 10.1, dist 29.9m, area 90.0m2, 11.3x8.0m; no candidate meets score/distance bar, this nearest rectangle matches mill+lean-to size and sits south toward Elk Creek as described; assumptive identity_held, wrong-building risk flagged for judge/coordinator.
Frame: u at 1.12deg from east, u -5.65..5.65m, v -3.99..3.99m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001554"; NAME="Whited Grist Mill"; GERS="d315eee6-f919-4e7d-8476-517105d5ad83"
ANG=1.12; EAVE=2.8; TOTAL=4.7; U0=-5.65; U1=5.65; V0=-3.99; V1=3.99; W=U1-U0; D=V1-V0
WALL=[0.44,0.34,0.24,1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.16, 0.14, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-99.40408845,35.40534255)
FOOTPRINTS=[
 {'gersId': 'd315eee6-f919-4e7d-8476-517105d5ad83', 'version': 4, 'outline': [[-99.4041515, 35.4053776], [-99.4041498, 35.4053055], [-99.4040254, 35.4053075], [-99.4040271, 35.4053796], [-99.4041515, 35.4053776]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000047c8409eddd958c0f743c769e3b34140d66b1f97ddd958c0c8b1f50ce1b3414036f0598ddbd958c069a9bc1de1b34140a74c7b94dbd958c0983b8e7ae3b3414047c8409eddd958c0f743c769e3b34140",-99.40408845,35.40534255)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+1.6,U1-0.4,V0,V1,0,EAVE)
    s.roof_gable(U0+1.6,U1-0.4,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    s.win(Lf,0.5,0.75,3.15,3.95); s.win(Lf,0.5,1.1,0.1,2.25,'door')
    s.win(Bk,0.35,0.9,1.1,2.2); s.win(F,0.55,0.9,1.1,2.2)
    # Stage 3: materials/refinement
    s.box(U0-0.2,U0+1.7,V0+0.5,V1-0.5,0,2.15,mat='wall')
    s.roof_shed_u(U0-0.2,U0+1.7,V0+0.5,V1-0.5,1.95,2.55,over=0.25)
    s.box(U0+2.0,U1-0.9,V1+0.02,V1+0.10,1.55,2.25,mat='accent')
    s.box(U0+2.4,U1-1.3,V0-0.10,V0-0.02,1.55,2.25,mat='accent')
# Stage 5 fix: painted front sign lettering absent (identity assumptive/weak unchanged)
    s.box(U0+1.8,U1-0.6,V1,V1+0.22,1.35,2.5,mat='accent')
    for i in range(7): s.box(U0+2.4+i*1.15,U0+3.0+i*1.15,V1+0.22,V1+0.34,1.62,2.24,mat='trim')
    s.box(U0+1.8,U1-0.6,V0-0.22,V0,1.35,2.5,mat='accent')
    s.win(((U1-0.4,V0),(U1-0.4,V1)),0.5,2.6,0.4,3.0,'disc')
    s.box(U1-0.4,U1+0.9,-0.5,0.5,2.2,2.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.8m/total 4.7m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
