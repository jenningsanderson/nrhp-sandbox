#!/usr/bin/env python3
"""Campbell, Thomas D., House (87002010), 2405 Belmont Rd., Grand Forks.
Evidence read/viewed 2026-12-30: Gothic Revival Campbell House weatherboard wood shingle roof, steep gables, porch; nomination text read, photo distant.
Match: score 90.0 dist 0.0m area 219m2 evidence ['point-in-footprint', 'dist 0.0m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-0.06 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='87002010'; NAME='Campbell, Thomas D., House'; GERS='fb0cdcdd-f2b1-47b4-973f-043ff03a52af'
ANG=-0.06; EAVE=5.5; TOTAL=9.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='siding'
ANCHOR=(-97.02765032, 47.89652573)
FOOTPRINTS=[{'gersId': 'fb0cdcdd-f2b1-47b4-973f-043ff03a52af', 'version': 2, 'outline': [[-97.0277141, 47.8965735], [-97.0277455, 47.8965735], [-97.0277455, 47.8964893], [-97.0277244, 47.8964893], [-97.0277244, 47.896439], [-97.0275896, 47.8964389], [-97.0275896, 47.8964976], [-97.0275285, 47.8964976], [-97.0275285, 47.8965521], [-97.0275998, 47.8965522], [-97.0275998, 47.8966029], [-97.0277141, 47.8966029], [-97.0277141, 47.8965735]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000d6485c11c64158c0ea7aa2ebc2f247401dc70f95c64158c0ea7aa2ebc2f247401dc70f95c64158c0625b5029c0f2474047d38f3cc64158c0625b5029c0f2474047d38f3cc64158c0f2ed5d83bef247406c6d2b07c44158c05d2e8782bef247406c6d2b07c44158c0a378f06ec0f247404fcde506c34158c0a378f06ec0f247404fcde506c34158c07f541e38c2f247401398f331c44158c01414f538c2f247401398f331c44158c0d77f42e2c3f24740d6485c11c64158c0d77f42e2c3f24740d6485c11c64158c0ea7aa2ebc2f24740',-97.02765032,47.89652573)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.08),X(0.92),Y(0.08),Y(0.92),0,EAVE)
    s.roof_gable(X(0.08),X(0.92),Y(0.08),Y(0.92),EAVE,TOTAL,axis='u')
def identity(s):
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.125,1.1,3.05,4.95,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.375,1.1,3.05,4.95,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.625,1.1,3.05,4.95,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.875,1.1,3.05,4.95,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.125,1.1,3.05,4.95,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.375,1.1,3.05,4.95,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.625,1.1,3.05,4.95,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.875,1.1,3.05,4.95,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.125,1.1,3.05,4.95,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.375,1.1,3.05,4.95,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.625,1.1,3.05,4.95,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.875,1.1,3.05,4.95,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.125,1.1,3.05,4.95,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.375,1.1,3.05,4.95,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.625,1.1,3.05,4.95,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.875,1.1,3.05,4.95,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),0,0.85,mat='trim',off=0.06)
    s.box(X(0.19),X(0.81),Y(0.08)-2.2,Y(0.08),2.9,3.25,mat='roof')
    [s.column(X(0.19+0.62*i/4),Y(0.08)-2.0,0,2.9) for i in range(5)]
    s.steps(((X(0.08),Y(0.08)-2.2),(X(0.92),Y(0.08)-2.2)),0.5,w=2.2,top=0.7)
    s.dormer(X(0.5),Y(0.08)+0.4,'S',EAVE+0.4,w=1.4,h=1.4)
    s.chimney(X(0.78),Y(0.55),EAVE,TOTAL+0.5,w=0.8)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): two steep front Gothic cross-gables with pointed-arch windows and gable lights over the broad roof mass, barge trim, and a small entry porch (distant-photo evidence unchanged; accent now glass).

    # steep Gothic Revival cross-gables, pointed-arch windows, barge trim
    for (a,b) in ((0.10,0.42),(0.58,0.90)):
        s.walls(X(a),X(b),Y(0.08)-0.4,Y(0.52),0,EAVE+0.7)
        s.roof_gable(X(a),X(b),Y(0.08)-0.4,Y(0.52),EAVE+0.7,TOTAL+1.4,axis='v')
        s.win(((X(a),Y(0.08)-0.62),(X(b),Y(0.08)-0.62)),0.5,1.25,1.0,3.6,'gothic')
        s.win(((X(a),Y(0.08)-0.62),(X(b),Y(0.08)-0.62)),0.5,0.95,EAVE+1.2,TOTAL+0.2,'gothic')
        s.box(X(a)-0.15,X(b)+0.15,Y(0.08)-0.75,Y(0.08)-0.45,EAVE+0.55,EAVE+0.85,mat='trim')
    s.win(((X(0.08),Y(0.08)-0.22),(X(0.92),Y(0.08)-0.22)),0.5,1.6,0.15,3.0,'door')
    s.box(X(0.40),X(0.60),Y(0.08)-2.0,Y(0.08),2.95,3.3,mat='roof')
    for f in (0.42,0.58): s.column(X(f),Y(0.08)-1.8,0,2.95,r=0.13)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.5m total 9.0m from Section 7/photo proportions; Overture height 5.180548191070557.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
