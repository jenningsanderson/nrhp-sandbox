#!/usr/bin/env python3
"""Kelly, J. Nelson, House (94000058), 521 S. 5th St., Grand Forks.
Evidence read/viewed 2026-12-30: 2-story Kelly House Colonial Revival/Queen Anne wood, bay windows polygonal/oriel, porches, leaded glass; text read.
Match: score 33.6 dist 6.4m area 218m2 evidence ['dist 6.4m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (52.35 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='94000058'; NAME='Kelly, J. Nelson, House'; GERS='8731ad97-9e97-45ef-9104-d38506dc7bbf'
ANG=52.35; EAVE=7.0; TOTAL=11.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='siding'
ANCHOR=(-97.0248451, 47.91961905)
FOOTPRINTS=[{'gersId': '8731ad97-9e97-45ef-9104-d38506dc7bbf', 'version': 5, 'outline': [[-97.0248358, 47.9197163], [-97.0249828, 47.9195877], [-97.0248544, 47.9195218], [-97.0247074, 47.9196504], [-97.0248358, 47.9197163]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004831e5e8964158c08f0c8343b9f547409a3d7551994158c0e5a6bc0cb5f5474059cae836974158c0c27aede3b2f5474007be58ce944158c06de0b31ab7f547404831e5e8964158c08f0c8343b9f54740',-97.0248451,47.91961905)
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
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): large front gable dormer with triple window, polygonal bay with conical cap, oriel bay with hipped cap, and shuttered leaded-glass sash (accent now glass).

    # front gable dormer, polygonal bay, oriel, leaded-glass sash with shutters
    s.walls(X(0.34),X(0.66),Y(0.06)-0.3,Y(0.44),EAVE-0.8,EAVE+2.0)
    s.roof_gable(X(0.34),X(0.66),Y(0.06)-0.3,Y(0.44),EAVE+2.0,TOTAL+1.3,axis='v')
    for t in (0.30,0.5,0.70): s.win(((X(0.34),Y(0.06)-0.52),(X(0.66),Y(0.06)-0.52)),t,1.0,EAVE+0.2,EAVE+1.7,'rect')
    s.cyl(X(0.24),Y(0.06),1.8,0,EAVE-0.3,mat='wall',seg=8)
    s.cone(X(0.24),Y(0.06),2.05,EAVE-0.3,EAVE+1.2,mat='roof',seg=8)
    s.box(X(0.66),X(0.86),Y(0.06)-1.15,Y(0.06)+0.2,3.7,6.5,mat='wall')
    s.roof_hip(X(0.66),X(0.86),Y(0.06)-1.15,Y(0.06)+0.2,6.5,7.6,0.8)
    for t in (0.44,0.60,0.76):
        for h in (1.1,4.3):
            s.win(((X(0.06),Y(0.06)-0.20),(X(0.94),Y(0.06)-0.20)),t,1.3,h,h+2.0,'rect')
            for dt in (-0.05,0.05): s.seg((X(0.06+0.88*(t+dt))-0.3,Y(0.06)-0.24),(X(0.06+0.88*(t+dt))+0.3,Y(0.06)-0.24),h,h+2.0,'accent')
    s.win(((X(0.66),Y(0.06)-1.35),(X(0.86),Y(0.06)-1.35)),0.5,1.8,4.2,6.1,'rect')
    s.win(((X(0.06),Y(0.06)-0.22),(X(0.94),Y(0.06)-0.22)),0.52,1.6,0.15,3.0,'door')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m total 11.0m from Section 7/photo proportions; Overture height 7.657345294952393.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
