#!/usr/bin/env python3
"""Clifford, George B., House (86002655), 406 Reeves Dr., Grand Forks.
Evidence read/viewed 2026-12-30: 2-story Queen Anne Clifford House 32x48ft frame, complicated hipped wood shingle roof, attic dormer, full porch classical columns, shutters; photo viewed.
Match: score 31.5 dist 8.5m area 273m2 evidence ['dist 8.5m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (178.86 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='86002655'; NAME='Clifford, George B., House'; GERS='43fc1663-b6f3-4ced-9408-caf29ee2053b'
ANG=178.86; EAVE=7.0; TOTAL=11.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='siding'
ANCHOR=(-97.02721577, 47.91817422)
FOOTPRINTS=[{'gersId': '43fc1663-b6f3-4ced-9408-caf29ee2053b', 'version': 4, 'outline': [[-97.0270753, 47.9182547], [-97.0273445, 47.9182583], [-97.0273489, 47.9181128], [-97.0272245, 47.9181111], [-97.0272231, 47.9181552], [-97.0270783, 47.9181532], [-97.0270753, 47.9182547]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000e2010a9abb4158c0fbf2b85e89f547406e4e2503c04158c0e9e3eb7c89f5474039c59915c04158c0fe0461b884f547409949d40bbe4158c01b4c1eaa84f54740870cf505be4158c080530e1c86f547409a3b9fa6bb4158c0df5b470b86f54740e2010a9abb4158c0fbf2b85e89f54740',-97.02721577,47.91817422)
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
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.125,1.1,3.80,5.70,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.375,1.1,3.80,5.70,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.625,1.1,3.80,5.70,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.875,1.1,3.80,5.70,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,3.80,5.70,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,3.80,5.70,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,3.80,5.70,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,3.80,5.70,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.100,1.1,3.80,5.70,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.300,1.1,3.80,5.70,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.500,1.1,3.80,5.70,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.700,1.1,3.80,5.70,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.900,1.1,3.80,5.70,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.1,3.80,5.70,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.1,3.80,5.70,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.1,3.80,5.70,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.1,3.80,5.70,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.1,3.80,5.70,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.06),X(0.94),Y(0.06),Y(0.94),0,0.85,mat='trim',off=0.06)
    s.box(X(0.19),X(0.81),Y(0.06)-2.2,Y(0.06),2.9,3.25,mat='roof')
    [s.column(X(0.19+0.62*i/4),Y(0.06)-2.0,0,2.9) for i in range(5)]
    s.steps(((X(0.06),Y(0.06)-2.2),(X(0.94),Y(0.06)-2.2)),0.5,w=2.2,top=0.7)
    s.dormer(X(0.5),Y(0.06)+0.4,'S',EAVE+0.4,w=1.4,h=1.4)
    s.chimney(X(0.78),Y(0.55),EAVE,TOTAL+0.5,w=0.8)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): large front cross-gable dormer with triple attic window, shuttered regular sash, and classical full porch with deck, columns, rail and pedimented entry (accent now glass).

    # Queen Anne front gable/dormer, shutters, classical porch detail
    s.walls(X(0.32),X(0.68),Y(0.06)-0.3,Y(0.42),EAVE-0.8,EAVE+1.7)
    s.roof_gable(X(0.32),X(0.68),Y(0.06)-0.3,Y(0.42),EAVE+1.7,TOTAL+0.8,axis='v')
    for t in (0.28,0.5,0.72): s.win(((X(0.32),Y(0.06)-0.52),(X(0.68),Y(0.06)-0.52)),t,1.0,EAVE+0.1,EAVE+1.45,'rect')
    for t in (0.22,0.42,0.62,0.82):
        for h in (1.1,4.3):
            s.win(((X(0.06),Y(0.06)-0.20),(X(0.94),Y(0.06)-0.20)),t,1.25,h,h+1.95,'rect')
            for dt in (-0.045,0.045): s.seg((X(0.06+0.88*(t+dt))-0.28,Y(0.06)-0.24),(X(0.06+0.88*(t+dt))+0.28,Y(0.06)-0.24),h,h+1.95,'accent')
    s.box(X(0.12),X(0.88),Y(0.06)-2.8,Y(0.06),0,0.45,mat='trim')
    s.box(X(0.10),X(0.90),Y(0.06)-3.0,Y(0.06)+0.1,3.15,3.6,mat='roof')
    for i in range(6): s.column(X(0.14+0.144*i),Y(0.06)-2.6,0.45,3.15,r=0.15)
    s.rail(((X(0.12),Y(0.06)-2.6),(X(0.88),Y(0.06)-2.6)),0.45,1.3,n=19)
    s.roof_gable(X(0.40),X(0.60),Y(0.06)-3.1,Y(0.06)-1.2,3.6,4.7,axis='v')
    s.win(((X(0.06),Y(0.06)-0.22),(X(0.94),Y(0.06)-0.22)),0.52,1.7,0.45,3.0,'door')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m total 11.0m from Section 7/photo proportions; Overture height 6.53062629699707.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
