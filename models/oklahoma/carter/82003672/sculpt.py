#!/usr/bin/env python3
"""Sayre-Mann House (82003672), 323 F, SW, Ardmore.
Evidence: Queen Anne wooden clapboard house, two-story main block steep hipped roof, three-story round tower with conical roof/finial, wraparound veranda porch turned posts/balusters/spindles, scalloped siding bands, bay projections with spoked gable motifs, two corbelled brick chimneys, white paint. Photos viewed.
MATCH: Score 39.7 dist 0.3m margin 11.0, 292m2 house+porch. Identity confidence good. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23.3m at -0.3deg, v depth 15.9m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003672"; NAME='Sayre-Mann House'; GERS="612cbd0d-a409-4a6f-816d-88b60675a476"
ANG=-0.28; EAVE=7.0; TOTAL=10.5; W=23.33; D=15.95
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.35, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-97.13632395,34.16880675)
FOOTPRINTS=[{'gersId': '612cbd0d-a409-4a6f-816d-88b60675a476', 'version': 4, 'outline': [[-97.13637, 34.1688733], [-97.1363702, 34.1688356], [-97.1364464, 34.1688359], [-97.1364469, 34.168766], [-97.136368, 34.1687657], [-97.1363682, 34.168729], [-97.1361939, 34.1687283], [-97.1361932, 34.1688304], [-97.1362415, 34.1688306], [-97.1362412, 34.1688727], [-97.13637, 34.1688733]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f4893c49ba4858c07455eaa39d1541408949134aba4858c04533aa679c1541400b6aae89bb4858c003722e6a9c154140ff48c78bbb4858c09f56d11f9a154140240ed940ba4858c0e1174d1d9a154140b9cdaf41ba4858c0827170e9981541408a9a9e66b74858c0703491e39815414001fcae63b74858c009490b3c9c154140e9b6442eb84858c033c8b83d9c1541408a97022db84858c0f7d7e19e9d154140f4893c49ba4858c07455eaa39d154140",-97.13632395,34.16880675)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.1,over=0.4)
    s.cyl(W2-1.6,D2-1.6,1.9,0,8.6,mat='wall',seg=14)
    s.cone(W2-1.6,D2-1.6,2.25,8.6,11.2,mat='roof',seg=14)
    # Stage 2: openings/features
    for t in (0.125, 0.375, 0.625, 0.875):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,1.15,1.0,3.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,1.0,3.2,'rect'); s.win(Rt,t,1.0,1.0,3.2,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.0,1.0,3.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        if abs(t-0.5)>0.08 or 4.2>3.5: s.win(F,t,1.15,4.2,6.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,4.2,6.4,'rect'); s.win(Rt,t,1.0,4.2,6.4,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.0,4.2,6.4,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-W2+0.6,-W2*0.4,0,W2*0.4): s.column(u,D2+1.7,0.5,3.4,0.11)
    s.box(-W2,W2*0.75,D2,D2+1.9,3.4,3.65,mat='roof')
    s.rail(((-W2,D2+1.8),(W2*0.75,D2+1.8)),0.55,1.45,n=16)
    s.chimney(-2,0,7.5,10.2,0.7); s.chimney(2.5,-D2*0.5,7.0,9.6,0.7)
    s.steps(F,0.42,w=2.2,top=0.55,n=3)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.5m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
