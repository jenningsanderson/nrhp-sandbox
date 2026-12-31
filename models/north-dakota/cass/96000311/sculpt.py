#!/usr/bin/env python3
"""Old Stone Church (96000311), 206 N Wilcox Ave., Buffalo.
Evidence read/viewed 2026-12-30: 1885-86 Old Stone Church: one-story uncut mortared fieldstone, fieldstone foundation, steeply pitched gable roof, pointed-arch side windows, gabled entry porch, tall lancet windows in gable end; photo viewed.
Match: certain: point-in footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='96000311'; NAME='Old Stone Church'; GERS='5b9f6b88-1ca1-48c2-afbd-94ffdcabb6cf'
ANG=0; EAVE=4.0; TOTAL=8.6
WALL=[0.52, 0.48, 0.42, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE='stone'
ANCHOR=(-97.55143761,46.92155955)
FOOTPRINTS=[{"gersId": '5b9f6b88-1ca1-48c2-afbd-94ffdcabb6cf', "version": 1, "outline": [[-97.5513572, 46.9216068], [-97.5513862, 46.9216084], [-97.5513847, 46.921621], [-97.5514937, 46.9216269], [-97.5515068, 46.9215145], [-97.5515451, 46.9215165], [-97.5515501, 46.9214744], [-97.5514027, 46.9214664], [-97.5513893, 46.9215811], [-97.5513603, 46.9215795], [-97.5513572, 46.9216068]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000819ab56f496358c0b7e22c36f7754740ce1d58e9496358c004dc9843f7754740f2800de3496358c046274badf7754740cd5c3bac4b6358c0934ec9def775474062612de34b6358c01825e82ff475474038b1d1834c6358c0b91caf40f4754740c166ca984c6358c0f50c86dff275474045db8c2e4a6358c0722e6a9cf275474051b758f6496358c04c8e965ef67547400434b67c496358c0ff942a51f6754740819ab56f496358c0b7e22c36f7754740',-97.55143761,46.92155955)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.94),Y(0.2),Y(0.9),0,EAVE)
    s.roof_gable(X(0.06),X(0.94),Y(0.2),Y(0.9),EAVE,TOTAL,axis='u')
    s.walls(X(0.42),X(0.60),Y(0.02),Y(0.24),0,3.4); s.roof_gable(X(0.40),X(0.62),Y(0.0),Y(0.26),3.4,5.2,axis='v',over=0.18)
def identity(s):
    s.win(((X(0.06),Y(0.2)),(X(0.94),Y(0.2))),0.100,0.9,1.1,3.4,'gothic')
    s.win(((X(0.06),Y(0.2)),(X(0.94),Y(0.2))),0.300,0.9,1.1,3.4,'gothic')
    s.win(((X(0.06),Y(0.2)),(X(0.94),Y(0.2))),0.700,0.9,1.1,3.4,'gothic')
    s.win(((X(0.06),Y(0.2)),(X(0.94),Y(0.2))),0.900,0.9,1.1,3.4,'gothic')
    s.win(((X(0.94),Y(0.9)),(X(0.06),Y(0.9))),0.100,0.9,1.1,3.4,'gothic')
    s.win(((X(0.94),Y(0.9)),(X(0.06),Y(0.9))),0.300,0.9,1.1,3.4,'gothic')
    s.win(((X(0.94),Y(0.9)),(X(0.06),Y(0.9))),0.500,0.9,1.1,3.4,'gothic')
    s.win(((X(0.94),Y(0.9)),(X(0.06),Y(0.9))),0.700,0.9,1.1,3.4,'gothic')
    s.win(((X(0.94),Y(0.9)),(X(0.06),Y(0.9))),0.900,0.9,1.1,3.4,'gothic')
    s.win(((X(0.94),Y(0.2)),(X(0.94),Y(0.9))),0.125,0.9,1.1,3.4,'gothic')
    s.win(((X(0.94),Y(0.2)),(X(0.94),Y(0.9))),0.375,0.9,1.1,3.4,'gothic')
    s.win(((X(0.94),Y(0.2)),(X(0.94),Y(0.9))),0.625,0.9,1.1,3.4,'gothic')
    s.win(((X(0.94),Y(0.2)),(X(0.94),Y(0.9))),0.875,0.9,1.1,3.4,'gothic')
    s.win(((X(0.06),Y(0.9)),(X(0.06),Y(0.2))),0.125,0.9,1.1,3.4,'gothic')
    s.win(((X(0.06),Y(0.9)),(X(0.06),Y(0.2))),0.375,0.9,1.1,3.4,'gothic')
    s.win(((X(0.06),Y(0.9)),(X(0.06),Y(0.2))),0.625,0.9,1.1,3.4,'gothic')
    s.win(((X(0.06),Y(0.9)),(X(0.06),Y(0.2))),0.875,0.9,1.1,3.4,'gothic')
    s.win(((X(0.06),Y(0.2)),(X(0.94),Y(0.2))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.06),X(0.94),Y(0.2),Y(0.9),0,0.9,mat='trim',off=0.06)
    s.band(X(0.06),X(0.94),Y(0.2),Y(0.9),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.win(((X(0.42),Y(0.02)),(X(0.60),Y(0.02))),0.5,1.0,0.2,2.8,'gothic'); s.win(((X(0.94),Y(0.14)),(X(0.94),Y(0.86))),0.5,0.8,4.6,7.2,'gothic')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): darker uncut-fieldstone wall tone, paired tall lancet windows in both gable ends, corner quoins, regular side lancets, and porch-gable cross.
    # tall lancet gable windows (E/W), corner quoins, regular side lancets, porch cross
    for t in (0.32,0.68):
        s.win(((X(0.955),Y(0.14)),(X(0.955),Y(0.86))),t,0.9,3.6,7.5,'gothic')
        s.win(((X(0.045),Y(0.86)),(X(0.045),Y(0.14))),t,0.9,3.6,7.5,'gothic')
    for fx in (0.06,0.94):
        for fy in (0.2,0.9):
            for i in range(4): s.box(X(fx)-0.3,X(fx)+0.3,Y(fy)-0.3,Y(fy)+0.3,0.3+0.95*i,0.85+0.95*i,mat='trim')
    for i in range(4):
        s.win(((X(0.06),Y(0.185)),(X(0.94),Y(0.185))),0.16+0.23*i,0.85,1.35,3.45,'gothic')
        s.win(((X(0.94),Y(0.915)),(X(0.06),Y(0.915))),0.16+0.23*i,0.85,1.35,3.45,'gothic')
    s.box(X(0.495),X(0.525),Y(-0.01),Y(0.03),5.2,6.15,mat='accent'); s.box(X(0.46),X(0.56),Y(-0.01),Y(0.03),5.72,5.9,mat='accent')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0m, total 8.6m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
