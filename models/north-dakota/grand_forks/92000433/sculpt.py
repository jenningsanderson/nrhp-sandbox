#!/usr/bin/env python3
"""North Dakota Mill and Elevator (92000433), 1823 Mill Rd., Grand Forks.
Evidence read/viewed 2026-12-30: North Dakota Mill and Elevator 11 connected buildings brick/concrete flat roofs, 3-story office, Romanesque power house arched windows 5-story stack, terminal shaped gables, silos; text read. Merged complex footprint, principal masses modelled.
Match: score 90.0 dist 0.0m area 5551m2 evidence ['point-in-footprint', 'dist 0.0m']. Held: held: 11-building mill complex in merged 5551m2 footprint, principal masses only
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-59.08 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='92000433'; NAME='North Dakota Mill and Elevator'; GERS='f86124dd-89cb-4428-b4a8-2fbb77dc37d9'
ANG=-59.08; EAVE=18.0; TOTAL=32.0
WALL=[0.64, 0.52, 0.42, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.38, 0.2, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-97.0567016, 47.9393095)
FOOTPRINTS=[{'gersId': 'f86124dd-89cb-4428-b4a8-2fbb77dc37d9', 'version': 1, 'outline': [[-97.0565386, 47.93977], [-97.0573835, 47.9394334], [-97.0568646, 47.938849], [-97.0560197, 47.9391856], [-97.0565386, 47.93977]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008b7d13549e4358c087e123624af847401ff5d72bac4358c092e2885a3ff8474035536baba34358c0ef703b342cf84740a1dba6d3954358c0e46fd63b37f847408b7d13549e4358c087e123624af84740',-97.0567016,47.9393095)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.03),X(0.55),Y(0.03),Y(0.97),0,14)
    s.box(X(0.03),X(0.55),Y(0.03),Y(0.97),14,14.5,mat='roof')
    s.walls(X(0.55),X(0.97),Y(0.15),Y(0.85),0,10)
    s.box(X(0.55),X(0.97),Y(0.15),Y(0.85),10,10.5,mat='roof')
    [s.cyl(X(0.62+0.07*i),Y(0.5),min(WD,DP)*0.055,0,24,mat='trim',seg=16) for i in range(5)]
    s.cyl(X(0.18),Y(0.82),1.4,0,TOTAL,mat='accent',seg=16)
def identity(s):
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.050,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.150,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.250,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.350,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.450,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.650,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.750,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.850,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.950,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.050,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.150,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.250,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.350,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.450,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.550,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.650,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.750,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.850,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.950,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.050,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.150,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.250,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.350,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.450,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.550,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.650,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.750,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.850,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.950,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.050,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.150,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.250,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.350,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.450,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.550,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.650,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.750,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.850,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.950,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.062,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.188,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.312,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.438,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.562,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.688,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.812,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.938,1.1,0.90,2.80,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.062,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.188,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.312,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.438,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.562,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.688,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.812,1.1,9.30,11.20,'arch')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.938,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.062,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.188,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.312,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.438,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.562,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.688,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.812,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.938,1.1,0.90,2.80,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.062,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.188,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.312,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.438,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.562,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.688,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.812,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.938,1.1,9.30,11.20,'arch')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),0,0.85,mat='trim',off=0.06)
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),EAVE-0.1,n=20)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): merged slabs differentiated into a taller office block with regular windows, powerhouse with five tall arched windows under a gable, terminal block with shaped-gable roof and window rows, and a silo headhouse over the existing silos/stack (11-building merged footprint unchanged, still flagged).

    # differentiated mill masses: office, powerhouse arched windows, terminal gables, silo headhouse
    s.walls(X(0.05),X(0.30),Y(0.05),Y(0.42),10,15.5)
    s.box(X(0.05),X(0.30),Y(0.05),Y(0.42),15.5,16.1,mat='roof')
    for i in range(5):
        t=(i+0.5)/5
        for h in (2.0,6.0,10.5,13.2): s.win(((X(0.05),Y(0.05)-0.20),(X(0.30),Y(0.05)-0.20)),t,1.6,h,h+2.2,'rect')
    s.walls(X(0.32),X(0.58),Y(0.55),Y(0.95),14,19.0)
    s.roof_gable(X(0.32),X(0.58),Y(0.55),Y(0.95),19.0,22.5,axis='u')
    for i in range(5):
        t=(i+0.5)/5
        s.win(((X(0.32),Y(0.55)-0.20),(X(0.58),Y(0.55)-0.20)),t,1.9,3.0,12.5,'arch')
    s.walls(X(0.60),X(0.97),Y(0.15),Y(0.50),10,17.0)
    s.roof_gable(X(0.60),X(0.97),Y(0.15),Y(0.50),17.0,20.5,axis='v')
    for i in range(6):
        t=(i+0.5)/6
        for h in (2.5,7.0,12.0): s.win(((X(0.60),Y(0.15)-0.20),(X(0.97),Y(0.15)-0.20)),t,1.6,h,h+2.6,'rect')
    s.box(X(0.60),X(0.94),Y(0.42),Y(0.58),24,27.5,mat='wall')
    s.roof_gable(X(0.60),X(0.94),Y(0.42),Y(0.58),27.5,29.5,axis='u')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 18.0m total 32.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
