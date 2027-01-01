#!/usr/bin/env python3
"""Brown, Jackson, House (80003299), 1200 S. Muskogee Pl., Wewoka.
Evidence: Two-story frame house, cross-gabled roof, two-tier front porch with spindlework/turned posts and railings, tall narrow windows, massive exterior stone chimney on side, stone foundation (photo).
MATCH: chosen GERS 400deb7c-9974-4866-8fec-588591e39b6f v4, score 33.6, dist 6.4m, area 201.2m2, sources ['Microsoft ML Buildings']. identity_held: nearest 6.4m score 33.6; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=16.3m at -31.1deg, v=12.4m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="80003299"; NAME='Brown, Jackson, House'; GERS="400deb7c-9974-4866-8fec-588591e39b6f"
ANG=-31.1; EAVE=6.8; TOTAL=9.0; W=16.3; D=12.4
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.32, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-96.49039989,35.14820583)
FOOTPRINTS=[{'gersId': '400deb7c-9974-4866-8fec-588591e39b6f', 'version': 4, 'outline': [[-96.4904956, 35.148191], [-96.49045, 35.1481918], [-96.4904482, 35.1481194], [-96.4902927, 35.1481219], [-96.490294, 35.1481733], [-96.4903278, 35.1481727], [-96.4903294, 35.1482429], [-96.4903922, 35.1482419], [-96.4903927, 35.1482651], [-96.4904399, 35.1482643], [-96.4904394, 35.1482433], [-96.4904968, 35.1482424], [-96.4904956, 35.148191]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000003e35a847641f58c0e04735ecf7924140af946588631f58c08744ebf2f792414074d8d880631f58c09a739593f5924140ecfda1f4601f58c023298ea8f592414034db15fa601f58c0f9d1ba57f79241407554da87611f58c07c54b252f79241401b51908e611f58c09eae939ff9924140aa4df795621f58c0ce323097f99241409e2c1098621f58c0b0d1cd59fa924140d3c9085e631f58c009d51753fa924140dfeaef5b631f58c0f1aceea2f9924140bbb2b04c641f58c0b6f0619bf99241403e35a847641f58c0e04735ecf7924140",-96.49039989,35.14820583)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(F,t,1.05,1.0,2.95)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Lf,t,0.95,1.0,2.95); s.win(Rt,t,0.95,1.0,2.95)
    for t in [0.25, 0.5, 0.75]: s.win(Bk,t,0.95,1.0,2.95)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(F,t,1.05,4.3,6.3)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Lf,t,0.95,4.3,6.3); s.win(Rt,t,0.95,4.3,6.3)
    for t in [0.25, 0.5, 0.75]: s.win(Bk,t,0.95,4.3,6.3)
    # STAGE3 features/materials
    s.box(-W2*0.1,W2*0.75,D2,D2+1.9,0.35,0.55,mat='trim'); s.box(-W2*0.1,W2*0.75,D2,D2+1.9,3.55,3.75,mat='trim'); s.box(-W2*0.1,W2*0.75,D2,D2+1.9,6.55,6.8,mat='roof'); [s.column(x,D2+1.75,0.55,6.55,0.07) for x in (-1.2,1.2,3.6,5.8)]; s.rail(((-1.4,D2+1.8),(6.0,D2+1.8)),0.55,1.45,n=13); s.rail(((-1.4,D2+1.8),(6.0,D2+1.8)),3.75,4.6,n=13); s.chimney(W2-0.3,0,0,9.6,1.1,mat='wall'); s.steps(F,0.62,w=2.2,top=0.5,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    s.rail(((-1.4,D2+1.8),(6.0,D2+1.8)),0.55,1.45,n=26); s.rail(((-1.4,D2+1.8),(6.0,D2+1.8)),3.75,4.6,n=26)
    [s.column(x,D2+1.75,0.55,6.55,0.115) for x in (-1.2,1.2,3.6,5.8)]
    s.box(W2-0.95,W2+0.35,-0.75,0.75,0,9.35,mat='wall'); s.box(W2-1.1,W2+0.5,-0.9,0.9,9.35,9.65,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.0m from documented storeys + photo proportion; Overture height 4.6247029304504395 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
