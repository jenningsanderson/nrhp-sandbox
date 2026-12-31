#!/usr/bin/env python3
"""Northern Pacific Depot and Freight House (82001333), 202 N. 3rd St., Grand Forks.
Evidence read/viewed 2026-12-30: 1-story Tudor Revival Northern Pacific depot/freight house, brick stucco half-timbered gables, shingled gable roof, long low platform form, chimney; photo viewed.
Match: score 90.0 dist 0.0m area 808m2 evidence ['point-in-footprint', 'dist 0.0m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-38.4 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001333'; NAME='Northern Pacific Depot and Freight House'; GERS='8572d0b4-53bc-4a19-ad3c-df8e41dae65d'
ANG=-38.4; EAVE=4.2; TOTAL=7.3
WALL=[0.38, 0.2, 0.15, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.03335548, 47.92712482)
FOOTPRINTS=[{'gersId': '8572d0b4-53bc-4a19-ad3c-df8e41dae65d', 'version': 5, 'outline': [[-97.0329148, 47.9269506], [-97.0337068, 47.9273741], [-97.0337961, 47.9272991], [-97.0330042, 47.9268755], [-97.0329148, 47.9269506]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007b63ad461b4258c0f8003851a6f64740c8e99040284258c02754cb31b4f64740df0e1eb7294258c01c0ea6bcb1f647405ce8a5bd1c4258c059fb3bdba3f647407b63ad461b4258c0f8003851a6f64740',-97.03335548,47.92712482)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.02),X(0.98),Y(0.08),Y(0.92),0,EAVE)
    s.roof_gable(X(0.02),X(0.98),Y(0.08),Y(0.92),EAVE,TOTAL,axis='u')
    s.walls(X(0.08),X(0.30),Y(0.02),Y(0.98),0,EAVE+0.6)
    s.roof_gable(X(0.08),X(0.30),Y(0.02),Y(0.98),EAVE+0.6,TOTAL+0.4,axis='v')
def identity(s):
    s.win(((X(0.02),Y(0.08)),(X(0.98),Y(0.08))),0.056,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.08)),(X(0.98),Y(0.08))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.08)),(X(0.98),Y(0.08))),0.278,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.08)),(X(0.98),Y(0.08))),0.389,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.08)),(X(0.98),Y(0.08))),0.611,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.08)),(X(0.98),Y(0.08))),0.722,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.08)),(X(0.98),Y(0.08))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.08)),(X(0.98),Y(0.08))),0.944,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.92)),(X(0.02),Y(0.92))),0.056,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.92)),(X(0.02),Y(0.92))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.92)),(X(0.02),Y(0.92))),0.278,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.92)),(X(0.02),Y(0.92))),0.389,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.92)),(X(0.02),Y(0.92))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.92)),(X(0.02),Y(0.92))),0.611,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.92)),(X(0.02),Y(0.92))),0.722,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.92)),(X(0.02),Y(0.92))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.92)),(X(0.02),Y(0.92))),0.944,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.08)),(X(0.98),Y(0.92))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.08)),(X(0.98),Y(0.92))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.98),Y(0.08)),(X(0.98),Y(0.92))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.92)),(X(0.02),Y(0.08))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.92)),(X(0.02),Y(0.08))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.92)),(X(0.02),Y(0.08))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.02),Y(0.08)),(X(0.98),Y(0.08))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.02),X(0.98),Y(0.08),Y(0.92),0,0.85,mat='trim',off=0.06)
    s.chimney(X(0.72),Y(0.5),EAVE,TOTAL+1.2,w=0.9)
    s.box(X(0.02),X(0.98),Y(0.08)-1.8,Y(0.08),0,0.45,mat='trim')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): half-timbered Tudor gable treatment on the cross wing and both ends, raised platform deck with canopy on posts, and a regular depot rhythm of larger windows alternating with freight doors (accent now glass).

    # half-timbered Tudor gables (cross wing S + ends), platform, depot openings/freight doors
    s.seg((X(0.08),Y(0.02)-0.16),(X(0.30),Y(0.02)-0.16),EAVE+0.4,TOTAL+0.2,'trim')
    for f in (0.10,0.15,0.19,0.23,0.28): s.box(X(f)-0.11,X(f)+0.11,Y(0.02)-0.30,Y(0.02)-0.05,EAVE+0.3,TOTAL+0.15,mat='accent')
    s.box(X(0.08),X(0.30),Y(0.02)-0.30,Y(0.02)-0.05,EAVE+1.7,EAVE+1.95,mat='accent')
    for xf in (0.02,0.98):
        for f in (0.25,0.5,0.75): s.box(X(xf)-0.16,X(xf)+0.16,Y(f)-0.11,Y(f)+0.11,EAVE,TOTAL-0.4,mat='accent')
    s.box(X(0.02),X(0.98),Y(0.08)-2.6,Y(0.08),0,0.55,mat='trim')
    for i in range(12):
        t=(i+0.5)/12
        if i%3==2: s.win(((X(0.02),Y(0.08)-0.20),(X(0.98),Y(0.08)-0.20)),t,2.4,0.55,3.5,'door')
        else: s.win(((X(0.02),Y(0.08)-0.20),(X(0.98),Y(0.08)-0.20)),t,1.5,1.1,3.4,'rect')
    s.box(X(0.02),X(0.98),Y(0.08)-2.9,Y(0.08)-0.1,3.75,4.0,mat='roof')
    for i in range(13): s.column(X(0.03+0.075*i),Y(0.08)-2.65,0.55,3.75)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m total 7.3m from Section 7/photo proportions; Overture height 7.332196235656738.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
