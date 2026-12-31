#!/usr/bin/env python3
"""Grand Forks Herald (82001326), 120-124 N. 4th St., Grand Forks.
Evidence read/viewed 2026-12-30: Grand Forks Herald (1931/1949/1959): 2-story flat-roofed brick Art Moderne, three parts forming rectangle; text + photos viewed.
Match: certain: point-in named footprint, score 115, 1696.1m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-39.45 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001326'; NAME='Grand Forks Herald'; GERS='854c56c9-cb5c-43c3-b01e-0dd9d78fe807'
ANG=-39.45; EAVE=7.5; TOTAL=8.3
WALL=[0.72, 0.58, 0.45, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.55, 0.68, 0.70, 1]; TEXTURE='brick'
ANCHOR=(-97.0332224000,47.9258498000)
FOOTPRINTS=[{"gersId": '854c56c9-cb5c-43c3-b01e-0dd9d78fe807', "version": 1, "outline": [[-97.0336976, 47.9258254], [-97.0332523, 47.9255768], [-97.0329661, 47.925807], [-97.033069, 47.9258644], [-97.0330035, 47.925917], [-97.0333459, 47.9261082], [-97.0336976, 47.9258254]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000097dfa19284258c02f675b7281f64740134141ce204258c0daf7f24c79f647401b58d81d1c4258c035b401d880f64740bb6070cd1d4258c0ed4383b982f64740d449b6ba1c4258c0bce7c07284f647402a7dd756224258c05ac7a7b68af64740097dfa19284258c02f675b7281f64740',-97.0332224000,47.9258498000)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.062,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.188,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.312,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.438,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.688,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.812,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.938,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.062,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.188,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.312,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.438,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.562,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.688,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.812,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.938,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.125,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.375,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.625,1.8,0.90,2.85,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.875,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.125,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.375,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.625,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.875,1.8,0.90,2.85,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.062,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.188,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.312,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.438,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.562,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.688,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.812,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.938,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.062,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.188,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.312,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.438,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.562,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.688,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.812,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.938,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.125,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.375,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.625,1.8,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.875,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.125,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.375,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.625,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.875,1.8,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.36),X(0.64),Y(0.04-0.02),Y(0.04),EAVE-0.9,EAVE-0.25,mat='trim')
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): eight tall glass-block strips with mullion bands, three-part pilaster division, raised central parapet and Moderne banding (accent now glass block).

    # Art Moderne glass-block strips + three-part composition (S)
    for i in range(8):
        f=0.10+0.114*i
        s.box(X(f)-0.85,X(f)+0.85,Y(0.04)-0.30,Y(0.04)-0.06,0.9,6.7,mat='accent')
        for h in (2.3,3.7,5.1): s.seg((X(f)-0.85,Y(0.04)-0.34),(X(f)+0.85,Y(0.04)-0.34),h,h+0.16,'trim')
    for f in (0.045,0.365,0.635,0.955): s.box(X(f)-0.38,X(f)+0.38,Y(0.04)-0.44,Y(0.04)-0.02,0,EAVE+0.4,mat='trim')
    s.box(X(0.37),X(0.63),Y(0.04)-0.4,Y(0.25),EAVE,EAVE+1.0,mat='wall')
    s.win(((X(0.04),Y(0.04)-0.28),(X(0.96),Y(0.04)-0.28)),0.5,3.0,0.15,3.6,'door')
    for h in (6.95,7.3): s.seg((X(0.05),Y(0.04)-0.28),(X(0.95),Y(0.04)-0.28),h,h+0.22,'trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m, total 8.3m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
