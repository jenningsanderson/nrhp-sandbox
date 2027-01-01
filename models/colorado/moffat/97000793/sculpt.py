#!/usr/bin/env python3
"""First National Bank Building (97000793), 502-506 Yampa Ave., Craig.
Evidence (text+photos): 1917 brick two-part commercial block 50x125ft faces east Yampa, tan brick south/east red north/west dark brown trim flat asphalt roof stepped parapet rowlock cap metal cornice stringcourses stone sills, second 1/1 windows, east/south storefronts modified awnings glass-block south five openings, east recessed central entry awning, south side+stair doors transoms, north/west segmental-arch windows. Photo 1 viewed east facade six upper windows stepped parapet storefront awnings.
MATCH: score90 point-in dist0; second candidate 1619m2 dist0.6 rejected merged neighboring block. Footprint 37.4x17.2m vs text 38.1x15.2m close.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=37.4m at 0.3deg, v=17.2m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97000793"; NAME='First National Bank Building'; GERS="e7fcc716-b371-446b-b525-ae25a712a20e"
ANG=0.3; EAVE=7.8; TOTAL=8.6; W=37.4; D=17.2
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.35, 0.24, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-107.5476631,40.51441516)
FOOTPRINTS=[
 {'gersId': 'e7fcc716-b371-446b-b525-ae25a712a20e', 'version': 2, 'outline': [[-107.5476885, 40.5144772], [-107.5478785, 40.514477], [-107.5478765, 40.514321], [-107.5474355, 40.514323], [-107.5474365, 40.5144776], [-107.5476885, 40.5144772]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000004df910540de35ac0d2448e63da4144409eebfb7010e35ac0a8c5e061da414440ce6f986810e35ac0b1524145d5414440d84ae82e09e35ac0514a0856d5414440c0081a3309e35ac02543e966da4144404df910540de35ac0d2448e63da414440",-107.5476631,40.51441516)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')
    #STAGE2
    for t in (0.14,0.3,0.46,0.62,0.78,0.92): s.win(Rt,t,1.05,4.7,6.9)
    s.win(Rt,0.3,2.6,0.7,3.4); s.win(Rt,0.72,2.6,0.7,3.4); s.win(Rt,0.52,1.4,0.15,3.3,'door')
    for t in (0.12,0.28,0.44,0.6,0.76,0.9):
        s.win(Bk,t,1.15,4.7,6.9); s.win(F,t,1.05,4.7,6.9,'arch')
    for t in (0.18,0.38,0.58,0.82): s.win(Bk,t,2.2,0.8,3.3)
    s.win(Bk,0.7,1.25,0.15,3.2,'door')
    #STAGE3
    s.band(-W2,W2,-D2,D2,7.35,7.85,mat='trim',off=0.16); s.band(-W2,W2,-D2,D2,3.9,4.25,mat='accent',off=0.1)
    s.box(W2-0.2,W2+0.35,-3,3,8.6,9.25,mat='wall'); s.box(8,15,-D2-0.35,-D2+0.2,8.6,9.25,mat='wall')
    s.box(W2,W2+1.1,-5.5,5.5,3.55,3.8,mat='accent'); s.box(-6,10,-D2-1.1,-D2,3.55,3.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8/total 8.6m two-story; Overture height 8.12m corroborates.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
