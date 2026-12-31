#!/usr/bin/env python3
"""DeRemer, Joseph Bell, House (83001933), 625 Belmont Rd., Grand Forks.
Evidence read/viewed 2026-12-30: 2.5-story frame Dutch Colonial DeRemer House classical details, gambrel/gable roof, full front porch, dormers, brick/stucco originally; photo viewed.
Match: score 15.9 dist 24.1m area 224m2 evidence ['dist 24.1m']. Held: held: assumptive nearest 24.1m score15.9, house-size footprint
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-0.36 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='83001933'; NAME='DeRemer, Joseph Bell, House'; GERS='9adeb86b-2bf9-4d0a-8a77-e0dd28389973'
ANG=-0.36; EAVE=6.5; TOTAL=10.0
WALL=[0.42, 0.36, 0.3, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='siding'
ANCHOR=(-97.02841509, 47.91556409)
FOOTPRINTS=[{'gersId': '9adeb86b-2bf9-4d0a-8a77-e0dd28389973', 'version': 4, 'outline': [[-97.0285277, 47.9154945], [-97.0282434, 47.9154933], [-97.0282427, 47.9155759], [-97.0283955, 47.9155766], [-97.0283952, 47.9156125], [-97.0284944, 47.915613], [-97.0284948, 47.9155734], [-97.028527, 47.9155735], [-97.0285277, 47.9154945]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000eda1d865d34158c07d957cec2ef54740fbd467bdce4158c0839a6be22ef54740733678bace4158c0bdc0519731f54740a1f65b3bd14158c0cffd309d31f5474042d7193ad14158c087a757ca32f54740a0072ddad24158c06f6589ce32f54740ca86dadbd24158c0340b598231f547406403e962d34158c0c9ca2f8331f54740eda1d865d34158c07d957cec2ef54740',-97.02841509,47.91556409)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.94),Y(0.06),Y(0.94),0,EAVE)
    s.roof_gable(X(0.06),X(0.94),Y(0.06),Y(0.94),EAVE,TOTAL,axis='u')
def identity(s):
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.125,1.1,3.55,5.45,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.375,1.1,3.55,5.45,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.625,1.1,3.55,5.45,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.875,1.1,3.55,5.45,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,3.55,5.45,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,3.55,5.45,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,3.55,5.45,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,3.55,5.45,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.125,1.1,3.55,5.45,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.375,1.1,3.55,5.45,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.625,1.1,3.55,5.45,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.875,1.1,3.55,5.45,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.125,1.1,3.55,5.45,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.375,1.1,3.55,5.45,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.625,1.1,3.55,5.45,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.875,1.1,3.55,5.45,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.06),X(0.94),Y(0.06),Y(0.94),0,0.85,mat='trim',off=0.06)
    s.box(X(0.19),X(0.81),Y(0.06)-2.2,Y(0.06),2.9,3.25,mat='roof')
    [s.column(X(0.19+0.62*i/4),Y(0.06)-2.0,0,2.9) for i in range(5)]
    s.steps(((X(0.06),Y(0.06)-2.2),(X(0.94),Y(0.06)-2.2)),0.5,w=2.2,top=0.7)
    s.dormer(X(0.5),Y(0.06)+0.4,'S',EAVE+0.4,w=1.4,h=1.4)
    s.chimney(X(0.78),Y(0.55),EAVE,TOTAL+0.5,w=0.8)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): large front cross-gable dormer plus two smaller dormers breaking the gambrel/gable roof, full porch rebuilt with deck, classical columns, rail and thicker roof, and larger regular sash (assumptive match unchanged; accent now glass).

    # Dutch Colonial front: cross-gable dormer, full porch with rail/pediment, regular sash
    s.walls(X(0.36),X(0.64),Y(0.06)-0.4,Y(0.40),EAVE-1.2,EAVE+1.6)
    s.roof_gable(X(0.36),X(0.64),Y(0.06)-0.4,Y(0.40),EAVE+1.6,TOTAL+0.6,axis='v')
    s.win(((X(0.36),Y(0.06)-0.62),(X(0.64),Y(0.06)-0.62)),0.5,1.6,EAVE-0.6,EAVE+1.3,'rect')
    for f in (0.22,0.78): s.dormer(X(f),Y(0.06)+0.5,'S',EAVE+0.2,w=1.5,h=1.5)
    s.box(X(0.14),X(0.86),Y(0.06)-2.7,Y(0.06),0,0.45,mat='trim')
    s.box(X(0.12),X(0.88),Y(0.06)-2.9,Y(0.06)+0.1,3.15,3.55,mat='roof')
    for i in range(6): s.column(X(0.16+0.136*i),Y(0.06)-2.55,0.45,3.15,r=0.14)
    s.rail(((X(0.14),Y(0.06)-2.55),(X(0.86),Y(0.06)-2.55)),0.45,1.25,n=17)
    for t in (0.20,0.38,0.62,0.80):
        for h in (1.0,4.1): s.win(((X(0.06),Y(0.06)-0.20),(X(0.94),Y(0.06)-0.20)),t,1.35,h,h+1.9,'rect')
    s.win(((X(0.06),Y(0.06)-0.22),(X(0.94),Y(0.06)-0.22)),0.5,1.7,0.45,3.0,'door')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.5m total 10.0m from Section 7/photo proportions; Overture height 4.533267021179199.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
