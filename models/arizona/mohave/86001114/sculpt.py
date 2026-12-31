#!/usr/bin/env python3
"""AT & T Building (86001114), Pine and Third Sts., Kingman.
Evidence: 1930s Spanish Colonial Revival AT&T office, 2 stories 50x80ft, concrete, gable Spanish-tile roof flush eaves, multi-light discrete windows, offset single door with 4 small 4-lite windows in top, medallion over door, lights flanking, Deco detailing entry/over windows, ornament between front windows. Form+photo read/viewed.
MATCH: Named 'AT&T' candidate 329m2 dist14.4m score25.6: exact name convergence (score below 34 but identity defensible), identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.3m at 82.8deg, v depth 13.0m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001114"; NAME="AT & T Building"; GERS="a621a70f-775f-4a1e-8412-048f8e34f271"
ANG=82.8; EAVE=6.8; TOTAL=8.8; W=25.3; D=13.0
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.62, 0.36, 0.26, 1]; ACCENT=[0.4, 0.3, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-114.05446582,35.19277762)
FOOTPRINTS=[
 {'gersId': 'a621a70f-775f-4a1e-8412-048f8e34f271', 'version': 2, 'outline': [[-114.0543775, 35.192884], [-114.0545193, 35.1928985], [-114.0545541, 35.1926713], [-114.0544124, 35.1926567], [-114.0543775, 35.192884]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d908c4eb7a835cc0f9f5436cb09841400da0843e7d835cc04679e6e5b098414037d77ad07d835cc05c300274a9984140cd9f257e7b835cc07aed88f9a8984140d908c4eb7a835cc0f9f5436cb0984140",-114.05446582,35.19277762)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.15,1.0,1.2,3.0,'rect')
    s.win(F,0.32,1.0,1.2,3.0,'rect')
    s.win(F,0.68,1.0,1.2,3.0,'rect')
    s.win(F,0.85,1.0,1.2,3.0,'rect')
    s.win(F,0.15,1.0,4.2,6.0,'rect')
    s.win(F,0.32,1.0,4.2,6.0,'rect')
    s.win(F,0.68,1.0,4.2,6.0,'rect')
    s.win(F,0.85,1.0,4.2,6.0,'rect')
    s.win(F,0.42,1.15,0.25,2.45,'door')
    s.win(Lf,0.2,1.0,1.2,3.0,'rect')
    s.win(Lf,0.4,1.0,1.2,3.0,'rect')
    s.win(Lf,0.6,1.0,1.2,3.0,'rect')
    s.win(Lf,0.8,1.0,1.2,3.0,'rect')
    s.win(Lf,0.2,1.0,4.2,6.0,'rect')
    s.win(Lf,0.4,1.0,4.2,6.0,'rect')
    s.win(Lf,0.6,1.0,4.2,6.0,'rect')
    s.win(Lf,0.8,1.0,4.2,6.0,'rect')
    s.win(Rt,0.2,1.0,1.2,3.0,'rect')
    s.win(Rt,0.4,1.0,1.2,3.0,'rect')
    s.win(Rt,0.6,1.0,1.2,3.0,'rect')
    s.win(Rt,0.8,1.0,1.2,3.0,'rect')
    s.win(Rt,0.2,1.0,4.2,6.0,'rect')
    s.win(Rt,0.4,1.0,4.2,6.0,'rect')
    s.win(Rt,0.6,1.0,4.2,6.0,'rect')
    s.win(Rt,0.8,1.0,4.2,6.0,'rect')
    s.win(Bk,0.25,1.0,1.2,3.0,'rect')
    s.win(Bk,0.5,1.0,1.2,3.0,'rect')
    s.win(Bk,0.75,1.0,1.2,3.0,'rect')
    s.win(Bk,0.25,1.0,4.2,6.0,'rect')
    s.win(Bk,0.5,1.0,4.2,6.0,'rect')
    s.win(Bk,0.75,1.0,4.2,6.0,'rect')
    # Stage 3: materials/refinement + documented features
    s.band(-W2,W2,-D2,D2,6.45,6.8,mat='trim',off=0.09)
    s.win(F,0.42,0.8,3.25,3.85,'disc')  # medallion over door
    for u in (-W2+2.2,0,W2-2.2): s.box(u-0.35,u+0.35,D2,D2+0.16,3.9,6.3,mat='trim')  # ornament panels between windows
    s.steps(F,0.42,w=1.9,top=0.3,n=2)
    # Stage 5 fix: offset Deco entry/medallion/ornament at readable scale
    u=-W2+0.42*W
    for sx in (-1,1): s.box(u+sx*1.05-0.3,u+sx*1.05+0.3,D2,D2+0.42,0,4.9,mat='trim')  # entry pilasters
    s.box(u-1.45,u+1.45,D2,D2+0.45,4.55,5.0,mat='trim')  # Deco lintel
    s.box(u-1.15,u+1.15,D2,D2+0.4,5.0,5.35,mat='accent')  # stepped Deco crest
    s.win(F,0.42,1.35,0.15,3.35,'door'); s.win(F,0.42,1.15,3.55,4.45)  # door + 4-lite top lights
    s.win(F,0.42,1.25,5.55,6.8,'disc')  # medallion, enlarged
    for sx in (-1,1): s.box(u+sx*1.75-0.18,u+sx*1.75+0.18,D2,D2+0.3,2.2,3.5,mat='accent')  # flanking lights
    for uu in (-W2+2.2,0,W2-2.2): s.box(uu-0.5,uu+0.5,D2,D2+0.24,3.9,6.45,mat='accent')  # ornament between windows, enlarged
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.8m from nomination form stories + photo proportion; Overture height 4.2897868156433105 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
