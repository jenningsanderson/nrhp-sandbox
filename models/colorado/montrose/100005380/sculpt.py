#!/usr/bin/env python3
"""Montrose Fruit & Produce Association Building (100005380), 39 West Main St, Montrose, Colorado.
Evidence: NO digitized evidence: both PDFs placeholder. Inferred only from footprint 617m2/32.7x23.3m height 4.02m name The Association, West Main produce association — one-story flat-roof brick commercial/warehouse assumed NOT documented.
MATCH: score90 point-in+name margin72.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -59.8deg, W=32.7m D=23.3m centred CU=2.2 CV=0.61 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100005380"; NAME='Montrose Fruit & Produce Association Building'; GERS="d12627aa-16bc-43ea-95d3-3dd9fa344050"
ANG=-59.8; EAVE=4.6; TOTAL=5.2; W=32.7; D=23.3; CU=2.2; CV=0.61
WALL=[0.64, 0.46, 0.38, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-107.88064888000001,38.47717026)
FOOTPRINTS=[
 {'gersId': 'd12627aa-16bc-43ea-95d3-3dd9fa344050', 'version': 6, 'outline': [[-107.8808157, 38.4771975], [-107.8806011, 38.4769981], [-107.8804358, 38.4771023], [-107.880609, 38.4773366], [-107.8807828, 38.4772168], [-107.8808157, 38.4771975]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000006A53D0485FF85AC0D21DC4CE143D43409654B7C45BF85AC088E013460E3D434091CE650F59F85AC056AC2BB0113D43400DE4D9E55BF85AC088179F5D193D43404738D2BE5EF85AC0078DAA70153D43406A53D0485FF85AC0D21DC4CE143D4340",-107.88064888000001,38.47717026)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=6; SB=4
    for i,(h0,h1) in enumerate([(0.45, 3.1)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.016m ~eave; parapet total.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
