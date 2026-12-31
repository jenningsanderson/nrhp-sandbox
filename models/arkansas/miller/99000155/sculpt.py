#!/usr/bin/env python3
"""Wadley, J.K., House (99000155), 618 Pecan St., Texarkana.
Evidence: 1895 two-story Free Classic Queen Anne frame house, hipped roof side gables, weatherboard lower + fishscale shingles upper, wraparound porch with pedimented gable + grouped columns on piers + dentil cornice, oversized dormer Palladian louvered vents, large Florentine stained-glass window, onion-dome turret with finial at rounded south corner, porte-cochere + sun room SE, 1904 rear addition, two corbeled brick chimneys. Section 7 read; photo viewed. Guest house/garage not modelled.
MATCH: score 31.3 dist 8.7m area 170.7m2 east-of-Pecan candidate chosen over top-scored 289.8m2 west-of-Pecan complex (score 33.0): nomination front SW + SE porte-cochere and Garrison 600 Pecan alignment place house east of Pecan; west candidate faces wrong way. Identity_held close margin; footprint diagonal/merged with porte-cochere flagged.
Frame: u width 25.3m at 120deg, v depth 10.4m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000155"; NAME="Wadley, J.K., House"; GERS="82c0f964-53a7-4776-980c-b6a658e94c1d"
ANG=120; EAVE=7.0; TOTAL=10.2; W=25.3; D=10.4
U0=-12.7; U1=12.6; V0=-4.2; V1=6.2
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.93, 0.9, 0.84, 1]; TEXTURE="weatherboard"
ANCHOR=(-94.03649747,33.42980943)
FOOTPRINTS=[
 {'gersId': '82c0f964-53a7-4776-980c-b6a658e94c1d', 'version': 4, 'outline': [[-94.0364931, 33.4298125], [-94.036543, 33.4299113], [-94.0365945, 33.4298932], [-94.0364927, 33.4296917], [-94.0364048, 33.4297226], [-94.0364567, 33.4298253], [-94.0364931, 33.4298125]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e6c127e7558257c0bc74931804b74040747973b8568257c026d75e5507b74040aa2d7590578257c0eb6289bd06b74040bc427ae5558257c06b6e3b2300b74040b75acc74548257c011ad702601b74040168e7b4e558257c0273ff38304b74040e6c127e7558257c0bc74931804b74040",-94.03649747,33.42980943)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-10.5,7.5,-4.0,3.6,0,7.0)
    s.roof_hip(-10.5,7.5,-4.0,3.6,7.0,10.2,4.0,over=0.55)
    s.roof_gable(-10.5,-4.5,-4.0,3.9,7.0,9.6,axis='v',over=0.35)  # side gable
    s.box(-10.5,10.5,3.6,6.0,0,0.55,mat='trim')  # wraparound porch deck
    s.cyl(6.8,3.4,1.85,0,7.6,mat='wall',seg=14)  # rounded south corner turret
# STAGE2
    s.win(F,0.30,1.5,0.55,3.5,'door')
    for t in (0.14,0.44,0.60):
        s.win(F,t,1.35,1.1,3.6); s.win(F,t,1.25,4.5,6.8)
    s.win(F,0.78,2.0,4.3,6.9,'arch')  # Florentine window
    for seg in (L,R):
        for t in (0.3,0.55,0.8): s.win(seg,t,1.15,1.1,3.6); s.win(seg,t,1.15,4.5,6.8)
    for t in (0.3,0.55,0.8): s.win(B,t,1.15,1.1,3.6); s.win(B,t,1.15,4.5,6.8)
    s.dormer(-6.5,4.9,'S',7.3,w=3.0,h=1.7,depth=2.0)  # Palladian dormer
# STAGE3
    # onion dome: stacked cones approximating profile (not a spire)
    s.cone(6.8,3.4,2.15,7.6,8.7,mat='roof',seg=14)
    s.cone(6.8,3.4,1.55,8.55,9.9,mat='roof',seg=14)
    s.cyl(6.8,3.4,0.06,9.9,10.9,mat='trim')  # finial
    s.roof_shed_v(-10.8,10.8,3.4,6.3,4.15,3.55,over=0.15)
    s.roof_gable(-6.2,-2.2,3.6,6.5,4.15,5.5,axis='v',over=0.2)  # porch pediment
    for u in (-9.8,-6.0,-4.6,-2.8,0.5,3.8,7.0,10.0):
        s.box(u-0.34,u+0.34,5.55,6.05,0,1.15,mat='wall')
        s.column(u-0.16,5.8,1.15,3.55,0.09,mat='trim'); s.column(u+0.16,5.8,1.15,3.55,0.09,mat='trim')
    s.rail(((-10.3,5.95),(10.3,5.95)),0.55,1.45,n=22)
    s.band(-10.5,7.5,-4.0,3.6,3.85,4.15,mat='trim',off=0.1)  # shingle/weatherboard break
    s.chimney(-7,-2.5,8.2,10.6,0.8); s.chimney(3,-3,8.2,10.6,0.8)
    s.steps(F,0.30,w=2.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination form, storey count and photo proportion; Overture height 4.54m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
