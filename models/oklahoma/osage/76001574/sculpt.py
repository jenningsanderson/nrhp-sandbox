#!/usr/bin/env python3
"""City Hall (76001574), Main and Grandview Ave., Pawhuska.
Evidence read/viewed: Section 7 + photo: 1894 former Osage Council House, 38x52ft two-story-with-basement hand-cut stone, 60ft to top of bell tower, bell tower with open arched belfry + pyramidal cap centered, hipped roof, tall narrow windows, arched entry, two stone chimneys in photo, exterior virtually unchanged.
MATCH: score 43.2 dist 13.5m area 210.9m2 name 'Pawhuska City Hall' name-sim 0.67, extents 15.9x13.3m vs nomination 11.6x15.8m; rejected nearer 37.5m2 fragment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.9m at -96.4deg, v depth 13.3m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="76001574"; NAME='City Hall'; GERS="11ed9456-df9e-4de6-9fc2-ccdf1ca47fc7"
ANG=-96.4; EAVE=7.6; TOTAL=10.6; W=15.9; D=13.3
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.34100526,36.66331514)
FOOTPRINTS=[
 {'gersId': '11ed9456-df9e-4de6-9fc2-ccdf1ca47fc7', 'version': 2, 'outline': [[-96.3409383, 36.6633671], [-96.3410859, 36.6633802], [-96.3411057, 36.6632372], [-96.3409581, 36.6632241], [-96.3409383, 36.6633671]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000c1de0eed11558c006df8f36e95442401c68f459d41558c02fe873a4e9544240ab7e00add41558c0ccbee1f4e45442409a33ec41d21558c0a3b5fd86e45442400c1de0eed11558c006df8f36e9544240",-96.34100526,36.66331514)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=5.7,over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.2, 0.4, 0.6, 0.8): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,3.05,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(F,t,1.05,4.75,6.85,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,4.75,6.85,'rect'); s.win(Rt,t,0.95,4.75,6.85,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,4.75,6.85,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-1.5,1.5,-1.5,1.5,9.2,13.6,mat='wall')  # bell tower shaft
    for u in (-1.3,1.3):
            for v in (-1.3,1.3): s.column(u,v,13.6,15.9,0.16)  # open belfry posts
    s.pyramid(0,0,2.0,2.0,15.9,18.3)  # belfry pyramidal cap, total 60ft
    s.chimney(-W2+1.5,2,8.6,11.0,0.9); s.chimney(W2-1.5,-2,8.6,11.0,0.9)
    s.win(F,0.5,1.5,0.3,3.2,'arch'); s.steps(F,0.5,w=2.6,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.6m from nomination stories/dimensions + photo proportion; Overture height 6.092300891876221 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
