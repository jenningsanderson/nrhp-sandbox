#!/usr/bin/env python3
"""Hook and Ladder No. 1 and Hose Co. No. 2 (82001328), 215 S. 4th St., Grand Forks.
Evidence read/viewed 2026-12-30: Hook and Ladder No.1 / Hose Co. No.2 fire station: 2-story flat-roofed rectangular brick, stone trim, 50ft frontage, apparatus doors; text + photos viewed.
Match: certain: point-in footprint, score 90, 519.0m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (48.93 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001328'; NAME='Hook and Ladder No. 1 and Hose Co. No. 2'; GERS='ba258cab-c551-43ab-808f-ca864875d1c6'
ANG=48.93; EAVE=7.5; TOTAL=8.3
WALL=[0.55, 0.36, 0.29, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-97.0274423333,47.9225262667)
FOOTPRINTS=[{"gersId": 'ba258cab-c551-43ab-808f-ca864875d1c6', "version": 1, "outline": [[-97.0277066, 47.9224173], [-97.0275667, 47.922334], [-97.0272794, 47.9225577], [-97.0272389, 47.9225892], [-97.0273787, 47.9226698], [-97.0274837, 47.9225896], [-97.0277066, 47.9224173]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000008938e7f1c54158c0df6124c511f647405abd1ea7c34158c093fe5e0a0ff64740b0b618f2be4158c02416e75e16f64740752b3a48be4158c047d2246717f64740d9469792c04158c0e100440b1af64740142bfe4ac24158c09bd07f6a17f647408938e7f1c54158c0df6124c511f64740',-97.0274423333,47.9225262667)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.prism([(X(0.04),Y(0.04)),(X(0.96),Y(0.04)),(X(0.96),Y(0.96)),(X(0.04),Y(0.96))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.25,2.6,0.15,3.2,'door')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,2.6,0.15,3.2,'door')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.75,2.6,0.15,3.2,'door')
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): three large apparatus doors with stone lintel band and upper sash on both short ends, regular S upper sash and cornice.

    # apparatus doors on short ends (50ft front) + regular upper sash S
    for xx,sgn in ((X(0.04),-1),(X(0.96),1)):
        for t in (0.25,0.50,0.75):
            s.win(((xx+sgn*0.20,Y(0.04)),(xx+sgn*0.20,Y(0.96))),t,3.1,0.15,3.75,'door')
            s.win(((xx+sgn*0.20,Y(0.04)),(xx+sgn*0.20,Y(0.96))),t,1.5,4.65,6.75,'rect')
        s.seg((xx+sgn*0.24,Y(0.06)),(xx+sgn*0.24,Y(0.94)),3.95,4.45,'trim')
    for t in (0.14,0.30,0.46,0.62,0.78,0.90): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.45,4.65,6.75,'rect')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.15,EAVE+0.5,mat='trim',off=0.22)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m, total 8.3m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
