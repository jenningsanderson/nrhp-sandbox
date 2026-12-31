#!/usr/bin/env python3
"""Olustee Public Library and Park (06000116), S side 4th St. bet. C & D Sts., Olustee.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). 1936 WPA native-stone library 18x35ft in park centre, random ashlar beaded mortar, front-gabled asphalt roof, parapeted gables with concrete coping, stone buttresses, entry porch with slanted supports+stone wing walls, LIBRARY panel above door, metal 6/3 side and 4/2 front/rear hopper windows, concrete lug sills/keystones. Photos viewed (distant front).
MATCH: score 35.6 dist 4.4m area 50.2 margin 35.6; 5.9x8.7m close to 18x35ft (5.5x10.7) allowing porch; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 5.9m, v north depth 8.7m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000116"; NAME="Olustee Public Library and Park"; GERS="8b5147e6-134d-4dbf-813c-2cb8ea97aed7"
ANG=0; EAVE=3.4; TOTAL=5.0; W=5.9; D=8.7
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.4, 0.38, 0.34, 1]; TEXTURE="stone"
ANCHOR=(-99.42324884,34.54820650)
FOOTPRINTS=[
 {'gersId': '8b5147e6-134d-4dbf-813c-2cb8ea97aed7', 'version': 4, 'outline': [[-99.4232229, 34.5482378], [-99.4232872, 34.5482373], [-99.4232872, 34.5481606], [-99.423224, 34.548159], [-99.4232229, 34.5482378]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c59a801516db58c02bb7fea72c4641403034322317db58c042f9cca32c4641403034322317db58c056fa64202a46414078b81d1a16db58c00801f9122a464140c59a801516db58c02bb7fea72c464140",-99.42324884,34.54820650)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    #STAGE2
    s.win(F,0.5,1.1,0.15,2.5,'door'); s.win(F,0.18,0.8,1.2,2.5); s.win(F,0.82,0.8,1.2,2.5)
    for t in (.25,.5,.75): s.win(Lf,t,0.9,1.2,2.5); s.win(Rt,t,0.9,1.2,2.5)
    s.win(Bk,0.5,0.9,1.2,2.5)
    #STAGE3
    s.box(-1.5,1.5,-D2-1.4,-D2,2.65,2.9,mat='roof'); s.roof_gable(-1.5,1.5,-D2-1.4,-D2,2.9,3.5,axis='v',over=0.25)
    s.box(-1.7,-1.25,-D2-1.4,-D2,0,1.0,mat='wall'); s.box(1.25,1.7,-D2-1.4,-D2,0,1.0,mat='wall')
    s.box(-1.1,1.1,-D2-0.16,-D2,2.6,3.05,mat='trim')
    for u,v in ((-W2,-D2),(W2,-D2),(-W2,D2),(W2,D2)): s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,2.2,mat='wall')
    s.steps(F,0.5,w=1.8,top=0.25,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.0m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
