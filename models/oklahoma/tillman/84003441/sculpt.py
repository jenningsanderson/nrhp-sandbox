#!/usr/bin/env python3
"""Laney, J. D., House (84003441), SW of Frederick, Frederick.
Evidence: 1928-29 one-story native-stone bungalow, intersecting gables cement-asbestos shingles, return cornices, stone gable ends with LANEY letters, large NE fireplace/chimney, 6/1 windows, front porch on four stone columns, limestone quoins, stone yard wall/arch (not modelled). Photos front/side viewed.
MATCH: point-in-footprint score 90; GERS 1b53bf3a-21e0-48de-b533-08b6fdc416c6 v4 score 90.0 dist 0.0m area 307.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 25.2m at 1.1deg, v depth 12.2m, front at +v, centre offset (0.0,0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003441"; NAME='Laney, J. D., House'; GERS="1b53bf3a-21e0-48de-b533-08b6fdc416c6"
ANG=1.1; EAVE=3.6; TOTAL=6.2; W=25.2; D=12.2; CU=0.0; CV=0.0
WALL=[0.42, 0.36, 0.3, 1]; ROOF=[0.48, 0.46, 0.42, 1]; ACCENT=[0.75, 0.7, 0.6, 1]; TEXTURE="stone"
ANCHOR=(-99.07368110,34.33906850)
FOOTPRINTS=[{'gersId': '1b53bf3a-21e0-48de-b533-08b6fdc416c6', 'version': 4, 'outline': [[-99.0738165, 34.3390109], [-99.073543, 34.3390154], [-99.0735457, 34.3391261], [-99.0738192, 34.3391216], [-99.0738165, 34.3390109]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef59d768b9c458c0673e8cb5642b414062f6b2edb4c458c091eb4bdb642b4140bb1006f9b4c458c02a5cea7b682b414048742a74b9c458c000af2a56682b4140ef59d768b9c458c0673e8cb5642b4140",-99.07368110,34.33906850)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    # Stage 5 fix: intersecting gables separated (main gable + lower front
    # cross-gable over a projecting front bay, stone gable panel with letter
    # panel), porch on four thick stone columns under a sloped roof with
    # deck, limestone quoins, paired windows, return-cornice bands.
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.walls(-5.2,5.2,D2-1.6,D2+0.9,0,EAVE)                    # front cross bay
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=.45)  # main gable
    s.roof_gable(-5.2,5.2,-D2,D2+0.9,EAVE,TOTAL-.55,axis='v',over=.35)  # cross gable
    F1=((-W2,D2),(-5.2,D2)); F2=((5.2,D2),(W2,D2))
    CF=((-5.2,D2+0.9),(5.2,D2+0.9))
    for seg in (F1,F2):
        for t in (.3,.7): s.win(seg,t,1.1,.9,2.5)
    s.win(CF,.28,1.1,.9,2.5); s.win(CF,.72,1.1,.9,2.5)
    s.win(CF,.5,1.2,.15,2.6,'door')
    for t in (.2,.4,.6,.8): s.win(Lf,t,1.0,.9,2.5); s.win(Rt,t,1.0,.9,2.5)
    for t in (.3,.5,.7): s.win(Bk,t,1.0,.9,2.5)
    # stone gable-end panel + LANEY letter panel (lettering itself not modelled)
    s.box(-2.6,2.6,D2+0.82,D2+1.02,EAVE,TOTAL-.75,mat='wall')
    s.box(-1.7,1.7,D2+1.0,D2+1.14,4.35,5.05,mat='trim')
    s.band(-W2,W2,-D2,D2,EAVE-.32,EAVE,mat='trim',off=.1)     # return cornices
    for u,v in [(-W2,-D2),(-W2,D2),(W2,-D2),(W2,D2)]:         # limestone quoins
        for h in (0.35,1.25,2.15,3.0):
            s.box(u-.34,u+.34,v-.34,v+.34,h,h+.55,mat='trim')
    # front porch: deck, four stone columns, sloped roof
    s.box(-W2+1,W2-1,D2,D2+2.0,0,.32,mat='trim')
    s.roof_shed_v(-W2+1,W2-1,D2-0.2,D2+2.0,3.35,2.95,over=.08)
    for u in (-W2+1.6,-W2/2,W2/2,W2-1.6):
        s.column(u,D2+1.65,.32,2.98,.27,mat='wall')
        s.box(u-.36,u+.36,D2+1.3,D2+2.0,0,.5,mat='wall')
    s.chimney(W2-1.6,D2-1.2,3.4,7.0,1.1)                      # large NE chimney
    s.steps(CF,.5,w=2.2,top=.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
