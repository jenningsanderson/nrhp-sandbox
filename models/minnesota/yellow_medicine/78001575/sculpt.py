#!/usr/bin/env python3
"""Lund, John G., House (78001575), 101 W. 4th St., Canby.
Evidence: 1891 wood-frame clapboard vernacular house (28x24ft SE section) transformed 1900 into Queen Anne: asymmetrical composition, two-story tower with recessed porch, multi-gabled roof (seven gables per museum), encircling porches, ball-and-stick portieres/balustrades on second-story porches, stained-glass windows/transoms, turned posts/spindlework/gingerbread. Carriage barn west (separate). NPS Section 7 read; Photos south+east facades and barn viewed.
MATCH: Score 36.2, dist 3.8m, 237.9m2 ML rectangle 17.5x13.5m, margin 27.4 over next; size fits enlarged Queen Anne + porches. Front taken as SE long side (-v). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 56.7deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001575"; NAME="Lund, John G., House"; GERS="14935bee-2532-4011-885a-3f4b7759a2fe"
ANG=56.7; EAVE=6.6; TOTAL=10.6
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.35, 0.22, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-96.27286300,44.71160925)
FOOTPRINTS=[
 {'gersId': '14935bee-2532-4011-885a-3f4b7759a2fe', 'version': 4, 'outline': [[-96.272731, 44.711642], [-96.272874, 44.711709], [-96.272995, 44.711576], [-96.272852, 44.71151], [-96.272731, 44.711642]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000be66b96c741158c0e23ac615175b4640707b82c4761158c06aa2cf47195b46402d3e05c0781158c02b4f20ec145b46407c293c68761158c073637ac2125b4640be66b96c741158c0e23ac615175b4640",-96.27286300,44.71160925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-8.2,8.2,-6.2,6.2,0,EAVE)
    s.roof_gable(-8.2,2.0,-6.2,6.2,EAVE,9.4,axis='v')
    s.roof_gable(0.5,8.2,-6.2,3.0,EAVE,9.0,axis='u')
    s.cyl(-6.8,-4.6,2.0,0,7.6,mat='wall',seg=8)  # two-story tower, front corner
    s.cone(-6.8,-4.6,2.45,7.6,TOTAL,seg=8)
    # Stage 2: openings/features
    F=((-8.2,-6.2),(8.2,-6.2)); Bk=((8.2,6.2),(-8.2,6.2)); Lf=((-8.2,6.2),(-8.2,-6.2)); Rt=((8.2,-6.2),(8.2,6.2))
    for t in (0.3,0.45,0.62,0.8,0.93):
        s.win(F,t,0.95,1.0,2.9); s.win(F,t,0.95,3.9,5.9)
    s.win(F,0.18,1.15,0.15,2.6,'door')
    for seg in (Bk,Lf,Rt):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,0.9,1.0,2.9); s.win(seg,t,0.9,3.9,5.9)
    s.win(F,0.62,0.8,7.2,8.4,'arch')  # stained-glass gable window
    # Stage 3: materials/refinement
    # encircling porch: deck, roof, columns, second-story balcony rail
    s.box(-8.6,8.6,-7.5,-6.2,0.25,0.45,mat='trim'); s.box(-8.6,8.6,-7.5,-6.1,3.25,3.45,mat='roof')
    for u in (-8.2,-5.5,-2.8,0,2.8,5.5,8.2): s.column(u,-7.25,0.45,3.25,0.09)
    s.rail(((-8.4,-7.35),(8.4,-7.35)),3.45,4.25,n=17)
    s.band(-8.2,8.2,-6.2,6.2,6.3,6.6,mat='trim')
    s.box(-3.4,1.4,-6.35,-6.2,7.0,7.35,mat='accent')  # gingerbread gable band (detail simplified)
    s.box(4.2,7.6,-6.35,-6.2,6.9,7.2,mat='accent')
    s.column(-6.8,-4.6,TOTAL,TOTAL+0.8,0.05,mat='accent')  # tower finial
    s.chimney(3.5,2.5,8.2,10.0,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF / MN SHPO nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
