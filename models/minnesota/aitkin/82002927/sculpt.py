#!/usr/bin/env python3
"""Potter/Casey Company Building (82002927), E. Minnesota Ave. between 1st and 2nd Sts., NW, Aitkin.
Evidence: 1902 Potter/Casey (Washington Block): 2-storey light brick/metal trim, flat roof/parapet, street (west) facade 2nd-level rectangular double-hung windows flanked by polygonal bay windows at either end, arched openings N/S, metal cornice/block modillions, triangular parapet projections at facade ends, metal belt course, engaged brick pilasters separating three storerooms (storefront infill altered). Photo viewed (AUTO PARTS storefronts).
MATCH: chosen candidate idx0 score 39.8 dist 0.2m area 704.3m2 margin_vs_other 8.5 sources OpenStreetMap name=None; footprint 30.9x22.8m at 0deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 30.9m at 0deg, v depth 22.8m, centre offset (1.6,3.77).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002927"; NAME='Potter/Casey Company Building'; GERS="ec58ec2c-95ab-4335-a415-e295470e27b0"
ANG=0; EAVE=8.2; TOTAL=9.4; W=30.9; D=22.8; CU=1.6; CV=3.77
WALL=[0.72, 0.6, 0.46, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.45, 0.48, 0.45, 1]; TEXTURE="brick"
ANCHOR=(-93.70630503,46.53283718)
FOOTPRINTS=[{'gersId': 'ec58ec2c-95ab-4335-a415-e295470e27b0', 'version': 1, 'outline': [[-93.7060832, 46.5329745], [-93.7064862, 46.5329735], [-93.7064851, 46.5327681], [-93.706419, 46.5327683], [-93.7062746, 46.5327691], [-93.7060821, 46.5327696], [-93.7060832, 46.5329745]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000052109777306d57c00d8d278238444740d204e511376d57c03c11c479384447401fe7470d376d57c010edbebe31444740799109f8356d57c03a6c6cc031444740b63f619a336d57c0e16822c731444740a0f2f972306d57c0c92654cb3144474052109777306d57c00d8d278238444740",-93.70630503,46.53283718)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2,W2,-D2,D2,EAVE,TOTAL-0.4,mat='roof')
    # Stage 2: openings/features
    for t in (0.22,0.38,0.54,0.70): s.win(Lf,t,1.25,4.9,7.5)
    for t in (0.18,0.5,0.82): s.win(Lf,t,4.6,0.25,3.9)  # three storefronts
    for seg in (F,Bk):
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.2,4.9,7.5,'arch'); s.win(seg,t,1.2,1.2,3.6,'arch')
    # Stage 3: materials/refinement
    for v in (-D2+2.2,D2-2.2):  # polygonal bays simplified
        s.prism([(-W2,v-1.5),(-W2-1.0,v-0.8),(-W2-1.0,v+0.8),(-W2,v+1.5)],4.4,7.9,mat='wall',cap='roof')
        s.win(((-W2-1.0,v-0.8),(-W2-1.0,v+0.8)),0.5,1.1,5.0,7.4)
        s.pyramid(-W2+0.4,v,0.9,1.5,EAVE,10.3,mat='wall')  # triangular parapet projection
    s.band(-W2,W2,-D2,D2,4.15,4.5,mat='accent',off=0.1); s.band(-W2,W2,-D2,D2,7.85,8.2,mat='accent',off=0.14)
    for v in (-D2+0.4,-3.8,3.8,D2-0.4): s.box(-W2-0.18,-W2+0.18,v-0.35,v+0.35,0,4.15,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.4m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
