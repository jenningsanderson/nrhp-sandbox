#!/usr/bin/env python3
"""Grand Lodge of North Dakota, Ancient Order of United Workmen (79001770), 112-114 N. Roberts St., Fargo.
Evidence read/viewed 2026-12-30: A.O.U.W. Grand Lodge: 3-story medium-brown iron-spot brick, stone quoins/frames, paired arched 2nd/3rd windows in 2-1-2 rhythm, bracketed cornice wrapping corners, brick/stone parapet with insignia, later Interstate Business College sign; photo viewed.
Match: held: assumptive nearest footprint 16.0m, score 24 (below 34), footprint larger/merged eastward. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='79001770'; NAME='Grand Lodge of North Dakota, Ancient Order of United Workmen'; GERS='698be398-414d-459c-90b1-037f42e02b13'
ANG=0; EAVE=11.3; TOTAL=12.6
WALL=[0.46, 0.3, 0.22, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-96.79009162,46.87748262)
FOOTPRINTS=[{"gersId": '698be398-414d-459c-90b1-037f42e02b13', "version": 2, "outline": [[-96.7898583, 46.8775107], [-96.7903985, 46.8775856], [-96.7904329, 46.8774695], [-96.7898928, 46.8773946], [-96.7898756, 46.8774527], [-96.7898583, 46.8775107]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000600000059bed3098d3258c0ee31474552704740ad1397e3953258c064b895b954704740adcbdf73963258c065deaaeb5070474023d6879a8d3258c0f0575c774e704740237a63528d3258c0b924bd5e5070474059bed3098d3258c0ee31474552704740',-96.79009162,46.87748262)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.8),Y(0.06),Y(0.94),0,EAVE)
    s.box(X(0.06),X(0.8),Y(0.06),Y(0.94),EAVE,EAVE+0.45,mat='roof')
    
def identity(s):
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.071,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.214,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.357,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.500,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.643,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.786,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.929,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.071,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.214,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.357,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.500,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.643,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.786,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.929,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.071,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.214,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.357,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.500,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.643,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.786,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.06)),(X(0.8),Y(0.06))),0.929,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.071,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.214,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.357,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.500,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.643,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.786,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.929,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.071,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.214,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.357,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.500,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.643,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.786,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.929,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.071,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.214,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.357,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.500,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.643,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.786,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.94)),(X(0.06),Y(0.94))),0.929,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.100,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.300,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.500,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.700,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.900,1.5,0.8,3.6,'rect')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.100,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.300,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.500,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.700,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.900,1.2,4.6,7.2,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.100,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.300,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.500,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.700,1.2,8.0,10.6,'arch')
    s.win(((X(0.8),Y(0.06)),(X(0.8),Y(0.94))),0.900,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.5,0.8,3.6,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.2,4.6,7.2,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.2,8.0,10.6,'arch')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.06),X(0.8),Y(0.06),Y(0.94),0,0.9,mat='trim',off=0.06)
    s.band(X(0.06),X(0.8),Y(0.06),Y(0.94),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.03),X(0.07),Y(0.15),Y(0.85),10.8,12.0,mat='accent'); s.brackets(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),11.0,n=10)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): alternating stone quoins, bracketed wrapping cornice, parapet insignia disc, and college sign board with letter blocks on the W front.
    # stone quoins (W corners), bracketed cornice wrapping, insignia + college sign
    for i in range(10):
        h=0.4+1.08*i
        for f in (0.06,0.94): s.box(X(0.035),X(0.075),Y(f)-0.42,Y(f)+0.42,h,h+0.62,mat='trim')
    s.brackets(((X(0.05),Y(0.94)),(X(0.05),Y(0.06))),10.95,n=14)
    s.band(X(0.045),X(0.8),Y(0.045),Y(0.955),10.95,11.55,mat='trim',off=0.12)
    s.box(X(0.03),X(0.065),Y(0.40),Y(0.60),11.55,12.6,mat='accent')
    s.win(((X(0.035),Y(0.60)),(X(0.035),Y(0.40))),0.5,1.1,11.65,12.5,'disc')
    s.box(X(0.035),X(0.06),Y(0.18),Y(0.82),4.15,5.15,mat='accent')
    for i in range(8): s.box(X(0.025),X(0.04),Y(0.23+0.07*i),Y(0.27+0.07*i),4.45,4.9,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.3m, total 12.6m from Section 7/photo proportions; Overture height 11.340190887451172.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
