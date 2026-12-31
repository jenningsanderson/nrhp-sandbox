#!/usr/bin/env python3
"""Baker, W. C., House (05001417), 301 E. Commerce, Altus.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). c.1917 two-story stuccoed Airplane Bungalow Craftsman: low-pitched front gables surmounted by second-story monitor room with low gabled roof, wide overhangs, exposed rafters/beams, offset east gable, offset west porch 10x20ft with stucco piers+battered columns, ribbon/banded windows, 44 windows, grand front porch south. Photos viewed.
MATCH: score 38.7 dist 1.3m area 276.9 margin 5.8 over west neighbour - assumptive, identity_held; footprint includes porch/outbuilding spread. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 15.4m, v north depth 22.8m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001417"; NAME="Baker, W. C., House"; GERS="8790293d-a464-4728-8a1a-0e49b93875a5"
ANG=0; EAVE=3.6; TOTAL=7.8; W=15.4; D=22.8
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-99.33076333,34.63922518)
FOOTPRINTS=[
 {'gersId': '8790293d-a464-4728-8a1a-0e49b93875a5', 'version': 4, 'outline': [[-99.3306792, 34.6393326], [-99.3307828, 34.6393341], [-99.3307834, 34.6393051], [-99.3308137, 34.6393056], [-99.3308148, 34.6392526], [-99.3308072, 34.6392525], [-99.3308082, 34.6392036], [-99.3308456, 34.6392041], [-99.330847, 34.6391374], [-99.3307579, 34.6391362], [-99.330758, 34.6391283], [-99.3306954, 34.6391274], [-99.3306947, 34.6391629], [-99.3306828, 34.6391627], [-99.3306792, 34.6393326]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000eb5d17d929d558c0222290a6d551414013059f8b2bd558c0da5b25b3d5514140d243238e2bd558c04055e0bfd451414066a4390d2cd558c0281312c4d451414019c2d6112cd558c005717907d35141400152f6f12bd558c070b1a206d3514140ea0f28f62bd558c024be6e6cd1514140a20106932cd558c00c7ca070d1514140b43ee5982cd558c043531b41cf51414031d92e232bd558c049580a37cf514140fc389a232bd558c05b39c5f4ce51414002fc091d2ad558c01f7d38edce514140795d1a1a2ad558c084280417d051414062d630e829d558c05aa95615d0514140eb5d17d929d558c0222290a6d5514140",-99.33076333,34.63922518)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2+2.5,D2,0,3.6); s.roof_gable(-W2,W2,-D2+2.5,D2,3.6,5.6,axis='v',over=0.7)
    s.walls(-3.6,3.6,-3.5,4.5,4.6,6.6); s.roof_gable(-3.6,3.6,-3.5,4.5,6.6,TOTAL,axis='v',over=0.7)
    #STAGE2
    s.win(F,0.42,1.3,0.25,2.7,'door')
    for t in (.12,.25,.62,.78,.92): s.win(F,t,1.5,1.1,2.7)
    for t in (.2,.45,.7,.9): s.win(Lf,t,1.3,1.1,2.7); s.win(Rt,t,1.3,1.1,2.7)
    for t in (.2,.5,.8): s.win(((-3.6,-3.5),(3.6,-3.5)),t,1.2,5.0,6.3)
    #STAGE3
    s.box(-W2,-0.5,-D2,-D2+2.8,2.95,3.25,mat='roof'); s.roof_gable(-W2,-0.5,-D2,-D2+2.8,3.25,4.3,axis='v',over=0.4)
    for u in (-W2+0.6,-1.2): s.box(u-0.55,u+0.55,-D2+0.3,-D2+1.3,0,2.0,mat='wall'); s.column(u,-D2+0.8,2.0,3.0,0.28)
    s.brackets(F,3.5,n=9); s.chimney(-5.5,3,5.0,8.4,0.85); s.steps(F,0.42,w=2.2,top=0.3,n=2)

    #STAGE5 fix: regular ribbon windows, monitor room, battered porch piers
    for i in range(7):  # even ribbon rhythm, front ground floor
        u=-6.6+i*2.2; s.win(((u-0.85,-D2+2.5),(u+0.85,-D2+2.5)),0.5,1.45,1.15,2.65)
    for i in range(5):  # monitor-room ribbon, regular spacing
        u=-2.88+i*1.44; s.win(((u-0.6,-3.5),(u+0.6,-3.5)),0.5,1.05,5.05,6.25)
    for seg in (Lf,Rt):
        for i in range(6): s.win(seg,0.14+i*0.145,1.25,1.15,2.65)
    for u in (-W2+0.6,-1.2):  # battered stucco piers, wider at base
        s.box(u-0.85,u+0.85,-D2+0.15,-D2+1.55,0,1.1,mat='wall'); s.box(u-0.62,u+0.62,-D2+0.3,-D2+1.4,1.1,2.1,mat='wall')
        s.box(u-0.75,u+0.75,-D2+0.2,-D2+1.5,2.85,3.1,mat='trim')
    s.band(-3.6,3.6,-3.5,4.5,6.35,6.6,mat='trim',off=0.22)  # monitor eaves band
    s.brackets(((-3.6,-3.5),(3.6,-3.5)),6.45,n=9)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.8m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
