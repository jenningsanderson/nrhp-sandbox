#!/usr/bin/env python3
"""Administration Building for the City of Grand Forks at the Grand Forks Airport (100005844), 802 North 43rd St., Grand Forks.
Evidence read/viewed 2026-12-30: 1941-43 WPA Modern/Streamline Moderne airport administration/terminal, expanded 1949 (search substitute; nomination PDFs placeholders, labelled).
Match: certain: point-in-footprint, score 90, 404.9m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (89.72 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='100005844'; NAME='Administration Building for the City of Grand Forks at the Grand Forks Airport'; GERS='0eef8f1a-b549-4ba5-bf96-efa25d3429a5'
ANG=89.72; EAVE=5.5; TOTAL=6.4
WALL=[0.72, 0.62, 0.5, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.28, 0.38, 0.44, 1]; TEXTURE='brick'
ANCHOR=(-97.0904625200,47.9276625000)
FOOTPRINTS=[{"gersId": '0eef8f1a-b549-4ba5-bf96-efa25d3429a5', "version": 2, "outline": [[-97.0904486, 47.9275737], [-97.090449, 47.9275147], [-97.0903379, 47.9275143], [-97.0903357, 47.9278153], [-97.0905027, 47.9278159], [-97.0905032, 47.9277533], [-97.0905293, 47.9277534], [-97.09053, 47.9276553], [-97.0904941, 47.9276552], [-97.0904947, 47.9275739], [-97.0904486, 47.9275737]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000004beece8c94558c09b1029bcbaf647402e3d9aeac94558c096873bcdb8f64740b7859d18c84558c04289e0c9b8f64740524a630fc84558c03d1dd9a6c2f64740c82cd6cbca4558c0ba9ae1abc2f64740bc0befcdca4558c0c720c19ec0f647401bb5673bcb4558c05ce0979fc0f64740a453573ecb4558c004bbab68bdf64740c8fec3a7ca4558c06ffbd467bdf64740863d48aaca4558c0c48fd6bdbaf6474004beece8c94558c09b1029bcbaf64740',-97.0904625200,47.9276625000)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.8,0.90,2.23,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.8,0.90,2.23,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.8,0.90,2.23,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.8,0.90,2.23,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.8,0.90,2.23,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.167,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.8,0.90,2.23,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.833,1.8,0.90,2.23,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.167,1.8,0.90,2.23,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.5,1.8,0.90,2.23,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.833,1.8,0.90,2.23,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.167,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.8,3.05,4.38,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.833,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.167,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.5,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.833,1.8,3.05,4.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,2.75,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.36),X(0.64),Y(0.04-0.02),Y(0.04),EAVE-0.9,EAVE-0.25,mat='trim')
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): Streamline ribbon and curved corner glass, horizontal speed banding, mullioned S front and projecting terminal entrance (accent now glass).

    # Streamline Moderne: ribbon/corner glass, horizontal banding, curved corners
    s.seg((X(0.08),Y(0.04)-0.20),(X(0.92),Y(0.04)-0.20),1.7,3.6,'accent')
    for h in (0.95,3.85,4.55): s.seg((X(0.05),Y(0.04)-0.24),(X(0.95),Y(0.04)-0.24),h,h+0.32,'trim')
    for f in (0.06,0.94): s.cyl(X(f),Y(0.05),1.15,0.4,EAVE-0.4,mat='accent',seg=14)
    for i in range(13): s.box(X(0.10+0.067*i)-0.08,X(0.10+0.067*i)+0.08,Y(0.04)-0.32,Y(0.04)-0.08,1.65,3.65,mat='trim')
    s.box(X(0.43),X(0.57),Y(0.04)-1.5,Y(0.04),0,4.3,mat='accent')
    s.box(X(0.40),X(0.60),Y(0.04)-1.9,Y(0.04),4.3,4.6,mat='trim')
    s.win(((X(0.43),Y(0.04)-1.55),(X(0.57),Y(0.04)-1.55)),0.5,2.8,0.12,3.6,'door')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.5m, total 6.4m from Section 7/photo proportions; Overture height 4.714166641235352.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
