#!/usr/bin/env python3
"""Arthyde Stone House (82002930), CR 27, McGrath.
Evidence: Early-1920s Arthyde Stone House: 1.5-storey bungaloid almost entirely fieldstone, elevated foundation, low-pitched gable roof/extended eaves/craftsman brackets/exposed rafter tails, shingled gable dormer south(front), hipped dormer north (later), basically square plan, stone gable enclosed porch east side of south facade, central rear projecting section, rectangular east bay, concrete watertable, irregular 2/1 windows. Photo viewed.
MATCH: chosen candidate idx0 score 25.5 dist 14.5m area 217.8m2 margin_vs_other 25.5 sources Microsoft ML Buildings name=None; footprint 19.0x12.2m at 90deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 19.0m at 90deg, v depth 12.2m, centre offset (2.28,-0.04).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002930"; NAME='Arthyde Stone House'; GERS="34dbc141-05ab-4a62-a9a9-06d304b4168d"
ANG=90; EAVE=4.2; TOTAL=7.6; W=19.0; D=12.2; CU=2.28; CV=-0.04
WALL=[0.52, 0.46, 0.38, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.7, 0.62, 0.5, 1]; TEXTURE="stone"
ANCHOR=(-93.08947200,46.35438733)
FOOTPRINTS=[{'gersId': '34dbc141-05ab-4a62-a9a9-06d304b4168d', 'version': 4, 'outline': [[-93.089473, 46.354322], [-93.089392, 46.354322], [-93.089392, 46.354494], [-93.089551, 46.354494], [-93.089551, 46.354346], [-93.089473, 46.354346], [-93.089473, 46.354322]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000038f6ecb94557c06d205d6c5a2d47408a213999b84557c06d205d6c5a2d47408a213999b84557c06a50340f602d4740be141e34bb4557c06a50340f602d4740be141e34bb4557c0f5bbb0355b2d47400038f6ecb94557c0f5bbb0355b2d47400038f6ecb94557c06d205d6c5a2d4740",-93.08947200,46.35438733)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+3,W2-2,-D2+1,D2-1,0,EAVE); s.roof_gable(-W2+3,W2-2,-D2+1,D2-1,EAVE,TOTAL,axis='u',over=0.65)  # u=north, front south=-u
    # Stage 2: openings/features
    for seg in (F,Bk):
        for t in (0.3,0.55,0.8): s.win(seg,t,1.0,1.3,3.4)
    s.win(Lf,0.35,1.15,0.9,3.2,'door'); s.win(Lf,0.72,1.1,1.3,3.4); s.win(Rt,0.5,1.0,1.3,3.4)
    # Stage 3: materials/refinement
    s.band(-W2+3,W2-2,-D2+1,D2-1,0.85,1.1,mat='trim',off=0.08)  # concrete watertable
    s.walls(-W2+0.6,-W2+3.2,-0.5,3.8,0,3.1); s.roof_gable(-W2+0.6,-W2+3.2,-0.5,3.8,3.1,4.5,axis='u',over=0.3)  # enclosed stone porch
    s.box(-1.5,2.5,-D2-0.4,-D2+1,0,3.5,mat='wall'); s.box(-1.7,2.7,-D2-0.6,-D2+1,3.5,3.85,mat='roof')  # east bay approx
    s.dormer(-W2+4.2,0,'S',4.35,w=1.7,h=1.35,depth=2.0)  # south dormer approx on slope
    s.brackets(((-W2+3,-D2+0.55),(W2-2,-D2+0.55)),4.05,n=9); s.brackets(((-W2+3,D2-0.55),(W2-2,D2-0.55)),4.05,n=9)
    s.chimney(2,0,6.2,8.5,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.6m from nomination form + photo proportion; Overture height 5.073972702026367 noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
