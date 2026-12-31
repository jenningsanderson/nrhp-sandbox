#!/usr/bin/env python3
"""Norton, John H., and Company Store (83002987), 180 N. Railroad Ave., Willcox.
Evidence read/viewed: Large single-story adobe commercial store (documented 84x100ft) with 2-story dwelling (20x60ft) at rear under corrugated-tin gable; continuous storefront, three-bay display windows/transoms flanking recessed central entry plus two more storefronts, stepped pressed-metal parapet/boomtown vestige, flat awning on struts/posts. Photos 1-4 viewed.
MATCH: Score 38.3 dist 1.7m, named 'Willcox Commercial' in Overture, area 392.0m2; footprint 30.5x12.9m is partial vs documented depth, merged/partial flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30.5m at -29.4deg, v depth 12.9m, modelled block offset (-0.7,0.0) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002987"; NAME='Norton, John H., and Company Store'; GERS="95c53152-67e7-4c02-8a2e-9f5e0297639b"
ANG=-29.4; EAVE=4.3; TOTAL=6.6; W=30.5; D=12.9; OX=-0.7; OY=0.0
WALL=[0.87, 0.8, 0.68, 1]; ROOF=[0.58, 0.56, 0.54, 1]; ACCENT=[0.42, 0.36, 0.3, 1]; TEXTURE="adobe"
ANCHOR=(-109.83089388,32.25312735)
FOOTPRINTS=[
 {'gersId': '95c53152-67e7-4c02-8a2e-9f5e0297639b', 'version': 1, 'outline': [[-109.8307256, 32.2531134], [-109.8310075, 32.2532487], [-109.8310753, 32.2531476], [-109.8310359, 32.2531287], [-109.8307934, 32.2530123], [-109.8307256, 32.2531134]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000ccfcb49b2a755bc0f596170566204040c4ce143a2f755bc0942012746a204040db80745630755bc0cb87fb2367204040531333b12f755bc0e916708566204040e4ae14b82b755bc02dfe00b562204040ccfcb49b2a755bc0f596170566204040",-109.83089388,32.25312735)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # stage 5: documented 84x100ft (25.6x30.5m); front at footprint front, depth extends rear
    s.walls(OX-15.25,OX+15.25,OY-19.15,OY+6.45,0,EAVE)
    s.roof_shed_v(OX-15.25,OX+15.25,OY-19.15,OY+6.45,EAVE+0.55,EAVE+0.1,over=0.25)
    s.walls(OX-9.15,OX+9.15,OY-19.15,OY-13.05,0,6.4)  # rear 2-story dwelling 60x20ft
    s.roof_gable(OX-9.15,OX+9.15,OY-19.15,OY-13.05,6.4,8.1,axis='u',over=0.35)
    # Stage 2: openings/features on modelled walls
    F=((OX-15.25,OY+6.45),(OX+15.25,OY+6.45))
    for t in (0.09,0.22,0.35,0.65,0.78,0.91):  # continuous 3-bay display + transoms
        s.win(F,t,2.6,0.45,3.15); s.win(F,t,2.6,3.25,3.85)
    s.win(F,0.5,1.9,0.2,3.15,'door')  # recessed central entry bay
    RB=((OX+9.15,OY-19.15),(OX-9.15,OY-19.15))
    for t in (0.2,0.5,0.8): s.win(RB,t,1.0,1.0,2.7); s.win(RB,t,1.0,4.3,6.0)
    for seg in (((OX-15.25,OY-19.15),(OX-15.25,OY+6.45)),((OX+15.25,OY+6.45),(OX+15.25,OY-19.15))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.0,1.0,2.7)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # stepped boomtown parapet + attached flat awning on posts
    s.box(OX-15.25,OX+15.25,OY+6.25,OY+6.5,EAVE,TOTAL-0.9,mat='accent')  # stepped parapet
    s.box(OX-8,OX+8,OY+6.25,OY+6.5,TOTAL-0.9,TOTAL,mat='accent')
    s.box(OX-14.65,OX+14.65,OY+6.45,OY+8.65,3.35,3.55,mat='roof')  # flat awning
    for u in (-13,-8,-3,3,8,13): s.column(OX+u,OY+8.4,0,3.35,0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 6.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
