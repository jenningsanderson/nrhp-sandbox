#!/usr/bin/env python3
"""Northern Pacific Railway Depot (75001304), 701 Main Ave., Fargo.
Evidence read/viewed 2026-12-30: Cass Gilbert Northern Pacific depot: dark brown brick, compact form, heavily bracketed broad hipped/gabled roof originally red tile overhanging platform, articulated arched openings, oriel windows, chimneys; photo viewed.
Match: certain: point-in footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='75001304'; NAME='Northern Pacific Railway Depot'; GERS='5a2af689-f8dd-46a3-840c-9adf2c0b34c8'
ANG=0; EAVE=5.0; TOTAL=9.5
WALL=[0.38, 0.24, 0.18, 1]; ROOF=[0.55, 0.3, 0.22, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-96.789485375,46.874754925)
FOOTPRINTS=[{"gersId": '5a2af689-f8dd-46a3-840c-9adf2c0b34c8', "version": 4, "outline": [[-96.7890458, 46.8748125], [-96.789905, 46.8748581], [-96.7899234, 46.8747039], [-96.7890673, 46.8746452], [-96.7890458, 46.8748125]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000f482f4b97f3258c0e5d022dbf96f47409a7cb3cd8d3258c00212a859fb6f47401756e01a8e3258c08217224cf66f4740f4f52114803258c03ccdb85ff46f4740f482f4b97f3258c0e5d022dbf96f4740',-96.789485375,46.874754925)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.08),X(0.92),Y(0.18),Y(0.82),0,EAVE)
    s.roof_hip(X(0.08),X(0.92),Y(0.18),Y(0.82),EAVE,7.4,min(WD,DP)*0.28)
    s.box(X(0.02),X(0.98),Y(0.0),Y(0.16),3.9,4.25,mat='roof'); s.box(X(0.02),X(0.98),Y(0.84),Y(1.0),3.9,4.25,mat='roof')
def identity(s):
    s.win(((X(0.08),Y(0.18)),(X(0.92),Y(0.18))),0.056,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.18)),(X(0.92),Y(0.18))),0.167,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.18)),(X(0.92),Y(0.18))),0.278,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.18)),(X(0.92),Y(0.18))),0.389,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.18)),(X(0.92),Y(0.18))),0.611,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.18)),(X(0.92),Y(0.18))),0.722,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.18)),(X(0.92),Y(0.18))),0.833,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.18)),(X(0.92),Y(0.18))),0.944,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.82)),(X(0.08),Y(0.82))),0.056,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.82)),(X(0.08),Y(0.82))),0.167,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.82)),(X(0.08),Y(0.82))),0.278,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.82)),(X(0.08),Y(0.82))),0.389,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.82)),(X(0.08),Y(0.82))),0.500,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.82)),(X(0.08),Y(0.82))),0.611,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.82)),(X(0.08),Y(0.82))),0.722,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.82)),(X(0.08),Y(0.82))),0.833,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.82)),(X(0.08),Y(0.82))),0.944,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.18)),(X(0.92),Y(0.82))),0.167,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.18)),(X(0.92),Y(0.82))),0.500,1.3,1.0,3.6,'arch')
    s.win(((X(0.92),Y(0.18)),(X(0.92),Y(0.82))),0.833,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.82)),(X(0.08),Y(0.18))),0.167,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.82)),(X(0.08),Y(0.18))),0.500,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.82)),(X(0.08),Y(0.18))),0.833,1.3,1.0,3.6,'arch')
    s.win(((X(0.08),Y(0.18)),(X(0.92),Y(0.18))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.08),X(0.92),Y(0.18),Y(0.82),0,0.9,mat='trim',off=0.06)
    s.band(X(0.08),X(0.92),Y(0.18),Y(0.82),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.chimney(X(0.25),Y(0.5),7.5,9.8,0.9); s.chimney(X(0.78),Y(0.5),7.5,9.8,0.9); [s.column(X(f),Y(0.03),0,3.9,0.14) for f in (0.1,0.3,0.5,0.7,0.9)]
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): tall central gabled depot volume with arched centre window, four oriel turrets with conical caps, bracketed eaves, extra chimneys, and a regular 9-arch S opening row.
    # tall central gabled depot volume over the long hip, arched centre, oriels
    s.walls(X(0.33),X(0.67),Y(0.18),Y(0.82),4.6,8.1); s.roof_gable(X(0.33),X(0.67),Y(0.18),Y(0.82),8.1,TOTAL,axis='v',over=0.45)
    s.win(((X(0.33),Y(0.17)),(X(0.67),Y(0.17))),0.5,2.6,4.9,7.9,'arch')
    for f in (0.22,0.78):
        s.cyl(X(f),Y(0.15),1.05,2.4,5.1,mat='wall',seg=8); s.cone(X(f),Y(0.15),1.3,5.1,6.2,mat='roof',seg=8)
        s.cyl(X(f),Y(0.85),1.05,2.4,5.1,mat='wall',seg=8); s.cone(X(f),Y(0.85),1.3,5.1,6.2,mat='roof',seg=8)
    s.brackets(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),4.85,n=18); s.brackets(((X(0.92),Y(0.84)),(X(0.08),Y(0.84))),4.85,n=18)
    s.chimney(X(0.42),Y(0.5),8.6,10.1,0.9); s.chimney(X(0.60),Y(0.5),8.6,10.1,0.9)
    for i in range(9): s.win(((X(0.08),Y(0.165)),(X(0.92),Y(0.165))),(i+0.5)/9,1.5,1.1,4.3,'arch')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m, total 9.5m from Section 7/photo proportions; Overture height 6.442138671875.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
