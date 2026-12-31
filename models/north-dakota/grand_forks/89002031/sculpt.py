#!/usr/bin/env python3
"""Great Northern Freight Warehouse and Depot (89002031), 899 Second Ave. N., Grand Forks.
Evidence read/viewed 2026-12-30: Great Northern Freight Warehouse and Depot brick stone/concrete foundation asphalt roof, long warehouse/depot rehabilitated apartments; text read, Photos PDF near-empty substitute text.
Match: score 90.0 dist 0.0m area 1179m2 evidence ['point-in-footprint', 'dist 0.0m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (33.79 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='89002031'; NAME='Great Northern Freight Warehouse and Depot'; GERS='19bae541-b7e7-4c0e-97bc-3189888faaf2'
ANG=33.79; EAVE=6.0; TOTAL=8.5
WALL=[0.48, 0.26, 0.18, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.03798825, 47.92082265)
FOOTPRINTS=[{'gersId': '19bae541-b7e7-4c0e-97bc-3189888faaf2', 'version': 2, 'outline': [[-97.0382141, 47.9206047], [-97.0376021, 47.9208811], [-97.0377624, 47.9210406], [-97.0383744, 47.9207642], [-97.0382141, 47.9206047]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c06f8d19724258c09e85f35fd6f54740b370a312684258c09400906edff547402f41fcb26a4258c0e4a48ba8e4f547403b40e6b9744258c0ef29ef99dbf54740c06f8d19724258c09e85f35fd6f54740',-97.03798825,47.92082265)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.02),X(0.98),Y(0.06),Y(0.94),0,EAVE)
    s.roof_gable(X(0.02),X(0.98),Y(0.06),Y(0.94),EAVE,TOTAL,axis='u')
    s.walls(X(0.08),X(0.30),Y(0.02),Y(0.98),0,EAVE+0.6)
    s.roof_gable(X(0.08),X(0.30),Y(0.02),Y(0.98),EAVE+0.6,TOTAL+0.4,axis='v')
def identity(s):
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.050,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.150,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.250,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.350,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.450,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.650,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.750,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.850,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.950,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.050,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.150,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.250,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.350,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.450,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.550,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.650,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.750,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.850,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.950,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.050,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.150,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.250,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.350,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.450,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.550,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.650,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.750,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.850,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.950,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.050,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.150,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.250,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.350,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.450,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.550,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.650,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.750,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.850,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.94)),(X(0.02),Y(0.94))),0.950,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.06)),(X(0.98),Y(0.94))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.06)),(X(0.98),Y(0.94))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.06)),(X(0.98),Y(0.94))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.06)),(X(0.98),Y(0.94))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.06)),(X(0.98),Y(0.94))),0.125,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.06)),(X(0.98),Y(0.94))),0.375,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.06)),(X(0.98),Y(0.94))),0.625,1.1,3.30,5.20,'rect')
    s.win(((X(0.98),Y(0.06)),(X(0.98),Y(0.94))),0.875,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.94)),(X(0.02),Y(0.06))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.94)),(X(0.02),Y(0.06))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.94)),(X(0.02),Y(0.06))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.94)),(X(0.02),Y(0.06))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.94)),(X(0.02),Y(0.06))),0.125,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.94)),(X(0.02),Y(0.06))),0.375,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.94)),(X(0.02),Y(0.06))),0.625,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.94)),(X(0.02),Y(0.06))),0.875,1.1,3.30,5.20,'rect')
    s.win(((X(0.02),Y(0.06)),(X(0.98),Y(0.06))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.02),X(0.98),Y(0.06),Y(0.94),0,0.85,mat='trim',off=0.06)
    s.chimney(X(0.72),Y(0.5),EAVE,TOTAL+1.2,w=0.9)
    s.box(X(0.02),X(0.98),Y(0.06)-1.8,Y(0.06),0,0.45,mat='trim')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): fourteen-bay depot rhythm of larger rectangular windows alternating with loading doors, raised platform, sign band, eaves band and roof dormers (Photos PDF not digitized; text evidence only, accent now glass).

    # warehouse/depot: regular larger openings, loading doors, platform, sign band (text evidence)
    for i in range(14):
        t=(i+0.5)/14
        if i%4==3: s.win(((X(0.02),Y(0.06)-0.20),(X(0.98),Y(0.06)-0.20)),t,2.8,0.45,4.3,'door')
        else: s.win(((X(0.02),Y(0.06)-0.20),(X(0.98),Y(0.06)-0.20)),t,1.6,1.2,4.4,'rect')
    s.box(X(0.02),X(0.98),Y(0.06)-2.8,Y(0.06),0,0.5,mat='trim')
    s.seg((X(0.30),Y(0.06)-0.26),(X(0.70),Y(0.06)-0.26),4.7,5.6,'trim')
    s.band(X(0.02),X(0.98),Y(0.06),Y(0.94),EAVE-0.25,EAVE+0.4,mat='trim',off=0.24)
    for f in (0.14,0.86): s.dormer(X(f),Y(0.14),'S',EAVE+0.5,w=1.6,h=1.4)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m total 8.5m from Section 7/photo proportions; Overture height 6.021188259124756.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
