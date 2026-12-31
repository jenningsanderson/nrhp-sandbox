#!/usr/bin/env python3
"""Newington Railroad Depot (10000187), Bloody Point Rd., Newington.
Evidence: NPS nomination Section 7 + photos as noted. 1873 Newington Depot/Toll House: 2.5-story 5x2-bay side-gabled 32'6x20'5 plus 1-story 20x10'6 kitchen wing south end, brick foundation balloon frame clapboards cornerboards, steep asphalt gable boxed eaves no returns, 2 brick ridge chimneys corbelled caps, 2/2 sash plain enframements (boarded at nomination), west facade 2 entrances (main offcenter transom entablature, northern waiting-room), east rear entrance northern bay, wing doorways long elevations, 2 small elevated south wing windows, tall brick wing chimney pointed cap. Text+embedded photos (Photos PDF placeholder).
MATCH: Top 43ee84a6 score56.8 dist8.2m area83.4 name exact; main62+wing19.5=81.5m2 vs footprint83.4 - confident. Others >124m commercial rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -40deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10000187"; NAME='Newington Railroad Depot'; GERS="43ee84a6-3cc2-4e9c-9245-bf8220d778cc"
ANG=-40; EAVE=6.0; TOTAL=9.3
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.45, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-70.8211685125, 43.1173640625)
FOOTPRINTS=[
 {'gersId': '43ee84a6-3cc2-4e9c-9245-bf8220d778cc', 'version': 2, 'outline': [[-70.8211738, 43.1173956], [-70.8212308, 43.1174305], [-70.8212796, 43.117388], [-70.8211763, 43.1173248], [-70.821155, 43.1173433], [-70.8211085, 43.1173148], [-70.821081, 43.1173387], [-70.8211431, 43.1173768], [-70.8211738, 43.1173956]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000040d58d1c8eb451c0df58abd1068f4540f21da10b8fb451c0c6866ef6078f4540ceb74fd88fb451c0af78ea91068f454005300a278eb451c03f81c17f048f45409a7cb3cd8db451c0cef3f11a058f4540ed7daa0a8db451c01cabde2b048f45407d9752978cb451c00f875bf4048f454082f5c99b8db451c092a7f633068f454040d58d1c8eb451c0df58abd1068f4540",-70.8211685125,43.1173640625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.6,2.3,-3.8,2.4,0,6.0); s.roof_gable(-8.6,2.3,-3.8,2.4,6.0,9.3,axis='u',over=0.35)
    s.walls(2.3,7.2,-1.0,2.4,0,3.2); s.roof_gable(2.3,7.2,-1.0,2.4,3.2,5.1,axis='u',over=0.3)
    for v in (-3.8,2.4):
        for u in (-7.4,-5.2,-3.0,-0.8,1.3):
            s.win(((-8.6,v),(2.3,v)),(u+8.6)/10.9,0.9,1.3,3.5); s.win(((-8.6,v),(2.3,v)),(u+8.6)/10.9,0.9,4.2,5.8)
    s.win(((-8.6,-3.8),(2.3,-3.8)),0.62,1.1,0.15,2.8,'door')
    s.win(((-8.6,-3.8),(2.3,-3.8)),0.1,1.05,0.15,2.7,'door')
    s.win(((-8.6,2.4),(2.3,2.4)),0.1,1.05,0.15,2.7,'door')
    for t in (0.35,0.7):
        s.win(((7.2,-1.0),(7.2,2.4)),t,0.7,2.0,2.9)
    s.win(((2.3,-1.0),(7.2,-1.0)),0.5,1.0,0.15,2.5,'door')
    s.chimney(-5.6,-0.7,8.2,10.3,0.8,mat='accent'); s.chimney(-0.6,-0.7,8.2,10.3,0.8,mat='accent')
    s.chimney(5.6,0.7,4.4,6.6,0.75,mat='accent')
    s.band(-8.6,2.3,-3.8,2.4,0,0.6,mat='accent',off=0.07)
    s.steps(((-8.6,-3.8),(2.3,-3.8)),0.62,w=1.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0/total 9.3m steep 2.5-story gable from dims/photo form.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
