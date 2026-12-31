#!/usr/bin/env python3
"""St. Stephen's Episcopal Church (92001609), Jct. of 3rd Ave. and 5th St., SE corner, Casselton.
Evidence read/viewed 2026-12-30: St Stephen Episcopal: one-story local split-fieldstone Gothic Revival, steep gabled nave/transept, remarkable stone entry tower with hipped roof and soaring detached turret/spire, pointed-arch entries/windows, round windows, buttresses, iron cross/cresting; photo viewed.
Match: certain: point-in footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='92001609'; NAME="St. Stephen's Episcopal Church"; GERS='96b4773c-603e-44e0-9516-15a64eb43f4b'
ANG=0; EAVE=5.0; TOTAL=14.5
WALL=[0.50, 0.46, 0.40, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE='stone'
ANCHOR=(-97.20981236666667,46.90274815)
FOOTPRINTS=[{"gersId": '96b4773c-603e-44e0-9516-15a64eb43f4b', "version": 2, "outline": [[-97.2097458, 46.9027939], [-97.2098972, 46.9028028], [-97.2099084, 46.9027143], [-97.2097866, 46.9027071], [-97.2097829, 46.9027363], [-97.2097533, 46.9027345], [-97.2097458, 46.9027939]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000004bdea5796c4d58c09fc321c08e7347406861aaf46e4d58c05e5eca0a8f734740f749a4236f4d58c0d61066248c734740e688c6246d4d58c0fa2e00e88b734740a4b041156d4d58c0beb4f2dc8c73474099ee1a996c4d58c0473cd9cd8c7347404bdea5796c4d58c09fc321c08e734740',-97.20981236666667,46.90274815)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.94),Y(0.28),Y(0.88),0,EAVE)
    s.roof_gable(X(0.06),X(0.94),Y(0.28),Y(0.88),EAVE,9.28,axis='u')
    s.walls(X(0.40),X(0.64),Y(0.02),Y(0.34),0,8.5); s.pyramid(X(0.52),Y(0.18),WD*0.15,DP*0.18,8.5,10.2); s.cyl(X(0.52),Y(0.18),0.85,8.5,11.0,mat='wall',seg=8); s.cone(X(0.52),Y(0.18),1.0,11.0,TOTAL,mat='roof',seg=8)
def identity(s):
    s.win(((X(0.06),Y(0.28)),(X(0.94),Y(0.28))),0.125,1.0,1.2,4.2,'gothic')
    s.win(((X(0.06),Y(0.28)),(X(0.94),Y(0.28))),0.875,1.0,1.2,4.2,'gothic')
    s.win(((X(0.94),Y(0.88)),(X(0.06),Y(0.88))),0.125,1.0,1.2,4.2,'gothic')
    s.win(((X(0.94),Y(0.88)),(X(0.06),Y(0.88))),0.375,1.0,1.2,4.2,'gothic')
    s.win(((X(0.94),Y(0.88)),(X(0.06),Y(0.88))),0.625,1.0,1.2,4.2,'gothic')
    s.win(((X(0.94),Y(0.88)),(X(0.06),Y(0.88))),0.875,1.0,1.2,4.2,'gothic')
    s.win(((X(0.94),Y(0.28)),(X(0.94),Y(0.88))),0.125,1.0,1.2,4.2,'gothic')
    s.win(((X(0.94),Y(0.28)),(X(0.94),Y(0.88))),0.375,1.0,1.2,4.2,'gothic')
    s.win(((X(0.94),Y(0.28)),(X(0.94),Y(0.88))),0.625,1.0,1.2,4.2,'gothic')
    s.win(((X(0.94),Y(0.28)),(X(0.94),Y(0.88))),0.875,1.0,1.2,4.2,'gothic')
    s.win(((X(0.06),Y(0.88)),(X(0.06),Y(0.28))),0.125,1.0,1.2,4.2,'gothic')
    s.win(((X(0.06),Y(0.88)),(X(0.06),Y(0.28))),0.375,1.0,1.2,4.2,'gothic')
    s.win(((X(0.06),Y(0.88)),(X(0.06),Y(0.28))),0.625,1.0,1.2,4.2,'gothic')
    s.win(((X(0.06),Y(0.88)),(X(0.06),Y(0.28))),0.875,1.0,1.2,4.2,'gothic')
    s.win(((X(0.06),Y(0.28)),(X(0.94),Y(0.28))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.06),X(0.94),Y(0.28),Y(0.88),0,0.9,mat='trim',off=0.06)
    s.band(X(0.06),X(0.94),Y(0.28),Y(0.88),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.win(((X(0.40),Y(0.02)),(X(0.64),Y(0.02))),0.5,1.2,0.2,3.2,'gothic'); s.win(((X(0.40),Y(0.02)),(X(0.64),Y(0.02))),0.5,1.0,5.2,7.8,'gothic')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): darker split-fieldstone wall tone, stepped buttresses on both nave sides, ridge cresting with gable cross, and regular pointed-arch S windows.
    # stepped buttresses (S/N nave), ridge cresting + gable cross, regular pointed S windows
    for f in (0.10,0.34,0.66,0.90):
        s.box(X(f)-0.35,X(f)+0.35,Y(0.20),Y(0.30),0,4.4,mat='wall'); s.pyramid(X(f),Y(0.25),0.42,0.35,4.4,5.1,mat='trim')
        s.box(X(f)-0.35,X(f)+0.35,Y(0.86),Y(0.96),0,4.4,mat='wall'); s.pyramid(X(f),Y(0.91),0.42,0.35,4.4,5.1,mat='trim')
    for i in range(11): s.box(X(0.12+0.075*i)-0.09,X(0.12+0.075*i)+0.09,Y(0.565),Y(0.595),9.28,9.62,mat='accent')
    s.box(X(0.925),X(0.955),Y(0.565),Y(0.595),9.28,10.35,mat='accent'); s.box(X(0.925),X(0.955),Y(0.50),Y(0.66),9.85,10.05,mat='accent')
    for i in range(4): s.win(((X(0.06),Y(0.265)),(X(0.94),Y(0.265))),0.16+0.23*i,0.95,1.55,4.45,'gothic')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m, total 14.5m from Section 7/photo proportions; Overture height 5.1025800704956055.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
