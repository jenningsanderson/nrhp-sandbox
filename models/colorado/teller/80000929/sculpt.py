#!/usr/bin/env python3
"""Victor Hotel (80000929), 4th St. and Victor Ave., Victor.
Evidence (text+photos): Four-story load-bearing brick hotel basement, west main facade five bays south three bays single/paired windows, flat roof four chimneys east/north walls, tan hard-burned brick west/south sand brick north/east stretcher bond arched entrances/windows rounded sills, SW recessed corner entrance brick arches, roof extends 3ft boxed cornice frieze brackets, first large square windows second/third paired 1/1 rectangular fourth paired broken-arch. Photo 1 viewed corner hotel sign, arched top floor, bracket cornice.
MATCH: score90 point-in dist0 margin57.9; footprint 22.8x15.3m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=22.8m at -100.4deg, v=15.3m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000929"; NAME='Victor Hotel'; GERS="edc4a57a-a916-4746-b086-8ded0fa6afac"
ANG=-100.4; EAVE=13.6; TOTAL=14.6; W=22.8; D=15.3
WALL=[0.68, 0.55, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.45, 0.32, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-105.1411228,38.710454325)
FOOTPRINTS=[
 {'gersId': 'edc4a57a-a916-4746-b086-8ded0fa6afac', 'version': 1, 'outline': [[-105.141186, 38.7105683], [-105.1412333, 38.7103651], [-105.1410596, 38.7103405], [-105.1410123, 38.7105434], [-105.141186, 38.7105683]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cc29013109495ac08309ede6f35a4340cb2665f709495ac0215c5c3eed5a43405c32d81e07495ac01c430070ec5a43405c35745806495ac0bfb10c16f35a4340cc29013109495ac08309ede6f35a4340",-105.1411228,38.710454325)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.5,W2+0.5,-D2-0.5,D2+0.5,EAVE,TOTAL,mat='roof')
    #STAGE2
    for t in (0.12,0.31,0.5,0.69,0.88):
        s.win(Bk,t,1.7,0.6,3.4)
        for h in (4.6,7.9): s.win(Bk,t,1.25,h,h+2.1)
        s.win(Bk,t,1.35,11.0,13.2,'arch')
    for t in (0.2,0.5,0.8):
        s.win(Rt,t,1.6,0.6,3.4)
        for h in (4.6,7.9): s.win(Rt,t,1.2,h,h+2.1)
        s.win(Rt,t,1.3,11.0,13.2,'arch')
    s.win(Bk,0.92,1.4,0.15,3.2,'door')
    #STAGE3
    s.band(-W2,W2,-D2,D2,12.95,13.65,mat='trim',off=0.22); s.brackets(Bk,13.0,n=18); s.brackets(Rt,13.0,n=12)
    for u,v in ((-W2+1,D2-0.8),(W2-1,D2-0.8),(-W2+1,-D2+0.8),(W2-1,-D2+0.8)): s.chimney(u,v,13.8,15.4,0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.6/total 14.6m four stories photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
