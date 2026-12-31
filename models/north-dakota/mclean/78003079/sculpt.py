#!/usr/bin/env python3
"""Soo Line Depot (78003079), 1st St. and McLean Ave., Wilton.
Evidence read/viewed 2026-12-30: 1.5-story frame depot 20x92ft, clapboard Soo Line maroon base/yellow upper, black shingle combination hip/gable roof, overhanging eaves on large brackets, gabled dormer SE end, broad low pagoda-like tower square-to-octagonal with shallow conical flared roof, pentagonal agent window, freight doors. Photo viewed.
Match: assumptive: nearest footprint 8.6m, score 31.4, long NW-SE outline fits 92ft depot+platform; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='78003079'; NAME='Soo Line Depot'; GERS='eaddb6b6-494b-41af-9a8e-7739e636fe93'
ANG=-66; EAVE=3.8; TOTAL=9.8
WALL=[0.85, 0.68, 0.28, 1]; ROOF=[0.22, 0.2, 0.19, 1]; ACCENT=[0.42, 0.16, 0.16, 1]; TEXTURE='wood'
ANCHOR=(-100.78346930000001,47.159225625000005)
FOOTPRINTS=[
 {"gersId": 'eaddb6b6-494b-41af-9a8e-7739e636fe93', "version": 1, "outline": [[-100.7834931, 47.1593709], [-100.7836121, 47.1593348], [-100.7834455, 47.1590804], [-100.7833265, 47.1591164], [-100.7834931, 47.1593709]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000011493ec0243259c090b7014466944740fe8f5db3263259c0af8e2d1565944740b22c98f8233259c0a1b71dbf5c944740c5e57805223259c0ee201bed5d94474011493ec0243259c090b7014466944740',-100.78346930000001,47.159225625000005)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.03),X(0.97),Y(0.18),Y(0.82),0,EAVE)
    s.roof_hip(X(0.03),X(0.97),Y(0.10),Y(0.90),EAVE,6.4,4.5)
    s.walls(X(0.52),X(0.70),Y(0.22),Y(0.78),EAVE,7.6)
    s.cone(X(0.61),Y(0.5),2.9,7.6,TOTAL,seg=8)

def identity(s):
    s.win(((X(0.03),Y(0.18)),(X(0.97),Y(0.18))),0.083,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.03),Y(0.18)),(X(0.97),Y(0.18))),0.250,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.03),Y(0.18)),(X(0.97),Y(0.18))),0.417,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.03),Y(0.18)),(X(0.97),Y(0.18))),0.583,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.03),Y(0.18)),(X(0.97),Y(0.18))),0.750,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.03),Y(0.18)),(X(0.97),Y(0.18))),0.917,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.97),Y(0.82)),(X(0.03),Y(0.82))),0.083,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.97),Y(0.82)),(X(0.03),Y(0.82))),0.250,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.97),Y(0.82)),(X(0.03),Y(0.82))),0.417,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.97),Y(0.82)),(X(0.03),Y(0.82))),0.583,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.97),Y(0.82)),(X(0.03),Y(0.82))),0.750,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.97),Y(0.82)),(X(0.03),Y(0.82))),0.917,0.95,1.1,2.8,"rect",mat='roof')
    s.win(((X(0.03),Y(0.18)),(X(0.97),Y(0.18))),0.61,1.5,1.0,3.0,"arch",mat='roof')
    s.win(((X(0.03),Y(0.18)),(X(0.97),Y(0.18))),0.30,1.6,0.1,3.1,"door")
    s.win(((X(0.97),Y(0.18)),(X(0.97),Y(0.82))),0.5,1.1,0.15,2.5,"door")

def finish(s):
    s.band(X(0.03),X(0.97),Y(0.18),Y(0.82),0,1.0,mat='accent',off=0.06)
    s.brackets(((X(0.03),Y(0.1)),(X(0.97),Y(0.1))),EAVE,n=12)
    s.brackets(((X(0.97),Y(0.9)),(X(0.03),Y(0.9))),EAVE,n=12)
    s.dormer(X(0.86),Y(0.16),'S',4.6,w=2.2,h=1.9,depth=1.8)
    s.box(X(0.94),X(0.99),Y(0.08),Y(0.30),3.4,4.3,mat='accent')

def stage5_fix(s):
    # Stage-5 fix: square-to-octagonal pagoda tower, flared shallow cone, pentagonal agent window, big brackets/freight doors
    s.cyl(X(0.61),Y(0.5),2.65,6.1,7.8,mat='wall',seg=8)
    s.cone(X(0.61),Y(0.5),3.7,7.8,9.35,mat='roof',seg=8)
    s.cyl(X(0.61),Y(0.5),0.16,9.35,TOTAL,mat='trim',seg=8)
    for seg in (((X(0.03),Y(0.18)),(X(0.97),Y(0.18))),((X(0.97),Y(0.82)),(X(0.03),Y(0.82)))):
        s.win(seg,0.61,1.7,1.15,3.25,"disc",mat='roof')
        s.win(seg,0.14,2.3,0.1,3.2,"door"); s.win(seg,0.88,2.3,0.1,3.2,"door")
    for i in range(11):
        f=0.06+i*0.088
        s.box(X(f)-0.13,X(f)+0.13,Y(0.055),Y(0.16),3.0,3.85,mat='trim')
        s.box(X(f)-0.13,X(f)+0.13,Y(0.84),Y(0.945),3.0,3.85,mat='trim')
    s.band(X(0.03),X(0.97),Y(0.18),Y(0.82),3.55,3.85,mat='trim',off=0.10)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m, total 9.8m from Section 7/photo proportions; Overture height null.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
