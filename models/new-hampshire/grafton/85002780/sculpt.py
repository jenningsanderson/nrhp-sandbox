#!/usr/bin/env python3
"""Brick Store (85002780), Main St., Bath.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). Two-story rectangular Federal brick store, Greek Revival detail; granite foundation, parapet end gables with single crowning chimneys 2ft above tarred metal roof, six-bay east road front: two double doors with elliptical fanlights each flanked by 2/2 sash, four 21/21 second-level windows, granite lintels/sills, brick chimney flush front between bays 3-4, Greek Revival portico four 22ft white 12-sided Doric columns + second-level porch, granite steps; north gable centered 2nd-level door + covered stair, south gable solid, rear 6-bay irregular. Photo 1 front (east) viewed: GENERAL STORE/BRICK STORE signs (lettering not modelled).
MATCH: Assumptive identity_held: nearest candidate b7b8c09f 9.3m score30.7, 282.8m2, 15.2m front x 18.7m deep fits 6-bay front/portico; adjacent similar traces 084c21a9 13.1m north and b4efb1a5 22.0m south not eliminated by name/address (Main St only), so identity held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -71.6deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002780"; NAME="Brick Store"; GERS="b7b8c09f-0a8b-4e4b-82a1-c2cf532f09b6"
ANG=-71.6; EAVE=7.2; TOTAL=9.7
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.14, 0.13, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-71.966038225,44.166807875)
FOOTPRINTS=[
 {'gersId': 'b7b8c09f-0a8b-4e4b-82a1-c2cf532f09b6', 'version': 4, 'outline': [[-71.9661782, 44.1668471], [-71.9661186, 44.1667168], [-71.9658983, 44.1667687], [-71.9659578, 44.1668989], [-71.9661782, 44.1668471]]},
]
W=15.2; D=18.6
F=((-7.6,7.4),(7.6,7.4)); Bk=((7.6,-9.3),(-7.6,-9.3)); Ng=((-7.6,-9.3),(-7.6,7.4)); Sg=((7.6,7.4),(7.6,-9.3))
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ecc616ddd5fd51c05af7ea3e5b154640abc31be3d4fd51c0ced8e1f956154640c5701a47d1fd51c08b3f40ad581546403b14aa40d2fd51c0839e72f15c154640ecc616ddd5fd51c05af7ea3e5b154640",-71.966038225,44.166807875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.6,7.6,-9.3,7.4,0,EAVE)
    s.roof_gable(-7.6,7.6,-9.3,7.4,EAVE,TOTAL,axis='u',over=0.25)
    for u in (-7.6,7.6): s.box(u-0.35,u+0.35,-9.3,7.4,EAVE,TOTAL+0.55,mat='wall')
    s.box(-7.6,7.6,7.4,9.3,3.45,3.75,mat='trim')
    s.box(-7.6,7.6,7.4,9.3,6.95,7.25,mat='trim')
    for i,u in enumerate((-6.3,-3.8,-1.25,1.25,3.8,6.3)):
        if i in (1,4): s.win(F,(u+7.6)/15.2,1.35,0.35,3.15,'arch')
        else: s.win(F,(u+7.6)/15.2,1.15,0.8,3.1)
        if i in (0,2,3,5): s.win(F,(u+7.6)/15.2,1.15,4.15,6.65)
    for i,u in enumerate((-6.3,-3.8,-1.25,1.25,3.8,6.3)):
        if i==4: s.win(Bk,(7.6-u)/15.2,1.1,0.3,2.7,'door')
        else: s.win(Bk,(7.6-u)/15.2,1.05,0.9,3.2)
        if i in (0,2,5): s.win(Bk,(7.6-u)/15.2,1.0,4.3,6.4)
    s.win(Ng,0.62,1.05,3.8,6.1,'door')
    for u in (-7.0,-2.35,2.35,7.0):
        s.column(u,8.95,0.25,6.95,0.34)
        s.box(u-.48,u+.48,8.47,9.43,0.15,0.55,mat='trim'); s.box(u-.5,u+.5,8.45,9.45,6.55,6.98,mat='trim')  # Doric bases/capitals
    s.box(-7.7,7.7,9.22,9.48,6.95,7.5,mat='trim')  # portico entablature / sign band
    # Stage 6: documented sign lettering modelled as raised block letters
    # (3x5 strokes) -- GENERAL STORE on the entablature, BRICK STORE below.
    _F={'G':('111','100','101','101','111'),'E':('111','100','110','100','111'),'N':('101','111','111','101','101'),'R':('110','101','110','101','101'),'A':('010','101','111','101','101'),'L':('100','100','100','100','111'),'S':('111','100','111','001','111'),'T':('111','010','010','010','010'),'O':('111','101','101','101','111'),'B':('110','101','110','101','110'),'I':('111','010','010','010','111'),'C':('111','100','100','100','111'),'K':('101','110','100','110','101'),' ':('000','000','000','000','000')}
    def _sign(text,cell,px,pz,zbase):
        x0=-cell*len(text)/2
        for i,ch in enumerate(text):
            for r,row in enumerate(_F[ch]):
                for c,bit in enumerate(row):
                    if bit=='1': s.box(x0+i*cell+c*px,x0+i*cell+(c+1)*px-.03,9.48,9.57,zbase+(4-r)*pz,zbase+(5-r)*pz-.02,mat='accent')
    _sign('GENERAL STORE',0.88,0.24,0.095,7.0)
    s.box(-7.7,7.7,9.22,9.48,3.42,3.78,mat='trim'); _sign('BRICK STORE',0.72,0.2,0.062,3.45)
    for u in (-6.3,-3.8,-1.25,1.25,3.8,6.3):
        s.box(u-.68,u+.68,7.36,7.54,3.14,3.3,mat='trim'); s.box(u-.68,u+.68,7.36,7.54,6.68,6.84,mat='trim')  # granite lintels, regular
    for u in (-3.8,3.8): s.win(((-7.6,7.55),(7.6,7.55)),(u+7.6)/15.2,1.15,2.85,3.35,'disc')  # elliptical fanlights over doors
    # north gable covered stair to 2nd-level door
    s.box(-9.5,-7.55,-0.3,2.4,3.5,3.78,mat='trim'); s.roof_shed_u(-9.7,-7.35,-0.5,2.6,5.0,6.35,over=.12)
    for v in (-0.15,2.25): s.column(-9.3,v,0.2,5.05,0.13)
    for i in range(5): s.box(-9.45,-7.7,-0.3-i*0.55,0.25-i*0.55,3.5-i*0.68,3.72-i*0.68,mat='trim')  # stair treads descending south
    s.box(-7.95,-7.25,-9.3,7.4,TOTAL+0.5,TOTAL+0.72,mat='trim'); s.box(7.25,7.95,-9.3,7.4,TOTAL+0.5,TOTAL+0.72,mat='trim')  # parapet coping
    s.rail(((-7.6,9.25),(7.6,9.25)),3.75,4.75,n=22)
    s.chimney(0,7.15,EAVE,10.6,w=1.0,mat='wall')
    s.chimney(-7.6,-1.0,TOTAL,11.0,w=0.95,mat='wall')
    s.chimney(7.6,-1.0,TOTAL,11.0,w=0.95,mat='wall')
    s.band(-7.6,7.6,-9.3,7.4,0,0.5,mat='trim',off=0.06)
    for u in (-3.8,3.8): s.steps(F,(u+7.6)/15.2,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m (22ft portico columns) / ridge 9.7m, parapets+chimneys above; photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
