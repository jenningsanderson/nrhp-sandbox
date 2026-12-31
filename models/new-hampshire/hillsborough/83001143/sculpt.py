#!/usr/bin/env python3
"""Whittaker, Caleb, Place (83001143), Perkins Pond Rd., Weare.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-hillsborough-4). c.1765 1-story Cape Cod clapboard cottage unfinished loft, gable roof, large off-center/center brick chimney, equal-length west addition, well house projecting north, 1902 dormers/new sash/open east porch, small attached barn west c.1815 gable large south/north doors. Photos mostly interior (panelled rooms, loft stair, door); exterior form from Section 7.
MATCH: score 34.4, dist 5.6m, 284m2 elongated 29x10m house+addition+barn plan; next candidate 208.7m rejected. Identity: confident (score>=34). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 10deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001143"; NAME="Whittaker, Caleb, Place"; GERS="d623778b-3c64-4782-a5e7-6e8f988ca23d"
ANG=10; EAVE=3.2; TOTAL=5.9
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.55, 0.32, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-71.74079133333333, 43.046243000000004)
FOOTPRINTS=[{'gersId': 'd623778b-3c64-4782-a5e7-6e8f988ca23d', 'version': 4, 'outline': [[-71.740723, 43.046285], [-71.741012, 43.046248], [-71.74099, 43.046158], [-71.740641, 43.046203], [-71.740661, 43.046286], [-71.740721, 43.046278], [-71.740723, 43.046285]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004819710168ef51c0cea5b8aaec854540637c98bd6cef51c0b1c05774eb8545406f2a52616cef51c071395e81e8854540e94482a966ef51c011fddafae98545400d1b65fd66ef51c09f211cb3ec854540779d0df967ef51c01c430070ec8545404819710168ef51c0cea5b8aaec854540",-71.74079133333333,43.046243000000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-1,11.3,-6.5,3.6,0,EAVE); s.roof_gable(-1,11.3,-6.5,3.6,EAVE,5.9,axis="u")  # original east
    s.walls(-10.5,-1,-6.5,3.7,0,EAVE); s.roof_gable(-10.5,-1,-6.5,3.7,EAVE,5.9,axis="u")  # west addition
    s.walls(-17.6,-10.5,-5.5,2.8,0,3.4,mat='roof'); s.roof_gable(-17.6,-10.5,-5.5,2.8,3.4,5.7,axis="u",gable='roof')  # barn, weathered-board tone + lower ridge separates it (stage 5)
    s.box(-10.65,-10.35,-6.6,3.8,0,3.3,mat='accent'); s.box(-1.15,-0.85,-6.6,3.8,0,3.3,mat='accent')  # shadow seams house/addition/barn
#STAGE2
    for u in (2,5,8.5): s.win(((-1,-6.5),(11.3,-6.5)),(u+1)/12.3,.8,1.0,2.7)
    s.win(((-1,-6.5),(11.3,-6.5)),.18,1.0,0,2.5,'door')
    for u in (-8,-4.5): s.win(((-10.5,-6.5),(-1,-6.5)),(u+10.5)/9.5,.8,1.0,2.7)
    s.win(((-17.6,-5.5),(-10.5,-5.5)),.5,2.6,0,3.1,'door'); s.win(((-10.5,2.8),(-17.6,2.8)),.5,2.6,0,3.1,'door')  # barn large S+N doors
    s.win(((-17.6,-5.5),(-10.5,-5.5)),.5,.8,3.6,4.7)  # barn loft light
    for u in (-16,-12): s.win(((-17.6,-5.5),(-10.5,-5.5)),(u+17.6)/7.1,.7,1.2,2.5)
    s.win(((-10.5,-6.5),(-1,-6.5)),.5,1.0,0,2.5,'door')  # addition south door
    for u in (-8,-4.5): s.win(((-10.5,3.7),(-1,3.7)),(u+10.5)/9.5,.8,1.0,2.7)  # addition north sash, regular
    for u in (2,6,9): s.win(((-1,3.6),(11.3,3.6)),(u+1)/12.3,.8,1.0,2.7)
    s.win(((11.3,-6.5),(11.3,3.6)),.5,.8,1.0,2.7)
#STAGE3
    s.chimney(-0.5,-1.4,4.5,7.0,1.4,mat='accent')
    for u in (3,7.5): s.dormer(u,-4.6,'S',3.7,w=1.0,h=1.1,depth=1.4)
    s.walls(3.7,6.9,3.6,6.0,0,2.8); s.roof_shed_v(3.7,6.9,3.6,6.0,3.3,2.8)  # well house projecting north, enlarged
    s.win(((3.7,6.0),(6.9,6.0)),.5,.8,1.0,2.4); s.win(((6.9,3.6),(6.9,6.0)),.5,.8,1.0,2.4)
    s.box(10.2,12.2,-4,1,2.7,3.0,mat='roof')  # east porch approx
    for v in (-3.6,-1.5,.6): s.column(12.0,v,0,2.7,.08)
    s.rail(((12.1,-4),(12.1,1)),.2,1.05,n=7)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.9m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
