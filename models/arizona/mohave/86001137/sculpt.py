#!/usr/bin/env python3
"""Desert Power & Water Co., Electric Power Plant (86001137), Bounded by AT & SF RR tracks, Spillway Ln., Park and First Sts., Kingman.
Evidence: 1907-08 Desert Power & Water electric power plant, 1 story cast-in-place concrete, steep gable iron-truss corrugated-metal roof open metal-covered gable ends, double-hung 1/1+4/4 segmental-arch windows long+short, double entry south, stepped-back concrete ornament. Now Arizona Route 66 Museum reuse. Form+photo read/viewed.
MATCH: Point-in-footprint score90 dist0 area1249.6m2 named museum reuse; margin 67. Visitor Center candidate rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 35.8m at -12.9deg, v depth 35.4m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001137"; NAME="Desert Power & Water Co., Electric Power Plant"; GERS="549385c3-447d-461f-8fed-f66c4af4905e"
ANG=-12.9; EAVE=7.8; TOTAL=12.4; W=35.8; D=35.4
WALL=[0.72, 0.68, 0.62, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.3, 0.27, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-114.05894130,35.18910328)
FOOTPRINTS=[
 {'gersId': '549385c3-447d-461f-8fed-f66c4af4905e', 'version': 2, 'outline': [[-114.058793, 35.1890649], [-114.0587454, 35.1892314], [-114.0591222, 35.1893048], [-114.0592146, 35.1889938], [-114.0588313, 35.1889215], [-114.058793, 35.1890649]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000f50eb743c3835cc0272955473398414097f2107cc2835cc02a3009bc38984140eddd7aa8c8835cc0e87cc2233b984140879c082cca835cc0c912e7f230984140cb5e5be4c3835cc0710168942e984140f50eb743c3835cc02729554733984140",-114.05894130,35.18910328)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,9.0),(W2,9.0)); Bk=((W2,-9.0),(-W2,-9.0)); Lf=((-W2,-9.0),(-W2,9.0)); Rt=((W2,9.0),(W2,-9.0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-9.0,9.0,0,EAVE)  # long hall; remainder is later additions
    s.roof_gable(-W2,W2,-9.0,9.0,EAVE,TOTAL,axis='u',over=0.45)  # steep iron-truss gable
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.12,1.5,1.6,5.2,'arch')
    s.win(F,0.28,1.5,1.6,5.2,'arch')
    s.win(F,0.44,1.5,1.6,5.2,'arch')
    s.win(F,0.6,1.5,1.6,5.2,'arch')
    s.win(F,0.76,1.5,1.6,5.2,'arch')
    s.win(F,0.9,1.5,1.6,5.2,'arch')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.5,1.6,5.2,'arch')
    s.win(Lf,0.5,1.5,1.6,5.2,'arch')
    s.win(Lf,0.75,1.5,1.6,5.2,'arch')
    s.win(Rt,0.25,1.5,1.6,5.2,'arch')
    s.win(Rt,0.5,1.5,1.6,5.2,'arch')
    s.win(Rt,0.75,1.5,1.6,5.2,'arch')
    s.win(Bk,0.25,1.5,1.6,5.2,'arch')
    s.win(Bk,0.5,1.5,1.6,5.2,'arch')
    s.win(Bk,0.75,1.5,1.6,5.2,'arch')
    # Stage 3: materials/refinement + documented features
    s.win(F,0.5,2.4,0.3,3.6,'door')  # double entry south
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.6,2.2,6.4,'arch')
    s.band(-W2,W2,-9.0,9.0,7.35,7.8,mat='trim',off=0.1)
    for sx in (-1,1): s.win(Lf if sx<0 else Rt,0.5,1.8,5.6,8.6,'arch')  # gable-end arch windows
    # Stage 5 fix: long steep-gable hall within merged square; museum additions low
    for sx in (-1,1):  # stepped concrete ornament / open metal gable ends
        for i,hh in enumerate((8.6,9.7,10.8)):
            s.box(sx*W2-0.35,sx*W2+0.35,-3.6+i*1.1,3.6-i*1.1,EAVE,hh,mat='trim')
        s.win(Lf if sx<0 else Rt,0.5,2.0,5.4,8.8,'arch')
    for seg in (F,Bk):
        for i in range(7): s.win(seg,0.1+i*0.133,1.55,2.0,6.6,'arch')  # segmental-arch hall windows
    for v in (-13.5,13.5):
        s.walls(-W2+2,W2-2,v-4.2,v+4.2,0,4.4,mat='wall')  # later museum additions, low
        s.box(-W2+2,W2-2,v-4.2,v+4.2,4.4,4.65,mat='roof')
    s.win(F,0.5,2.7,0.25,3.8,'door')  # double entry south (hall wall)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 11.4m from nomination form stories + photo proportion; Overture height 7.966818332672119 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
