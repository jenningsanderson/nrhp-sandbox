#!/usr/bin/env python3
"""Strafford Union Academy (83001155), NH 202A and 126 Strafford.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1833 rectangular wood frame on split granite, 36ft wide x44ft deep, two stories, low-pitched gable roof, clapboard; SW gable facade 3 bays, central Greek Revival doorway corner blocks+tablet, 6-panel door, 12/8 sash above 6/6 below; closed pediment semicircular louvered fan; belfry at front of ridge: square stage, octagonal belfry paired antae, louvered pointed-arch openings, entablature, low octagonal drum, hemispherical dome, tall banneret weathervane; sides 4 windows/floor; rear 3 windows, center door, brick chimney.
MATCH: Top candidate 62c7516c score47.4 dist8.9m area222m2 named Strafford Historic Society (Austin Hall now society) 14.1x15.8m vs nomination 11x13.4m: confident. Others >110m rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 139.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001155'; NAME='Strafford Union Academy'; GERS='62c7516c-a861-4aad-b6bb-404e97750994'
ANG=139.0; EAVE=6.4; TOTAL=11.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.42, 0.4, 0.38, 1]; TEXTURE='clapboard'
ANCHOR=(-71.122489, 43.268609525)
FOOTPRINTS=[
 {'gersId': '62c7516c-a861-4aad-b6bb-404e97750994', 'version': 1, 'outline': [[-71.1225052, 43.2687044], [-71.1226202, 43.2686086], [-71.1224728, 43.2685147], [-71.1223578, 43.2686104], [-71.1225052, 43.2687044]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c2e50c20d7c751c04925e1e764a245400e356502d9c751c0513640c461a2454092a92798d6c751c0647f8fb05ea24540465acfb5d4c751c0c8ae59d361a24540c2e50c20d7c751c04925e1e764a24540',-71.122489,43.268609525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.5,5.5,-6.7,6.7,0,6.4); s.roof_gable(-5.5,5.5,-6.7,6.7,6.4,8.7,axis='v',over=0.4)
    s.walls(-1.5,1.5,3.4,6.4,7.6,9.3); s.cyl(0,4.9,1.45,9.3,10.5,mat='wall',seg=8)
    s.cone(0,4.9,1.55,10.5,11.35,mat='roof',seg=8)
    F=((-5.5,6.7),(5.5,6.7)); Lf=((-5.5,-6.7),(-5.5,6.7)); Rt=((5.5,6.7),(5.5,-6.7)); Bk=((5.5,-6.7),(-5.5,-6.7))
    s.win(F,0.5,1.2,0.15,2.7,'door')
    for t in (0.18,0.82): s.win(F,t,0.95,1.0,2.9)
    for t in (0.18,0.5,0.82): s.win(F,t,0.95,3.8,5.7)
    s.win(F,0.5,1.5,6.85,7.75,'disc')
    for t in (0.16,0.39,0.61,0.84):
     s.win(Lf,t,0.9,1.0,2.9); s.win(Lf,t,0.9,3.8,5.7); s.win(Rt,t,0.9,1.0,2.9); s.win(Rt,t,0.9,3.8,5.7)
    for t in (0.2,0.8): s.win(Bk,t,0.9,3.8,5.7)
    s.win(Bk,0.5,1.05,0.15,2.5,'door')
    s.band(-5.5,5.5,-6.7,6.7,6.05,6.4,mat='trim',off=0.1); s.band(-5.5,5.5,-6.7,6.7,0,0.5,mat='accent',off=0.06)
    s.box(-0.95,0.95,6.7,6.92,2.75,3.15,mat='trim')
    for uu in (-1.35,1.35):
     for vv in (3.65,6.15): s.box(uu-0.16,uu+0.16,vv-0.16,vv+0.16,7.6,9.3,mat='trim')
    s.box(-1.75,1.75,3.15,6.65,9.15,9.42,mat='trim')
    s.cyl(0,4.9,0.07,11.3,12.15,mat='accent',seg=6); s.box(-0.05,0.75,4.84,4.96,11.85,12.1,mat='accent')
    s.chimney(-3.6,-5.6,6.8,9.2,0.75,mat='accent'); s.steps(F,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 11.6m from nomination dimensions/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
