#!/usr/bin/env python3
"""Beare, Harriet and Thomas, House (95000469), 420 Reeves Dr., Grand Forks.
Evidence read/viewed 2026-12-30: 2.5-story Queen Anne Beare House frame light siding, rounded turrets conical roofs front corners, classical porch and porte-cochere; photo viewed.
Match: score 32.6 dist 7.4m area 324m2 evidence ['dist 7.4m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (89.33 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='95000469'; NAME='Beare, Harriet and Thomas, House'; GERS='d723b1a9-f4a0-4142-baaf-dbec50f7a110'
ANG=89.33; EAVE=7.5; TOTAL=12.0
WALL=[0.72, 0.78, 0.82, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='siding'
ANCHOR=(-97.02721996, 47.91765607)
FOOTPRINTS=[{'gersId': 'd723b1a9-f4a0-4142-baaf-dbec50f7a110', 'version': 4, 'outline': [[-97.0270849, 47.9177726], [-97.0271948, 47.9177735], [-97.0271961, 47.9177006], [-97.0273731, 47.917702], [-97.0273746, 47.9176158], [-97.0273103, 47.9176152], [-97.0273109, 47.9175811], [-97.0271339, 47.9175797], [-97.0271333, 47.9176103], [-97.0270877, 47.9176099], [-97.0270849, 47.9177726]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000caed4dc2bb4158c01b15939279f54740c327428fbd4158c057d11f9a79f547400a05b694bd4158c08242983677f5474092521a7bc04158c0a5bc564277f547406eef6481c04158c07da53d6f74f547400356b373bf4158c00028356a74f54740c2943776bf4158c0bff6274c73f547403a47d38fbc4158c09b7c694073f547407c084f8dbc4158c0837c1a4174f54740ed670ccebb4158c0307ebf3d74f54740caed4dc2bb4158c01b15939279f54740',-97.02721996,47.91765607)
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
    s.roof_hip(X(0.06),X(0.94),Y(0.06),Y(0.94),EAVE,TOTAL,min(WD,DP)*0.32)
def identity(s):
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.125,1.1,4.05,5.95,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.375,1.1,4.05,5.95,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.625,1.1,4.05,5.95,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.875,1.1,4.05,5.95,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,4.05,5.95,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,4.05,5.95,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,4.05,5.95,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,4.05,5.95,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.100,1.1,4.05,5.95,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.300,1.1,4.05,5.95,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.500,1.1,4.05,5.95,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.700,1.1,4.05,5.95,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.900,1.1,4.05,5.95,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.1,4.05,5.95,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.1,4.05,5.95,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.1,4.05,5.95,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.1,4.05,5.95,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.1,4.05,5.95,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.06),X(0.94),Y(0.06),Y(0.94),0,0.85,mat='trim',off=0.06)
    s.box(X(0.19),X(0.81),Y(0.06)-2.2,Y(0.06),2.9,3.25,mat='roof')
    [s.column(X(0.19+0.62*i/4),Y(0.06)-2.0,0,2.9) for i in range(5)]
    s.steps(((X(0.06),Y(0.06)-2.2),(X(0.94),Y(0.06)-2.2)),0.5,w=2.2,top=0.7)
    s.dormer(X(0.5),Y(0.06)+0.4,'S',EAVE+0.4,w=1.4,h=1.4)
    s.chimney(X(0.78),Y(0.55),EAVE,TOTAL+0.5,w=0.8)
    s.cyl(X(0.10),Y(0.06),1.7,0,EAVE,mat='wall',seg=14); s.cone(X(0.10),Y(0.06),1.95,EAVE,TOTAL-0.5,mat='roof',seg=14)
    s.cyl(X(0.90),Y(0.06),1.7,0,EAVE,mat='wall',seg=14); s.cone(X(0.90),Y(0.06),1.95,EAVE,TOTAL-0.5,mat='roof',seg=14)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): two Queen Anne front cross-gables over the hip roof, larger regular sash, wraparound porch with hipped roof/columns/rail and a porte-cochere extension beside the existing conical turrets (accent now glass).

    # Queen Anne cross-gables, larger sash, porch/porte-cochere
    for (a,b) in ((0.14,0.44),(0.56,0.86)):
        s.walls(X(a),X(b),Y(0.06)-0.3,Y(0.44),EAVE-1.0,EAVE+1.6)
        s.roof_gable(X(a),X(b),Y(0.06)-0.3,Y(0.44),EAVE+1.6,TOTAL+0.9,axis='v')
        s.win(((X(a),Y(0.06)-0.52),(X(b),Y(0.06)-0.52)),0.5,1.3,EAVE+0.0,EAVE+1.35,'rect')
    for t in (0.24,0.42,0.58,0.76):
        for h in (1.1,4.4): s.win(((X(0.06),Y(0.06)-0.20),(X(0.94),Y(0.06)-0.20)),t,1.35,h,h+2.0,'rect')
    s.box(X(0.08),X(0.92),Y(0.06)-3.0,Y(0.06),0,0.45,mat='trim')
    s.roof_hip(X(0.08),X(0.92),Y(0.06)-3.1,Y(0.06)+0.2,3.2,4.15,1.7)
    for i in range(7): s.column(X(0.11+0.13*i),Y(0.06)-2.8,0.45,3.2,r=0.15)
    s.rail(((X(0.08),Y(0.06)-2.8),(X(0.62),Y(0.06)-2.8)),0.45,1.3,n=15)
    s.box(X(0.70),X(0.98),Y(0.06)-5.2,Y(0.06)-2.6,3.2,3.65,mat='roof')
    for f in (0.72,0.96): s.column(X(f),Y(0.06)-4.9,0,3.2,r=0.17)
    s.win(((X(0.06),Y(0.06)-0.22),(X(0.94),Y(0.06)-0.22)),0.5,1.7,0.45,3.0,'door')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m total 12.0m from Section 7/photo proportions; Overture height 6.864790439605713.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
