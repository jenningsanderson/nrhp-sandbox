#!/usr/bin/env python3
"""U.S. Inspection Station--Porthill, Idaho (14000252), ID 1, Porthill.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). 1938 Colonial Revival 1.5-story 3-bay running-bond brick inspection station facing south, concrete foundation, side-gable wood-shingle roof, center projecting entry hipped roof extended porte-cochere paired square wood columns concrete bases, 12-pane door 4-unit sidelights, 6/6 windows concrete sills, lunette attic vents gable ends, central north brick chimney, NW covered basement entry, contributing garage NW not modelled. Photos PDF not digitized; Text photo pages viewed (garage/interior only).
MATCH: Corrected rematch score29.4 dist10.6m area145.4m2; footprint shape matches nomination exactly (south porte-cochere projection + NW basement-entry projection), identity defensible despite score<34, assumptive flagged. Original candidates ~112m east rejected (matcher bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 12.1m at 0deg, v depth 17.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000252"; NAME='U.S. Inspection Station--Porthill, Idaho'; GERS="26c6bebe-4c4c-4791-b40f-6d73331fea4d"
ANG=0; EAVE=5.2; TOTAL=8.2; W=12.1; D=17.3
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.42, 0.34, 0.26, 1]; ACCENT=[0.22, 0.25, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-116.498425975,48.999730233)
FOOTPRINTS=[
 {'gersId': '26c6bebe-4c4c-4791-b40f-6d73331fea4d', 'version': 1, 'outline': [[-116.4984431, 48.9996943], [-116.4984432, 48.9996437], [-116.4983638, 48.9996436], [-116.4983637, 48.9996967], [-116.4983315, 48.9996967], [-116.4983314, 48.9997756], [-116.4984406, 48.9997756], [-116.4984496, 48.9998002], [-116.498476, 48.9998002], [-116.498476, 48.9997709], [-116.4984963, 48.9997709], [-116.4984965, 48.9996944], [-116.4984431, 48.9996943]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000ae5ae37de61f5dc0b23f9afbf57f484078ba4e7ee61f5dc083932353f47f4840a9a04731e51f5dc0eed34c52f47f4840de40dc30e51f5dc0a635bc0ff67f484044c4cda9e41f5dc0a635bc0ff67f4840796462a9e41f5dc05dab98a5f87f4840e9ff6673e61f5dc05dab98a5f87f484013ad2699e61f5dc063c4f473f97f4840d175e107e71f5dc063c4f473f97f4840d175e107e71f5dc00a7f2b7ef87f4840546b065de71f5dc00a7f2b7ef87f4840e92add5de71f5dc047ff70fcf57f4840ae5ae37de61f5dc0b23f9afbf57f4840",-116.498425975,48.999730233)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    F=((-5.2,-4.0),(6.9,-4.0)); Bk=((6.9,5.0),(-5.2,5.0))
    Lf=((-5.2,5.0),(-5.2,-4.0)); Rt=((6.9,-4.0),(6.9,5.0))
    s.walls(-5.2,6.9,-4.0,5.0,0,EAVE)  # main block
    s.roof_gable(-5.2,6.9,-4.0,5.0,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(-1.3,4.5,-6.2,-4.0,0,4.4)  # projecting entry vestibule
    s.roof_hip(-1.3,4.5,-9.6,-4.0,4.4,5.6,1.8,over=0.3)  # hipped porte-cochere roof
    s.walls(-3.7,-1.1,5.0,7.7,0,2.9)  # NW covered basement entry
    s.roof_gable(-3.7,-1.1,5.0,7.7,2.9,4.0,axis='v',over=0.25)

    s.win(((-1.3,-6.2),(4.5,-6.2)),0.5,1.6,0.5,3.4,'door')
    s.win(F,0.16,1.0,1.4,3.6); s.win(F,0.86,1.0,1.4,3.6)
    for seg in (Lf,Rt):
        s.win(seg,0.25,1.0,1.4,3.6); s.win(seg,0.75,1.0,1.2,3.2,'door')
        s.win(seg,0.3,1.0,4.0,5.8); s.win(seg,0.7,1.0,4.0,5.8)
        s.win(seg,0.5,1.2,6.6,7.5,'arch')
    for t in (0.15,0.35,0.68,0.88):
        s.win(Bk,t,1.0,1.4,3.6)
    s.win(Bk,0.52,1.4,4.0,5.6)
    s.win(((-1.3,-4.0),(-1.3,-6.2)),0.5,0.9,1.4,3.6)
    s.win(((4.5,-6.2),(4.5,-4.0)),0.5,0.9,1.4,3.6)

    s.band(-5.2,6.9,-4.0,5.0,0,0.9,mat='trim',off=0.07)
    for u in (-0.9,0.2,3.0,4.1): s.column(u,-9.25,0.45,4.4,0.16)
    for u in (-0.9,0.2,3.0,4.1): s.box(u-0.32,u+0.32,-9.55,-8.95,0,0.45,mat='trim')
    s.chimney(0.85,4.55,4.5,9.0,0.85,mat='wall')
    s.steps(((-1.3,-6.2),(4.5,-6.2)),0.5,w=2.4,top=0.5,n=3)
    s.band(-5.2,6.9,-4.0,5.0,4.85,5.2,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.2m from nomination form, stories and photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
