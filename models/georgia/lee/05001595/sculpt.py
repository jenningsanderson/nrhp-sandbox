#!/usr/bin/env python3
"""Leesburg High School (05001595), 100 Starkville Ave., Leesburg.
Evidence: c.1922 two-story red-brick Colonial/Georgian Revival main school (complex of 5 contributing; matched footprint is main block+rear auditorium), rectangular main block, auditorium perpendicular at rear, ornamental cast-concrete front portico/recessed entry with columns+pilasters, scalloped pediment at center bay, grouped wood-frame windows, flat/parapet roof in Photo 1, covered entry awning. Photos viewed (Photo 1).
MATCH: chosen GERS 5dc5ad73-0112-4a91-aced-1a7a49d0745c v2, score 90.0, dist 0.0m, area 1875.4m2. Margin 90.0 over next candidate; evidence ['point-in-footprint', 'dist 0.0m']; name=None.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=49.5m at 89.9deg, v=37.9m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: Auxiliary campus buildings not modelled (matched building only); roof form behind parapet inferred from Photo 1; front orientation assumed +v."""
import math, sys
from pathlib import Path
REF="05001595"; NAME="Leesburg High School"; GERS="5dc5ad73-0112-4a91-aced-1a7a49d0745c"
ANG=89.86; EAVE=7.6; TOTAL=8.4; W=49.50; D=37.88
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-84.16742714,31.73194000)
FOOTPRINTS=[{'gersId': '5dc5ad73-0112-4a91-aced-1a7a49d0745c', 'version': 2, 'outline': [[-84.167551, 31.732275], [-84.167553, 31.731829], [-84.167738, 31.73183], [-84.167738, 31.731654], [-84.167256, 31.731653], [-84.167255, 31.73182], [-84.167483, 31.73182], [-84.167483, 31.731866], [-84.167386, 31.731865], [-84.167386, 31.732002], [-84.167182, 31.732002], [-84.167182, 31.732134], [-84.167394, 31.732135], [-84.167393, 31.732275], [-84.167551, 31.732275]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000605ad427b90a55c0acadd85f76bb3f4030d63730b90a55c0af43352559bb3f40f9122a38bc0a55c04f3bfc3559bb3f40f9122a38bc0a55c0d2fc31ad4dbb3f40d3838252b40a55c032056b9c4dbb3f40ebc5504eb40a55c0088f368e58bb3f40b4e89d0ab80a55c0088f368e58bb3f40b4e89d0ab80a55c0e90df7915bbb3f40baf3c473b60a55c0481630815bbb3f40baf3c473b60a55c04a9baa7b64bb3f40b69e211cb30a55c04a9baa7b64bb3f40b69e211cb30a55c0274a42226dbb3f40fce25295b60a55c0c84109336dbb3f4014252191b60a55c0acadd85f76bb3f40605ad427b90a55c0acadd85f76bb3f40",-84.16742714,31.73194000)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2*0.1,D2,0,EAVE); s.walls(-W*0.20,W*0.20,-D2,D2*0.15,0,EAVE*0.92)
    # Stage 5 fix: flat parapet roofs per Photos 1-2 (no hip/gable)
    s.box(-W2,W2,-D2*0.1,D2,EAVE,EAVE+0.18,mat='roof'); s.band(-W2,W2,-D2*0.1,D2,EAVE,EAVE+0.55,mat='wall',off=0.05)
    s.box(-W*0.20,W*0.20,-D2,D2*0.15,EAVE*0.92,EAVE*0.92+0.18,mat='roof'); s.band(-W*0.20,W*0.20,-D2,D2*0.15,EAVE*0.92,EAVE*0.92+0.5,mat='wall',off=0.05)
    # Stage 2: openings/features
    for t in (0.08,0.20,0.32,0.68,0.80,0.92):
        s.win(F,t,2.6,1.2,3.2); s.win(F,t,2.6,4.6,6.6)
    s.win(F,0.5,2.2,0.2,3.4,'door'); s.win(F,0.5,2.4,4.6,6.6)
    Lm=((-W2,-D2*0.1),(-W2,D2)); Rm=((W2,D2),(W2,-D2*0.1))  # main-block side walls only
    for t in (0.2,0.5,0.8):
        s.win(Lm,t,1.4,1.2,3.2); s.win(Lm,t,1.4,4.6,6.6); s.win(Rm,t,1.4,1.2,3.2); s.win(Rm,t,1.4,4.6,6.6)
    La=((-W*0.20,-D2),(-W*0.20,D2*0.15)); Ra=((W*0.20,D2*0.15),(W*0.20,-D2))  # auditorium side walls
    for t in (0.3,0.65):
        s.win(La,t,1.4,1.4,4.2); s.win(Ra,t,1.4,1.4,4.2)
    # Stage 3: materials/refinement
    s.box(-4.2,4.2,D2,D2+2.6,3.55,3.8,mat='trim')
    for u in (-3.8,-1.3,1.3,3.8): s.column(u,D2+2.3,0,3.55,0.16)
    s.box(-1.6,1.6,D2-0.1,D2+0.25,EAVE,TOTAL+0.55,mat='trim'); s.win(F,0.5,0.9,EAVE+0.25,TOTAL+0.3,'disc')
    s.band(-W2,W2,-D2*0.1,D2,EAVE-0.35,EAVE,mat='trim',off=0.08); s.steps(F,0.5,w=3.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from stories + nomination/photo proportion; Overture height 5.457082271575928 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
