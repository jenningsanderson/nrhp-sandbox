#!/usr/bin/env python3
"""Armour and Jacobson Building (86001112), 426--430 Beale St., Kingman.
Evidence: 1921 two-story 20th-century commercial, concrete/stucco, flat built-up roof, flat parapet with projecting cornice front, pilasters rising to cornice (4 square cornice elements), original plate-glass display windows, 1/1 double-hung discrete+paired 2nd floor, 2 recessed entry bays west + doors east bay, wood-frame storefront clerestory over front. Form+photos read/viewed (historic photo shows long 2-story block).
MATCH: Top candidate b31730e5 is named W.A. Gruninger Building and point-in for 86001141, explicitly rejected. Chosen bd20d309 290.8m2 score38.2 dist1.8m (nearest defensible, adjacent east). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.5m at 84.1deg, v depth 14.2m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001112"; NAME="Armour and Jacobson Building"; GERS="bd20d309-1214-4397-b643-efbc9dc56d74"
ANG=84.1; EAVE=7.2; TOTAL=7.9; W=20.5; D=14.2
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-114.05174598,35.18933368)
FOOTPRINTS=[
 {'gersId': 'bd20d309-1214-4397-b643-efbc9dc56d74', 'version': 1, 'outline': [[-114.0517853, 35.1893922], [-114.0518293, 35.1893959], [-114.0518525, 35.1892112], [-114.0516975, 35.1891983], [-114.0516829, 35.1893149], [-114.0516743, 35.1893829], [-114.0517142, 35.1893863], [-114.0517318, 35.1893877], [-114.0517853, 35.1893922]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000787a4a7350835cc00a8fec003e9841405f1ed72b51835cc08d3ff61f3e984140d0ed258d51835cc0ba049612389841403df207034f835cc0ba7a5fa637984140cc50cbc54e835cc0a0127c783b984140cc22b9a14e835cc0f8f5e8b23d984140496f13494f835cc0bd676ecf3d984140724ae5924f835cc0e0e12cdb3d984140787a4a7350835cc00a8fec003e984140",-114.05174598,35.18933368)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.18,EAVE,mat='roof'); s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat='wall',off=0.06)  # flat roof + parapet
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.16,1.1,4.3,6.3,'rect')
    s.win(F,0.34,1.1,4.3,6.3,'rect')
    s.win(F,0.5,1.1,4.3,6.3,'rect')
    s.win(F,0.66,1.1,4.3,6.3,'rect')
    s.win(F,0.84,1.1,4.3,6.3,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.2,1.1,4.3,6.3,'rect')
    s.win(Lf,0.4,1.1,4.3,6.3,'rect')
    s.win(Lf,0.6,1.1,4.3,6.3,'rect')
    s.win(Lf,0.8,1.1,4.3,6.3,'rect')
    s.win(Rt,0.2,1.1,4.3,6.3,'rect')
    s.win(Rt,0.4,1.1,4.3,6.3,'rect')
    s.win(Rt,0.6,1.1,4.3,6.3,'rect')
    s.win(Rt,0.8,1.1,4.3,6.3,'rect')
    s.win(Bk,0.25,1.1,4.3,6.3,'rect')
    s.win(Bk,0.5,1.1,4.3,6.3,'rect')
    s.win(Bk,0.75,1.1,4.3,6.3,'rect')
    # Stage 3: materials/refinement + documented features
    s.band(-W2,W2,-D2,D2,7.2,7.9,mat='trim',off=0.1)  # parapet
    s.box(-W2,W2,D2,D2+0.45,6.85,7.2,mat='trim')  # projecting cornice front
    for i in range(6): s.box(-W2+i*W/5-0.22,-W2+i*W/5+0.22,D2,D2+0.22,0.4,6.85,mat='trim')  # pilasters
    for t in (0.2,0.42,0.72,0.9): s.win(F,t,2.6,0.6,3.2)  # plate-glass display
    s.win(F,0.58,1.5,0.3,3.2,'door'); s.box(-W2,W2,D2,D2+0.12,3.35,3.95,mat='accent')  # clerestory band
    # Stage 5 fix: grounded storefront, framed clerestory, recessed entries
    s.box(-W2,W2,D2,D2+0.18,0.25,0.65,mat='trim')  # storefront bulkhead
    for t in (0.2,0.42,0.72,0.9): s.win(F,t,2.7,0.65,3.25)  # plate glass to bulkhead
    for i in range(11): s.box(-W2+0.6+i*(W-1.2)/10-0.09,-W2+0.6+i*(W-1.2)/10+0.09,D2,D2+0.2,3.3,4.0,mat='trim')  # clerestory mullions
    s.box(-W2,W2,D2,D2+0.2,3.95,4.18,mat='trim'); s.box(-W2,W2,D2,D2+0.2,3.25,3.42,mat='trim')  # clerestory frame
    for u in (-5.6,5.9):  # recessed entry bays
        s.box(u-1.0,u+1.0,D2-0.75,D2+0.05,0.15,3.3,mat='accent'); s.win(F,0.5+u/W,1.35,0.2,3.1,'door')
    for t in (0.14,0.27,0.47,0.6,0.8,0.93): s.win(F,t,0.95,4.45,6.45)  # discrete+paired 1/1
    for i in range(4): s.box(-W2+1.2+i*(W-2.4)/3-0.4,-W2+1.2+i*(W-2.4)/3+0.4,D2,D2+0.3,6.85,7.55,mat='trim')  # square cornice elements
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 7.9m from nomination form stories + photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
