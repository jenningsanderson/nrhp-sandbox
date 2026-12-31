#!/usr/bin/env python3
"""Heating Plant (88001555), 10th St. NE of Bowden Hall, WNMU, Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1909 painted brick California Mission Revival heating plant/manual arts, two-story + basement square plan 30x50ft boundary, hipped metal round Spanish tile roof, four hipped dormers wood-shingle louvered fronts, 4/4 tandem double-hung arched transoms concrete sills segmental arches, single four-panel door. Photo north facade viewed: arched openings, two front dormers.
MATCH: Top candidate is named Hunter Hall (wrong building) rejected; chosen unnamed 101m2 footprint 12m away fits square heating plant scale - provisional reassignment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11m at 0deg, v depth 10m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001555"; NAME='Heating Plant'; GERS="2b66fde7-94a5-4e7a-a327-36b5b722344a"
ANG=0; EAVE=4.9; TOTAL=6.85; W=13; D=10; CU=0; CV=0
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.4, 0.28, 0.22, 1]; ACCENT=[0.45, 0.32, 0.26, 1]; TEXTURE='brick'
ANCHOR=(-108.28177926, 32.77570336)
FOOTPRINTS=[
 {'gersId': '2b66fde7-94a5-4e7a-a327-36b5b722344a', 'version': 4, 'outline': [[-108.2817311, 32.7757355], [-108.2818461, 32.7757406], [-108.2818515, 32.7756551], [-108.2817365, 32.7756501], [-108.2817311, 32.7757355]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000000831e1e107125bc0516c054d4b634040548039c409125bc0f796cd774b63404007b5dfda09125bc0e1bc93aa48634040ba6587f807125bc0cf51a280486340400831e1e107125bc0516c054d4b634040',-108.28177926,32.77570336)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: ONE row of tall arched tandem windows/door under broad
    # hipped tile roof with prominent dormers -- not two stacked rows.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.55,U1+0.55,V0-0.55,V1+0.55,EAVE-0.28,EAVE+0.02,mat='roof')  # broad eave
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.0,over=0.55)
    for tt in (0.15,0.37,0.59): s.win(F,tt,1.5,0.65,4.25,'arch')  # three tall arched tandem windows (photo)
    s.win(F,0.83,1.7,0.1,4.25,'arch'); s.win(F,0.83,1.45,0.12,3.3,'door')  # arched entrance, offset
    for seg in (Lf,Rt,Bk):
        for tt in (0.25,0.75): s.win(seg,tt,1.45,0.65,4.25,'arch')
    # Stage 6: SMALL hipped dormers with louvered fronts, sunk into the
    # lowered hip roof (were oversized gabled houses above the ridge).
    for u in (-3.4,3.4):
        for vsgn in (1,-1):
            v0,v1=(D2-1.55,D2-0.35) if vsgn>0 else (-D2+0.35,-D2+1.55)
            s.walls(u-0.55,u+0.55,v0,v1,5.05,6.0)
            s.pyramid(u,(v0+v1)/2,0.72,0.78,6.0,6.5)  # hipped dormer cap
            s.win(((u-0.55,v1 if vsgn>0 else v0),(u+0.55,v1 if vsgn>0 else v0)),0.5,0.72,5.2,5.9,'rect',mat='trim')  # louvered front
    s.band(-W2,W2,-D2,D2,0.5,0.72,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.2m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
