#!/usr/bin/env python3
"""First Presbyterian Church (100011895), 620 Second Avenue North, Fargo.
Evidence read/viewed 2026-12-30: 1929 English Gothic Revival church (substitutes): Faribault gray sandstone, slate steep gable roof, cruciform plan, corner tower with pointed-arch stained glass, round window, louvered belfry, small cupola, crenellated parapets; NPS not digitized.
Match: held: NPS not digitized (church/SHPO/guide substitutes); footprint includes 2002 west addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='100011895'; NAME='First Presbyterian Church'; GERS='968b74aa-51cd-4c11-8d5e-449a42ace3dc'
ANG=0; EAVE=11.0; TOTAL=22.0
WALL=[0.62, 0.6, 0.55, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.75, 0.72, 0.65, 1]; TEXTURE='stone'
ANCHOR=(-96.79083259333333,46.87783318)
FOOTPRINTS=[{"gersId": '968b74aa-51cd-4c11-8d5e-449a42ace3dc', "version": 2, "outline": [[-96.7910104, 46.8779206], [-96.791017, 46.8778994], [-96.7911153, 46.8779137], [-96.7911468, 46.8778123], [-96.7912376, 46.8778254], [-96.7912818, 46.8776827], [-96.7905258, 46.8775716], [-96.7904639, 46.8777618], [-96.7904954, 46.8777666], [-96.7904308, 46.877963], [-96.7906445, 46.8779958], [-96.7907105, 46.8777952], [-96.7907956, 46.8778082], [-96.7907703, 46.8778851], [-96.7908432, 46.8778963], [-96.7910104, 46.8779206]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000010000000f0b215ea9f3258c00bbec4b35f7047401f65c405a03258c0c916ee015f704740603711a2a13258c0ed1ae3795f70474072153026a23258c0664348275c70474065d707a3a33258c08f4c2c955c704740e13a6b5ca43258c0eb611ee8577047403b6986f9973258c0fff2244454704740cbcae5f5963258c0cc56a87f5a704740dca8047a973258c0b442eca75a70474012f0106b963258c08d0c721761704740c99063eb993258c03f83972a62704740a58636009b3258c0fb4ad6975b70474086f425659c3258c08f94e3045c7047407b4908fb9b3258c0a612f9895e704740e510cc2c9d3258c0c4e3ece75e704740f0b215ea9f3258c00bbec4b35f704740',-96.79083259333333,46.87783318)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.1),X(0.9),Y(0.25),Y(0.75),0,EAVE)
    s.roof_gable(X(0.1),X(0.9),Y(0.25),Y(0.75),EAVE,15.95,axis='u')
    s.walls(X(0.78),X(0.96),Y(0.05),Y(0.35),0,17.0); s.pyramid(X(0.87),Y(0.20),WD*0.10,DP*0.16,17.0,20.5); s.cyl(X(0.87),Y(0.20),0.6,20.5,21.3,mat='accent',seg=8); s.cone(X(0.87),Y(0.20),0.8,21.3,TOTAL,mat='roof',seg=8)
def identity(s):
    s.win(((X(0.1),Y(0.25)),(X(0.9),Y(0.25))),0.071,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.25)),(X(0.9),Y(0.25))),0.214,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.25)),(X(0.9),Y(0.25))),0.357,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.25)),(X(0.9),Y(0.25))),0.643,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.25)),(X(0.9),Y(0.25))),0.786,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.25)),(X(0.9),Y(0.25))),0.929,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.75)),(X(0.1),Y(0.75))),0.071,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.75)),(X(0.1),Y(0.75))),0.214,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.75)),(X(0.1),Y(0.75))),0.357,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.75)),(X(0.1),Y(0.75))),0.500,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.75)),(X(0.1),Y(0.75))),0.643,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.75)),(X(0.1),Y(0.75))),0.786,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.75)),(X(0.1),Y(0.75))),0.929,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.25)),(X(0.9),Y(0.75))),0.100,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.25)),(X(0.9),Y(0.75))),0.300,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.25)),(X(0.9),Y(0.75))),0.500,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.25)),(X(0.9),Y(0.75))),0.700,1.5,2.0,8.5,'gothic')
    s.win(((X(0.9),Y(0.25)),(X(0.9),Y(0.75))),0.900,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.75)),(X(0.1),Y(0.25))),0.100,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.75)),(X(0.1),Y(0.25))),0.300,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.75)),(X(0.1),Y(0.25))),0.500,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.75)),(X(0.1),Y(0.25))),0.700,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.75)),(X(0.1),Y(0.25))),0.900,1.5,2.0,8.5,'gothic')
    s.win(((X(0.1),Y(0.25)),(X(0.9),Y(0.25))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.1),X(0.9),Y(0.25),Y(0.75),0,0.9,mat='trim',off=0.06)
    s.band(X(0.1),X(0.9),Y(0.25),Y(0.75),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.win(((X(0.78),Y(0.05)),(X(0.96),Y(0.05))),0.5,1.6,3.0,10.0,'gothic'); s.win(((X(0.78),Y(0.05)),(X(0.96),Y(0.05))),0.5,1.2,11.5,13.0,'disc')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): louvered belfry panels with slats, enlarged round tower window, and crenellated merlons on tower top and nave eaves (cupola already present, retained).
    # louvered belfry panels + slats (S/E tower faces), enlarged round window
    s.box(X(0.80),X(0.94),Y(0.035),Y(0.055),14.3,16.9,mat='roof'); s.box(X(0.955),X(0.975),Y(0.08),Y(0.32),14.3,16.9,mat='roof')
    for h in (14.7,15.4,16.1): s.seg((X(0.80),Y(0.04)),(X(0.94),Y(0.04)),h,h+0.22,'trim')
    s.win(((X(0.78),Y(0.04)),(X(0.96),Y(0.04))),0.5,2.3,10.9,13.2,'disc')
    # crenellated parapet: merlons around tower top + nave eaves
    for i in range(6):
        f=0.79+0.032*i; s.box(X(f),X(f+0.018),Y(0.045),Y(0.075),17.0,17.65,mat='trim'); s.box(X(f),X(f+0.018),Y(0.325),Y(0.355),17.0,17.65,mat='trim')
    for i in range(12):
        f=0.12+0.065*i; s.box(X(f),X(f+0.03),Y(0.235),Y(0.265),EAVE,EAVE+0.55,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m, total 22.0m from Section 7/photo proportions; Overture height 14.80272388458252.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
