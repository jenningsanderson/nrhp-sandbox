#!/usr/bin/env python3
"""Hudson, Sim, Motor Company (07001149), 1332 Senter Ave., Burlington.
Evidence (text+photos): 1-story rectangular 100x130ft motor co, concrete/brick/tile stucco, west flat roof east barrel roof asphalt, Senter facade irregular bays pilasters above parapet, display windows, showroom+service entrances, Deco fixtures. Photo1 viewed.
MATCH: candidate#0 score90.0 dist0.0m area1463m2 name=Frank's Cars evidence=['point-in-footprint', 'dist 0.0m']; problem: merged/oversize footprint 1463m2 vs text 1219m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 39.6m at 25.1deg, v depth 30.5m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='07001149'; NAME='Hudson, Sim, Motor Company'; GERS='b669bc6a-44fa-40ec-83fd-c4dfd03d3d2a'
ANG=25.1; EAVE=5.4; TOTAL=6.2; W=39.6; D=30.5
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-102.26701205714286, 39.304931800000006)
FOOTPRINTS=[{"gersId":'b669bc6a-44fa-40ec-83fd-c4dfd03d3d2a',"version":5,"outline":[[-102.2669651, 39.3049412], [-102.2667836, 39.3049389], [-102.2667802, 39.3051002], [-102.2673067, 39.3051069], [-102.2673144, 39.3047493], [-102.2669693, 39.3047449], [-102.2669651, 39.3049412]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000186bc9f4159159c0fc99305008a74340fc4685fb129159c09d63e53c08a743401a8e42ed129159c06480fa850da743401ca08f8d1b9159c058a42ebe0da74340fe6fdbad1b9159c04c7d6a0602a743404e226706169159c0b88f81e101a74340186bc9f4159159c0fc99305008a74340',-102.26701205714286,39.304931800000006)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.88,'rect')
        s.win(Bk,t,1.05,0.9,3.88,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(Lf,t,1.0,0.9,3.88,'rect'); s.win(Rt,t,1.0,0.9,3.88,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.box(-12.7,12.7,D2,D2+2.4,3.0,3.22,mat='roof')  # canopy/awning
    s.column(-11.1,D2+2.1,0,3.0,0.13); s.column(11.1,D2+2.1,0,3.0,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 6.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
