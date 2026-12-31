#!/usr/bin/env python3
"""1916 Buffalo High School (01000501), 303 Pearl St. N, Buffalo.
Evidence read/viewed 2026-12-30: 1916 Classical Revival 2-story brick school, concrete foundation, hipped asphalt/wood-shingle roof, symmetrical 5-bay front, central round-arch entry, tall rectangular sash; photo viewed (gazebo at left is not the school).
Match: certain: named footprint, score 54.3, dist 10.7m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='01000501'; NAME='1916 Buffalo High School'; GERS='df9871d5-21d4-4c63-abc3-80380b0e866b'
ANG=0; EAVE=7.0; TOTAL=10.5
WALL=[0.48, 0.3, 0.24, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE='brick'
ANCHOR=(-97.5504222125,46.9209798125)
FOOTPRINTS=[{"gersId": 'df9871d5-21d4-4c63-abc3-80380b0e866b', "version": 1, "outline": [[-97.5502739, 46.9210796], [-97.550547, 46.9210944], [-97.550563, 46.9209568], [-97.5504702, 46.9209518], [-97.5504721, 46.920936], [-97.5503817, 46.920931], [-97.5503799, 46.9209469], [-97.5502899, 46.920942], [-97.5502739, 46.9210796]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000e91505b0376358c0a281b3efe57547404cfa7b293c6358c0ae43da6be6754740cfd8976c3c6358c0b08394e9e17547400c9b5ce73a6358c09e18a3bfe175474011b754ef3a6358c0c2da183be175474048742a74396358c0b16f2711e17547400cb89d6c396358c0216d8896e17547406cf420f3376358c0a4c16d6de1754740e91505b0376358c0a281b3efe5754740',-97.5504222125,46.9209798125)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.08),X(0.92),Y(0.08),Y(0.92),0,EAVE)
    s.roof_hip(X(0.08),X(0.92),Y(0.08),Y(0.92),EAVE,8.9,min(WD,DP)*0.28)
    s.cyl(X(0.5),Y(0.5),1.7,8.85,9.8,mat='wall',seg=8); s.cone(X(0.5),Y(0.5),2.05,9.8,TOTAL,mat='roof',seg=8)
def identity(s):
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.100,1.1,1.2,3.4,'arch')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.300,1.1,1.2,3.4,'arch')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.700,1.1,1.2,3.4,'arch')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.900,1.1,1.2,3.4,'arch')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.100,1.1,4.2,6.4,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.300,1.1,4.2,6.4,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.500,1.1,4.2,6.4,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.700,1.1,4.2,6.4,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.900,1.1,4.2,6.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.100,1.1,1.2,3.4,'arch')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.300,1.1,1.2,3.4,'arch')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.500,1.1,1.2,3.4,'arch')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.700,1.1,1.2,3.4,'arch')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.900,1.1,1.2,3.4,'arch')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.100,1.1,4.2,6.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.300,1.1,4.2,6.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.500,1.1,4.2,6.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.700,1.1,4.2,6.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.900,1.1,4.2,6.4,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.125,1.1,1.2,3.4,'arch')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.375,1.1,1.2,3.4,'arch')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.625,1.1,1.2,3.4,'arch')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.875,1.1,1.2,3.4,'arch')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.125,1.1,4.2,6.4,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.375,1.1,4.2,6.4,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.625,1.1,4.2,6.4,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.875,1.1,4.2,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.125,1.1,1.2,3.4,'arch')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.375,1.1,1.2,3.4,'arch')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.625,1.1,1.2,3.4,'arch')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.875,1.1,1.2,3.4,'arch')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.125,1.1,4.2,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.375,1.1,4.2,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.625,1.1,4.2,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.875,1.1,4.2,6.4,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),0,0.9,mat='trim',off=0.06)
    s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.steps(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.5,w=3.0,top=0.8,n=4); s.chimney(X(0.82),Y(0.6),8.0,9.6,0.7)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): steeper hipped roof, enlarged domed cupola with louver panels, 5-bay S-front pilasters/entablature and round-arch entry surround.
    # 5-bay front pilasters + entablature + arched entry surround (S)
    for f in (0.08,0.248,0.416,0.584,0.752,0.92): s.box(X(f)-0.22,X(f)+0.22,Y(0.055),Y(0.085),0.9,EAVE,mat='trim')
    s.seg((X(0.08),Y(0.06)),(X(0.92),Y(0.06)),6.55,7.0,'trim')
    s.win(((X(0.08),Y(0.07)),(X(0.92),Y(0.07))),0.5,2.3,0.1,3.9,'arch')
    for a in (0,90,180,270): s.box(X(0.5)+1.55*math.cos(math.radians(a))-0.3,X(0.5)+1.55*math.cos(math.radians(a))+0.3,Y(0.5)+1.55*math.sin(math.radians(a))-0.3,Y(0.5)+1.55*math.sin(math.radians(a))+0.3,9.0,9.7,mat='accent')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 10.5m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
