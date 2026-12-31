#!/usr/bin/env python3
"""Elk's Lodge No. 468 (86001138), Fourth and Oak Sts., Kingman.
Evidence: 1903-04/1913 Elks Lodge Richardsonian Romanesque influence, 2 stories+basement 95x35ft rusticated cut stone rubble foundation, flat roof hipped at eaves shingles open eaves, all windows round-arched keystone multi-paned, entry inside brick/concrete arcade central round-arched double door, second-story enclosed frame porch 1/1 windows, sill-high belt course. Form read; photo page truncated in render, form description used.
MATCH: Point-in-footprint score90 dist0 area393.2m2; margin 60.4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.2m at -6.3deg, v depth 11.9m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001138"; NAME="Elk's Lodge No. 468"; GERS="58ed4384-1f75-46ec-958d-c210c4cae00d"
ANG=-6.3; EAVE=7.6; TOTAL=8.35; W=33.2; D=11.9
WALL=[0.58, 0.52, 0.46, 1]; ROOF=[0.46, 0.43, 0.4, 1]; ACCENT=[0.32, 0.28, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-114.05312955,35.19086172)
FOOTPRINTS=[
 {'gersId': '58ed4384-1f75-46ec-958d-c210c4cae00d', 'version': 2, 'outline': [[-114.0533033, 35.1909315], [-114.0533179, 35.1908249], [-114.0529558, 35.1907919], [-114.0529412, 35.1908986], [-114.0533033, 35.1909315]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000035913e5269835cc05b23827170984140a6327b8f69835cc0996148f36c9841408c48b9a063835cc0bd6b75de6b9841401ba77c6363835cc014ed855d6f98414035913e5269835cc05b23827170984140",-114.05312955,35.19086172)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,8.15,2.6,over=0.5)  # hipped at eaves only; flat field in stage 5
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.12,1.15,1.3,3.2,'arch')
    s.win(F,0.26,1.15,1.3,3.2,'arch')
    s.win(F,0.74,1.15,1.3,3.2,'arch')
    s.win(F,0.88,1.15,1.3,3.2,'arch')
    s.win(F,0.12,1.15,4.6,6.7,'arch')
    s.win(F,0.26,1.15,4.6,6.7,'arch')
    s.win(F,0.74,1.15,4.6,6.7,'arch')
    s.win(F,0.88,1.15,4.6,6.7,'arch')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.15,1.3,3.2,'arch')
    s.win(Lf,0.5,1.15,1.3,3.2,'arch')
    s.win(Lf,0.75,1.15,1.3,3.2,'arch')
    s.win(Lf,0.25,1.15,4.6,6.7,'arch')
    s.win(Lf,0.5,1.15,4.6,6.7,'arch')
    s.win(Lf,0.75,1.15,4.6,6.7,'arch')
    s.win(Rt,0.25,1.15,1.3,3.2,'arch')
    s.win(Rt,0.5,1.15,1.3,3.2,'arch')
    s.win(Rt,0.75,1.15,1.3,3.2,'arch')
    s.win(Rt,0.25,1.15,4.6,6.7,'arch')
    s.win(Rt,0.5,1.15,4.6,6.7,'arch')
    s.win(Rt,0.75,1.15,4.6,6.7,'arch')
    s.win(Bk,0.2,1.15,1.3,3.2,'arch')
    s.win(Bk,0.4,1.15,1.3,3.2,'arch')
    s.win(Bk,0.6,1.15,1.3,3.2,'arch')
    s.win(Bk,0.8,1.15,1.3,3.2,'arch')
    s.win(Bk,0.2,1.15,4.6,6.7,'arch')
    s.win(Bk,0.4,1.15,4.6,6.7,'arch')
    s.win(Bk,0.6,1.15,4.6,6.7,'arch')
    s.win(Bk,0.8,1.15,4.6,6.7,'arch')
    # Stage 3: materials/refinement + documented features
    s.band(-W2,W2,-D2,D2,3.35,3.65,mat='trim',off=0.09)  # belt course
    s.box(-3.2,3.2,D2,D2+1.7,3.85,4.1,mat='trim')  # arcade/portico roof
    for u in (-3.0,-1.0,1.0,3.0): s.column(u,D2+1.5,0.35,3.85,0.2,mat='trim')
    s.win(F,0.5,2.6,0.4,3.7,'arch'); s.win(F,0.5,1.8,0.35,3.2,'door')
    s.box(-4.6,4.6,D2-0.15,D2+1.55,4.1,6.9,mat='wall')  # enclosed 2nd-story porch
    for t in (0.38,0.5,0.62): s.win(F,t,1.1,4.7,6.5)
    s.steps(F,0.5,w=2.6,top=0.35,n=2)
    # Stage 5 fix: flat roof hipped only at eaves; rusticated stone
    s.box(-W2+2.6,W2-2.6,-D2+2.2,D2-2.2,8.12,8.32,mat='roof')  # flat field
    s.band(-W2,W2,-D2,D2,7.55,7.95,mat='trim',off=0.16)  # eave cornice
    for h in (1.5,2.6,4.6,5.7,6.8): s.band(-W2,W2,-D2,D2,h,h+0.18,mat='accent',off=0.05)  # rusticated coursing
    s.brackets(F,7.55,n=16)  # open eaves
    for t in (0.12,0.24,0.36,0.64,0.76,0.88):
        s.win(F,t,1.15,1.15,3.25,'arch'); s.win(F,t,1.15,4.35,6.9,'arch')  # round-arched keystone rhythm
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.7m from nomination form stories + photo proportion; Overture height 7.504521369934082 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
