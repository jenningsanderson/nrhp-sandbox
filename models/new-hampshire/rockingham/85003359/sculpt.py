#!/usr/bin/env python3
"""Porter, General, House (85003359), 32--34 Livermore St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). c.1751 2.5-story white clapboard Georgian gambrel mansion, original 5x2-bay double house central doorway symmetrical windows/chimneys, west front Livermore St, segmental pediment doorway pilasters transom modillions dark green 6-panel door/shutters, 9/9 1st 9/6 2nd, 5 dormers lower gambrel slope (central segmental), 2 white chimneys ridge, c.1809 1-story flat south addition, side/rear additions, 1.5-story carriage house rear connected 2-story addition. Photo west viewed.
MATCH: Chosen ae97f47a score90 point-in-footprint 617m2 merged complex shared with Haven 85001195; south lobe u-17.5..0.7/v0.7..15 modelled as Porter main+rear/carriage, north lobe Haven. Confident identity, merged footprint flagged.
Frame: u width 18m at 64.6deg, v depth 15m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003359"; NAME="Porter, General, House"; GERS="ae97f47a-3830-4488-8eb8-75f43574bc44"
ANG=64.6; EAVE=7; TOTAL=10; W=18; D=15
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.14, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-70.7539943, 43.073535029)
FOOTPRINTS=[{'gersId': 'ae97f47a-3830-4488-8eb8-75f43574bc44', 'version': 2, 'outline': [[-70.7540644, 43.073735], [-70.7541535, 43.0735971], [-70.754004, 43.0735455], [-70.7540306, 43.0735044], [-70.7541845, 43.0735575], [-70.7542537, 43.0734505], [-70.7541575, 43.0734172], [-70.754154, 43.0734226], [-70.7540909, 43.0734009], [-70.7540558, 43.0734553], [-70.7539092, 43.0734047], [-70.7539018, 43.0734161], [-70.7538302, 43.0733914], [-70.7537994, 43.073439], [-70.7538876, 43.0734695], [-70.7538504, 43.0735269], [-70.7540198, 43.0735854], [-70.7539915, 43.0736292], [-70.7539376, 43.0736106], [-70.7539197, 43.0736382], [-70.7539022, 43.0736322], [-70.7538896, 43.0736518], [-70.7539437, 43.0736705], [-70.7539316, 43.0736892], [-70.7540644, 43.073735]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000fc44549742b051c008c90226708945407eaa0a0d44b051c04cca38a16b8945406743fe9941b051c04da25ef069894540bacb8f0942b051c0590e9997688945409ba9108f44b051c0117008556a894540c5984fb145b051c0fbaf73d3668945401fa2d11d44b051c0617b1cbc658945407289230f44b051c0c6e468e965894540846d7a0643b051c09d7f603365894540fc16427342b051c0e39bb7fb66894540d3895f0c40b051c0b4ef40536589454050d955ed3fb051c0fc3fe2b2658945402def05c13eb051c06167afe364894540a5afd63f3eb051c01fa0fb726689454009b7c6b13fb051c072e0d57267894540e684bf153fb051c02970575469894540556243dc41b051c0463b133f6b894540917d906541b051c0ec037fae6c89454062ce7d8340b051c0c9d177126c894540d9d3693840b051c03f5efef96c8945407a5803ef3fb051c05d77a9c76c894540d9322aba3fb051c05125146c6d8945409da1139d40b051c00917f2086e894540f15a536a40b051c0c108d0a56e894540fc44549742b051c008c9022670894540",-70.7539943,43.073535029)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-16.5,-1,5,15,0,EAVE); s.roof_gable(-16.5,-1,5,15,EAVE,8.9,axis='u',over=0.4)
    s.walls(-14.5,-3,6.2,13.8,8.55,8.9); s.roof_gable(-14.5,-3,6.2,13.8,8.85,TOTAL,axis='u',over=0.25)
    s.walls(-18.5,-16.5,6,14,0,3.6); s.box(-18.6,-16.4,5.9,14.1,3.6,3.85,mat='roof')
    s.walls(-10,-2,-12,5,0,5.6); s.roof_gable(-10,-2,-12,5,5.6,7.4,axis='v',over=0.35)
    for u in (-14.8,-11.8,-5.8,-2.8):
     s.win(((-16.5,15),(-1,15)),(u+16.5)/15.5,1.05,1.15,3.5,'rect'); s.win(((-16.5,15),(-1,15)),(u+16.5)/15.5,1.05,4.2,6.4,'rect')
    s.win(((-16.5,15),(-1,15)),0.5,1.3,0.8,3.7,'door')
    for u in (-14.5,-11.5,-8.75,-6,-3): s.dormer(u,14.2,'N',6.9,w=1.05,h=1.35,depth=1.15)
    for v in (7.5,10,12.5):
     s.win(((-1,15),(-1,5)),(15-v)/10,0.95,1.15,3.5,'rect'); s.win(((-1,15),(-1,5)),(15-v)/10,0.95,4.2,6.4,'rect')
    s.band(-16.5,-1,5,15,6.65,7.0,mat='trim',off=0.1); s.box(-10.1,-7.4,15,15.35,3.75,4.15,mat='trim')
    s.steps(((-16.5,15),(-1,15)),0.5,w=2.2,top=0.8,n=5); s.chimney(-13.5,10,9.4,11.0,0.9); s.chimney(-4,10,9.4,11.0,0.9)
    for u in (-14.8,-11.8,-5.8,-2.8): s.box(u-0.85,u-0.55,14.95,15.12,1.15,3.5,mat='accent'); s.box(u+0.55,u+0.85,14.95,15.12,1.15,3.5,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7m/total 10m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
