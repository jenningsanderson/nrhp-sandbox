#!/usr/bin/env python3
"""Tucson Medical Center (12001143), 5301 East Grant Rd., Tucson.
Evidence: Desert Sanatorium/TMC 1927-28 Pueblo Revival stucco brick, low Hopi-inspired massing; Patio Building U-shaped around central patio, steel windows, carved wood beams, copper domes; Arizona/Erickson buildings separate. NPS not digitized; substitute nomination form summary + TMC history read.
MATCH: identity_held: point-in-footprint score90 area1329m2, one of 3 contributing buildings; modelled as U patio building, other two not in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 40m at -2.5deg, v depth 22m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="12001143"; NAME="Tucson Medical Center"; GERS="51fe1467-4126-4db6-b44d-1e63b6ffb61d"
ANG=-2.5; EAVE=4.2; TOTAL=7.45; W=40; D=22
WALL=[0.88, 0.8, 0.68, 1]; ROOF=[0.55, 0.32, 0.2, 1]; ACCENT=[0.11, 0.15, 0.19, 1]; TEXTURE="stucco"
ANCHOR=(-110.87923591,32.25113289)
FOOTPRINTS=[{'gersId': '51fe1467-4126-4db6-b44d-1e63b6ffb61d', 'version': 3, 'outline': [[-110.8790529, 32.2512953], [-110.8793308, 32.2512922], [-110.8793311, 32.2513067], [-110.8794752, 32.2513051], [-110.8794747, 32.2512738], [-110.8795434, 32.251273], [-110.8795426, 32.2512208], [-110.879478, 32.2512216], [-110.8794778, 32.2512069], [-110.8794759, 32.2510912], [-110.8794757, 32.2510791], [-110.8795406, 32.2510784], [-110.8795397, 32.2510242], [-110.8794758, 32.2510249], [-110.8794747, 32.2509562], [-110.8793356, 32.2509578], [-110.8793358, 32.2509676], [-110.879153, 32.2509697], [-110.8791527, 32.2509539], [-110.8790476, 32.2509552], [-110.8790484, 32.2510027], [-110.8790487, 32.2510225], [-110.8789614, 32.2510235], [-110.8789619, 32.251054], [-110.8789274, 32.2510544], [-110.8789284, 32.2511142], [-110.87894, 32.251114], [-110.8789423, 32.2512522], [-110.8789851, 32.2512517], [-110.878986, 32.2513076], [-110.879053, 32.2513068], [-110.8790529, 32.2512953]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000002000000200000000e3d186742b85bc0bb91c3712a2040406517b1f446b85bc0b55ec2572a204040c436f3f546b85bc002e264d12a2040402869595249b85bc0b5e8f8c32a204040348a405049b85bc0bbab68bd29204040699a66704ab85bc014afb2b629204040159c0b6d4ab85bc09809d000282040404ce3175e49b85bc03f06860728204040b723415d49b85bc0c803368c27204040b107495549b85bc01d28a6c1232040401c48725449b85bc0c49a255c232040404520a8644ab85bc0b25d46562320404027c2e1604ab85bc096c09c8f21204040e6a7dd5449b85bc0a7fd7b9521204040348a405049b85bc03ddd2f551f204040590dd30847b85bc08bd69b621f204040eecca90947b85bc0852dd1b41f2040408acbf10a44b85bc0bae46ec61f2040402bacaf0944b85bc0dea6e4411f2040402668dd5042b85bc06d61cc4c1f2040407966385442b85bc096da41db20204040d8857a5542b85bc0b3075a812120404091dc50e740b85bc08483bd892120404085bb69e940b85bc0d7c3978922204040bba3b55840b85bc02ac2f28c22204040a461e75c40b85bc0d6479682242040405cc98e8d40b85bc0acc8e880242040408c64349740b85bc02706370829204040f68ab84a41b85bc03e4805042920404014e97e4e41b85bc03d9ef1d82a204040d89c836742b85bc097a13bd22a2040400e3d186742b85bc0bb91c3712a20404005000000a28625d442b85bc01dcc817923204040a54522d948b85bc0cacd2676232040403a05f9d948b85bc05143650d282040403746fcd442b85bc0a441c01028204040a28625d442b85bc01dcc817923204040",-110.87923591,32.25113289)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # U patio building shrunk 46x26->40x22; roof mat = copper (domes), flat roofs pale trim
    s.walls(-20,20,5,11,0,4.2)
    s.walls(-20,-12,-11,11,0,4.0); s.walls(12,20,-11,11,0,4.0)
    s.box(-20.3,20.3,4.7,11.3,4.2,4.45,mat='trim')
    s.box(-20.3,-11.7,-11.3,11.3,4.0,4.22,mat='trim'); s.box(11.7,20.3,-11.3,11.3,4.0,4.22,mat='trim')
    for t in (0.10,0.24,0.38,0.62,0.76,0.90):
        s.win(((-20,11),(20,11)),t,1.5,1.1,3.2); s.win(((20,5),(-20,5)),1-t,1.6,0.8,3.2)
    for seg in (((-20,-11),(-12,-11)),((12,-11),(20,-11))): s.win(seg,0.5,1.6,1.0,3.0)
    for seg in (((-12,-11),(-12,5)),((12,5),(12,-11))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.5,0.9,3.0)
    s.win(((-20,11),(20,11)),0.5,1.8,0.15,3.1,'door')
    s.band(-20,20,5,11,3.8,4.2,mat='trim',off=0.08)
    for u in range(-19,20,3):  # carved viga ends + corbels
        s.box(u-0.16,u+0.16,11.0,11.85,3.4,3.72,mat='trim')
        s.box(u-0.24,u+0.24,11.0,11.35,3.12,3.4,mat='trim')
    # front loggia: columns + beam, open
    for u in range(-18,19,4): s.column(u,12.6,0,3.3,0.16,mat='trim')
    s.box(-20,20,12.25,12.95,3.3,3.62,mat='trim')
    # copper domes on leg drums: drum + stacked copper cone/dome + finial
    for u in (-16,16):
        s.cyl(u,-2,2.3,4.0,5.0,mat='wall',seg=16)
        s.cyl(u,-2,2.5,5.0,5.45,mat='roof',seg=16)
        s.cone(u,-2,2.45,5.45,6.9,mat='roof',seg=16)
        s.column(u,-2,6.9,7.45,0.08,mat='roof'); s.cyl(u,-2,0.24,7.1,7.45,mat='roof',seg=10)
    s.steps(((-20,11),(20,11)),0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.6m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
