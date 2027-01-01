#!/usr/bin/env python3
"""Leadville National Fish Hatchery (80000908), W of Leadville, Leadville.
Evidence (text+photos): 1890 native red sandstone hatchery one story wood shingle roof (now metal, eyebrow dormers lost), main 100x40.5ft, center front transept 34x16ft rear transept 34x5ft, end bays 14x5.5ft, side walls 11.5ft center 20ft, glass-brick replacement windows. Photo 1 viewed: stone front transept steep gable, arched multi-light window, canopy porch on posts, glass-block windows, long metal roof behind.
MATCH: score25 name-sim1.00 exact 'Leadville National Fish Hatchery' dist151.8m (NRHP point offset), size 33x21.4m converges text 30.5m main + transepts; assumptive name/size match beyond score rule, flagged. Nearest alternatives unnamed smaller rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=33.0m at -88.5deg, v=21.4m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000908"; NAME='Leadville National Fish Hatchery'; GERS="a32dd04c-10f0-4157-8c79-8050cc929b4a"
ANG=-88.5; EAVE=3.5; TOTAL=6.1; W=33.0; D=21.4
WALL=[0.55, 0.38, 0.3, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.75, 0.72, 0.65, 1]; TEXTURE="stone"
ANCHOR=(-106.3922565375,39.2253410375)
FOOTPRINTS=[
 {'gersId': 'a32dd04c-10f0-4157-8c79-8050cc929b4a', 'version': 2, 'outline': [[-106.3922306, 39.2254845], [-106.3924101, 39.225481], [-106.3924002, 39.2251824], [-106.3922327, 39.2251858], [-106.3922365, 39.2252985], [-106.3921556, 39.2253001], [-106.3921589, 39.2253987], [-106.3922277, 39.2253973], [-106.3922306, 39.2254845]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000064df5f4e1a995ac0a1a014addc9c4340b087403f1d995ac0486fb88fdc9c4340687cba151d995ac041d1e1c6d29c4340feba2e571a995ac0054367e3d29c43400af31e671a995ac03fabcc94d69c43405e3ccd1319995ac08ca438a2d69c43407695a42119995ac0cc8756ddd99c4340760536421a995ac0a80d98d1d99c434064df5f4e1a995ac0a1a014addc9c4340",-106.3922565375,39.2253410375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2+3.5,D2-4.5,0,EAVE)
    s.roof_gable(-W2,W2,-D2+3.5,D2-4.5,EAVE,TOTAL,axis='u',over=0.5)
    s.walls(-5.2,5.2,D2-4.5,D2,0,4.6,mat='wall')
    s.roof_gable(-5.2,5.2,D2-4.5,D2,4.6,7.6,axis='v',over=0.5)
    #STAGE2
    for t in (0.08,0.2,0.32,0.68,0.8,0.92): s.win(((-W2,D2-4.5),(W2,D2-4.5)),t,1.5,1.0,2.8)
    for t in (0.12,0.3,0.5,0.7,0.88): s.win(((W2,-D2+3.5),(-W2,-D2+3.5)),t,1.5,1.0,2.8)
    s.win(((-5.2,D2),(5.2,D2)),0.5,2.6,3.6,5.4,'arch')
    s.win(((-5.2,D2),(5.2,D2)),0.5,1.7,0.15,2.9,'door')
    s.win(((-5.2,D2),(5.2,D2)),0.16,1.5,1.0,2.8); s.win(((-5.2,D2),(5.2,D2)),0.84,1.5,1.0,2.8)
    #STAGE3
    s.box(-3.2,3.2,D2,D2+1.9,2.95,3.2,mat='roof')
    for u in (-3,3): s.column(u,D2+1.7,0,2.95,0.12)
    s.chimney(-11,0,5.2,7.4,0.9,mat='wall'); s.chimney(11,0,5.2,7.4,0.9,mat='wall')
    s.band(-W2,W2,-D2+3.5,D2-4.5,3.25,3.55,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.5m (11.5ft text) total 6.1m (20ft center text); transept 7.6m photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
