#!/usr/bin/env python3
"""Florissant School (90001503), 2009 Co. Rd. 31, Florissant.
Evidence (text+photos): 1887 one-story gabled frame L-plan school one room 36'6x34'5 rock/mortar foundation red brick chimney pine/fir siding wood shingles, original bell two-story bell tower near entry pyramidal roof spire, original double-hung arched pediment molding windows, 1889 east addition room 13x26ft+stage similar materials, small gable coal building north contributing not modelled. Photo 1 viewed white L school steep gables bell tower spire chimney arched windows.
MATCH: score5.5 dist34.5m nearest, footprint 306m2 18.5x16.4m vs L-plan school+addition envelope plausible; assumptive nearest beyond rule flagged identity held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=18.5m at 180deg, v=16.4m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001503"; NAME='Florissant School'; GERS="cf2d12ff-bbfb-4f54-9e38-1c1bd8507e64"
ANG=180; EAVE=3.6; TOTAL=6.4; W=18.5; D=16.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.7, 0.35, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-105.29576069999999,38.94851985)
FOOTPRINTS=[
 {'gersId': 'cf2d12ff-bbfb-4f54-9e38-1c1bd8507e64', 'version': 2, 'outline': [[-105.2956536, 38.9485942], [-105.2958678, 38.9485942], [-105.2958678, 38.9484455], [-105.2956536, 38.9484455], [-105.2956536, 38.9485942]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000075bc13fdeb525ac07016e5886b794340203c7f7fef525ac07016e5886b794340203c7f7fef525ac0e94482a96679434075bc13fdeb525ac0e94482a96679434075bc13fdeb525ac07016e5886b794340",-105.29576069999999,38.94851985)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+1,W2-5,-D2+1,D2-1,0,EAVE)
    s.roof_gable(-W2+1,W2-5,-D2+1,D2-1,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(W2-5,W2,-D2+3,D2-1,0,3.3,mat='wall'); s.roof_gable(W2-5,W2,-D2+3,D2-1,3.3,5.7,axis='u',over=0.4)
    #STAGE2
    for t in (0.25,0.55,0.85): s.win(((-W2+1,D2-1),(W2-5,D2-1)),t,0.95,1.1,2.9,'arch')
    for t in (0.3,0.7): s.win(Bk,t,0.95,1.1,2.9,'arch'); s.win(F,t,0.95,1.1,2.9,'arch')
    s.win(((-W2+1,D2-1),(W2-5,D2-1)),0.08,1.05,0.2,2.7,'door')
    #STAGE3
    s.box(-W2+0.7,-W2+2.5,D2-2.2,D2-0.4,0,6.8,mat='wall')
    s.win(((-W2+0.7,D2-0.4),(-W2+2.5,D2-0.4)),0.5,0.8,4.8,6.2,'arch')
    s.pyramid(-W2+1.6,D2-1.3,1.25,1.25,6.8,8.6,mat='roof'); s.cyl(-W2+1.6,D2-1.3,0.05,8.6,9.5,mat='trim',seg=6)
    s.chimney(1.5,0,5.6,7.6,0.75,mat='accent')
    s.steps(((-W2+1,D2-1),(W2-5,D2-1)),0.08,w=1.5,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/total 6.4m, tower 8.6m+spire photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
