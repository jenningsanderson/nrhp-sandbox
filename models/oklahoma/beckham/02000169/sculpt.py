#!/usr/bin/env python3
"""Danner, J.W., House (02000169), 408 N. Fourth St., Sayre.
Evidence read/viewed: c.1905 one-and-half-story near-square rock-faced concrete block house, steep almost pyramidal hipped roof (ridge ~2ft perpendicular to facade) with four hipped dormers centred in each slope, boxed eaves, dormers clapboard with 1/1 window wide surround crown mould, full-width west front porch c.1910 virtually flat roof on large stucco corner piers + elliptical arches + battered posts flanking central steps (5 concrete steps), centred Craftsman multi-pane entry flanked by single windows, south three openings, east rear door+window, north two offset windows, concrete block foundation. Photos 1-3 viewed.
MATCH: score 90.0 point-in-footprint, area 253.7m2, margin 66.2; identity confident.
Frame: u at 1.69deg from east, u -9.18..9.36m, v -10.03..8.7m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02000169"; NAME="Danner, J.W., House"; GERS="c2fafa3e-0b2f-468e-ab66-7837a9cae6ee"
ANG=1.69; EAVE=3.6; TOTAL=8.2; U0=-9.18; U1=9.36; V0=-10.03; V1=8.7; W=U1-U0; D=V1-V0
WALL=[0.7,0.62,0.5,1]; ROOF=[0.32, 0.28, 0.26, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-99.63971822,35.29510184)
FOOTPRINTS=[
 {'gersId': 'c2fafa3e-0b2f-468e-ab66-7837a9cae6ee', 'version': 4, 'outline': [[-99.63982, 35.2951245], [-99.6397771, 35.2951256], [-99.6397728, 35.2950097], [-99.639612, 35.2950136], [-99.6396149, 35.2950912], [-99.6396618, 35.2950901], [-99.6396652, 35.2951819], [-99.639822, 35.2951781], [-99.63982, 35.2951245]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e9d495cff2e858c0cadfbda3c6a54140b44ea61bf2e858c02f1bf8acc6a54140b4379d09f2e858c05bc0bae0c2a5414044882b67efe858c007f07101c3a5414032625573efe858c030ab668cc5a5414008e00b38f0e858c0cb6f2c83c5a54140ea984e46f0e858c0826f3f85c8a54140b950f9d7f2e858c06aff5e65c8a54140e9d495cff2e858c0cadfbda3c6a54140",-99.63971822,35.29510184)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-6.6,6.6,-6.4,6.4,0,EAVE)
    s.roof_hip(-6.6,6.6,-6.4,6.4,EAVE,TOTAL,5.6,over=0.45)
    # Stage 2: openings/features
    s.win(Lf,0.5,1.25,0.2,2.75,'door')
    s.win(Lf,0.18,1.0,1.0,2.7); s.win(Lf,0.82,1.35,1.0,2.7)
    for t in (0.2,0.45,0.55,0.8): s.win(Bk,t,0.95,1.0,2.7)
    s.win(Rt,0.42,1.1,0.2,2.6,'door'); s.win(Rt,0.68,0.95,1.0,2.7)
    for t in (0.3,0.72): s.win(F,t,0.95,1.0,2.7)
    # Stage 3: materials/refinement
    s.box(-9.0,-6.6,-6.4,6.4,3.15,3.42,mat='roof')
    for vv in (-6.1,6.1): s.box(-8.9,-8.15,vv-0.38,vv+0.38,0,3.15,mat='wall')
    for vv in (-1.15,1.15): s.column(-8.55,vv,0.55,3.15,0.17,mat='wall')
    s.box(-8.95,-8.2,-6.4,6.4,0,0.55,mat='wall')
    s.steps(((-9.0,-6.4),(-9.0,6.4)),0.5,w=2.2,top=0.55,n=5)
    s.dormer(-4.7,0,'W',4.55,w=1.7,h=1.65,depth=1.7)
    s.dormer(4.7,0,'E',4.55,w=1.7,h=1.65,depth=1.7)
    s.dormer(0,-4.55,'S',4.55,w=1.7,h=1.65,depth=1.7)
    s.dormer(0,4.55,'N',4.55,w=1.7,h=1.65,depth=1.7)
# Stage 5 fix: full-width arched front porch with stucco piers barely reads
    segP=((-9.05,-6.4),(-9.05,6.4))
    for t in (0.18,0.5,0.82): s.win(segP,t,2.6,0.55,3.15,'arch')
    for vv in (-6.1,-2.05,2.05,6.1): s.box(-9.25,-8.35,vv-0.5,vv+0.5,0,3.3,mat='wall')
    s.box(-9.3,-6.5,-6.65,6.65,3.3,3.62,mat='roof')
    s.band(-6.6,6.6,-6.4,6.4,0,0.5,mat='accent',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.2m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
