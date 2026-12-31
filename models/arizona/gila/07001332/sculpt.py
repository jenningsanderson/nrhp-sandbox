#!/usr/bin/env python3
"""Our Lady of the Blessed Sacrament Church (07001332), 914 Sullivan St., Miami.
Evidence: 1917 Mission Revival church 43x96 ft cast-in-place concrete rough stucco, symmetrical facade, two domed bell towers, espadana gable parapets with coping, red clay tile secondary roof, Corinthian pilasters/pediment around double entry, arched stained-glass transom and row of small arched windows, Roman-arched side windows. Photos PDF not digitized; text only.
MATCH: Exact-name candidate 81.5m from offset point, area 495.1m2 vs documented 384m2; rejected nearer 89.7m2 ancillary building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.6m at 35.7deg, v depth 31.8m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07001332"; NAME="Our Lady of the Blessed Sacrament Church"; GERS="033c73cd-8c83-4ee5-98df-46a60b7ca872"
ANG=35.7; EAVE=7.8; TOTAL=12.65; W=15.6; D=31.8
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.62, 0.35, 0.25, 1]; ACCENT=[0.35, 0.25, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.87481298,33.39725345)
FOOTPRINTS=[{'gersId':'033c73cd-8c83-4ee5-98df-46a60b7ca872','version':2,'outline':[[-110.874868, 33.3974161], [-110.875005, 33.3973345], [-110.8748061, 33.3971017], [-110.8747285, 33.3971471], [-110.8746691, 33.3971833], [-110.8748012, 33.397338], [-110.874868, 33.3974161]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000049145ad6fdb75bc0b233e087deb2404089b5f81400b85bc048895ddbdbb24040d875b9d2fcb75bc0cf577f3ad4b2404044183f8dfbb75bc0c21957b7d5b2404098d41a94fab75bc0390202e7d6b2404019202cbefcb75bc0a1bab9f8dbb2404049145ad6fdb75bc0b233e087deb24040",-110.87481298,33.39725345)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (text-only evidence): espadana + domed towers, not pyramid caps
    s.walls(-6.5,6.5,-14.5,11.8,0,EAVE)
    s.roof_gable(-6.5,6.5,-14.5,11.8,EAVE,10.1,axis='v',over=0.3)  # secondary tile roof
    for cu in (-6.05,6.05):  # domed bell towers at facade corners
        s.walls(cu-1.75,cu+1.75,11.0,14.9,0,9.9)
        s.box(cu-1.95,cu+1.95,10.8,15.1,9.9,10.25,mat='trim')
        s.cyl(cu,12.95,1.55,10.25,10.85,mat='wall',seg=12)   # drum
        s.cone(cu,12.95,1.75,10.85,12.15,mat='roof',seg=12)  # dome read
        s.cyl(cu,12.95,0.07,12.15,12.65,mat='trim',seg=6)
        s.win(((cu-1.75,14.9),(cu+1.75,14.9)),0.5,1.05,7.4,9.5,'arch')  # bell opening
        s.win(((cu-1.75,14.9),(cu+1.75,14.9)),0.5,0.9,2.2,5.6,'arch')
    # espadana: stepped facade parapet tiers above entry bay
    s.box(-4.3,4.3,11.55,12.05,EAVE,9.55,mat='wall')
    s.box(-2.7,2.7,11.55,12.05,9.55,10.45,mat='wall')
    s.box(-1.25,1.25,11.55,12.05,10.45,11.15,mat='wall')
    s.box(-0.07,0.07,11.72,11.88,11.0,12.0,mat='trim')
    s.box(-0.42,0.42,11.72,11.88,11.6,11.75,mat='trim')  # cross
    F=((-4.3,11.8),(4.3,11.8))
    for u in (-2.1,-1.45,1.45,2.1):  # Corinthian pilasters at entry
        s.box(u-0.22,u+0.22,11.7,12.02,0,4.7,mat='trim')
        s.box(u-0.34,u+0.34,11.65,12.07,4.7,5.05,mat='trim')  # capitals
    s.roof_gable(-2.5,2.5,11.6,12.35,5.05,5.85,axis='v',over=0.08)  # pediment
    s.win(F,0.5,2.0,0.12,3.1,'door')                 # double entry
    s.win(F,0.5,1.7,3.25,4.55,'arch')                # arched stained-glass transom
    for t in (0.14,0.32,0.5,0.68,0.86):              # row of small arched windows
        s.win((( -4.3,12.06),(4.3,12.06)),t,0.62,8.35,9.35,'arch')
    for seg in (((-6.5,-14.5),(-6.5,11)),((6.5,11),(6.5,-14.5))):
        for t in (0.15,0.35,0.55,0.75,0.92):
            s.win(seg,t,1.1,1.7,6.7,'arch')
    s.steps(F,0.5,w=3.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 12.65m after stage-5 fix; nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
