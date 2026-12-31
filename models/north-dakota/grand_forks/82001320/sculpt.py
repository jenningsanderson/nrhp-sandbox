#!/usr/bin/env python3
"""Dakota Block (82001320), 21 S. 4th St., Grand Forks.
Evidence read/viewed 2026-12-30: Dakota Block (1896): 3-story flat-roofed brick commercial, rectangular long plan, commercial vernacular; text + photos viewed.
Match: certain: point-in footprint, score 90, 380.3m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-39.83 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001320'; NAME='Dakota Block'; GERS='16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd'
ANG=-39.83; EAVE=10.5; TOTAL=11.3
WALL=[0.55, 0.36, 0.29, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-97.0301702000,47.9239034000)
FOOTPRINTS=[{"gersId": '16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd', "version": 2, "outline": [[-97.0303825, 47.9239518], [-97.0300634, 47.9237712], [-97.0299579, 47.9238551], [-97.030277, 47.9240355], [-97.0303825, 47.9239518]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000baf770c9f14158c0480a760d44f647409ff3098fec4158c04b7e7a223ef6474070308ad4ea4158c0145f48e240f647408b34f10ef04158c0e86b96cb46f64740baf770c9f14158c0480a760d44f64740',-97.0301702000,47.9239034000)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,4.00,5.92,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,4.00,5.92,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,4.00,5.92,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,4.00,5.92,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,4.00,5.92,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,4.00,5.92,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,4.00,5.92,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,4.00,5.92,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,4.00,5.92,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,4.00,5.92,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,7.10,9.02,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,7.10,9.02,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,7.10,9.02,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,7.10,9.02,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,7.10,9.02,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,7.10,9.02,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,7.10,9.02,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,7.10,9.02,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,7.10,9.02,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,7.10,9.02,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): 2-bay storefront front with awning/sign band and regular upper sash on both short ends, cornice, and larger S side sash.

    # 2-bay principal front on both short ends (E/W): storefront, awning, sash
    for xx,sgn in ((X(0.04),-1),(X(0.96),1)):
        for t in (0.28,0.72):
            s.win(((xx+sgn*0.20,Y(0.04)),(xx+sgn*0.20,Y(0.96))),t,2.7,0.35,3.35,'rect')
            for h in (4.25,7.35): s.win(((xx+sgn*0.20,Y(0.04)),(xx+sgn*0.20,Y(0.96))),t,1.5,h,h+2.1,'rect')
        s.box(min(xx,xx+sgn*1.4),max(xx,xx+sgn*1.4),Y(0.08),Y(0.92),3.55,3.78,mat='roof')
        s.seg((xx+sgn*0.24,Y(0.06)),(xx+sgn*0.24,Y(0.94)),3.9,4.4,'accent')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.15,EAVE+0.5,mat='trim',off=0.22)
    for t in (0.17,0.39,0.61,0.83):
        for h in (4.25,7.35): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.4,h,h+2.1,'rect')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m, total 11.3m from Section 7/photo proportions; Overture height 11.555586814880371.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
