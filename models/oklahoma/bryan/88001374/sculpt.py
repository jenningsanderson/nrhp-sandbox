#!/usr/bin/env python3
"""Lee, Robert E., School (88001374), Ninth and Louisiana Sts., Durant.
Evidence read/viewed: 1937 WPA Robert E. Lee School single-story L-shaped 189x114 ft buff brick running bond, flat roof parapets, doors recessed in towers capped pyramidal Spanish-tile roofs, arched tower entryways, decorative cornices midway wings/towers, windows by twos/threes concrete sills, Spanish Colonial motif; photos show long low buff school, three tile-capped entry towers.
MATCH: score 36.0 dist 4.0 m but footprint 2949 m2 114x36 m = historic L merged with later school wing (double length); model historic frontage + towers, footprint complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 114.0m at 163.6deg, v depth 36.3m, centre offset (-17.97,-0.73) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001374"; NAME="Lee, Robert E., School"; GERS="85e176f6-8afc-4e0e-a950-01aff85f4f41"
ANG=163.6; EAVE=4.6; TOTAL=6.4; W=114.0; D=36.3; CU=-17.97; CV=-0.73
WALL=[0.76, 0.64, 0.48, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.62, 0.3, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-96.38586458,33.98975813)
FOOTPRINTS=[
 {'gersId': '85e176f6-8afc-4e0e-a950-01aff85f4f41', 'version': 2, 'outline': [[-96.3860393, 33.9899793], [-96.3862109, 33.9900216], [-96.3863072, 33.9897526], [-96.3862508, 33.9897387], [-96.3862671, 33.989693], [-96.3859746, 33.989621], [-96.3859583, 33.9896667], [-96.3855822, 33.9895741], [-96.3855501, 33.9896639], [-96.3850919, 33.9895511], [-96.3850302, 33.9897235], [-96.3858638, 33.9899287], [-96.3858999, 33.9898279], [-96.3860778, 33.9898717], [-96.3860393, 33.9899793]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000201e2edeb41858c0c69b46a4b7fe4040f536ecadb71858c0b32a1d07b9fe4040668dd541b91858c0c4109436b0fe404072834655b81858c0f30afac1affe40405481a499b81858c0420a9e42aefe40408c05cfceb31858c0a837a3e6abfe4040aa07718ab31858c05a38ff65adfe4040ddbaf660ad1858c0fc3b365daafe40400d9e53daac1858c01244824eadfe4040171d7f58a51858c0441c469ca9fe40403b3eb555a41858c0944a7842affe4040756d14feb11858c097efcffbb5fe4040e6817e95b21858c08d953daeb2fe40408b2da97fb51858c0335ea91db4fe4040201e2edeb41858c0c69b46a4b7fe4040",-96.38586458,33.98975813)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+.3,mat='roof')
    for t in [.06,.14,.30,.38,.62,.70,.86,.94]: s.win(F,t,1.7,1.25,3.7); s.win(Bk,t,1.7,1.25,3.7)
    for seg in (Lf,Rt):
     for t in (.3,.6,.85): s.win(seg,t,1.5,1.25,3.7)
    for uu in (CU-W*.28,CU,CU+W*.28):
     s.box(uu-1.9,uu+1.9,V1-.6,V1+1.15,0,5.5,mat='wall')
     s.pyramid(uu,V1+.28,2.15,1.15,5.5,7.0,mat='accent')
     s.win(((uu-1.9,V1+1.15),(uu+1.9,V1+1.15)),.5,1.55,.15,3.5,'arch')
    s.band(U0,U1,V0,V1,4.25,4.6,mat='trim',off=.09)
    # stage-5 fix: enlarged Spanish-tile entry towers, arched entries, wing cornices
    for uu in (CU-W*.28,CU,CU+W*.28):
     s.box(uu-2.5,uu+2.5,V1-.7,V1+1.65,0,6.15,mat='wall')
     s.pyramid(uu,V1+.48,2.85,1.5,6.15,8.05,mat='accent')
     s.win(((uu-2.5,V1+1.68),(uu+2.5,V1+1.68)),.5,2.05,.12,4.15,'arch')
     s.box(uu-2.75,uu+2.75,V1+1.35,V1+1.8,4.55,4.95,mat='trim')
    s.band(U0,U1,V0,V1,2.15,2.5,mat='trim',off=.1)
    s.box(U0-.15,U1+.15,V0-.15,V1+.15,EAVE+.25,EAVE+.6,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.4m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
