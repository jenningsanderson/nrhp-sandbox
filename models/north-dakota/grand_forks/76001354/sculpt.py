#!/usr/bin/env python3
"""U.S. Post Office and Courthouse (76001354), 102 N. 4th St., Grand Forks.
Evidence read/viewed 2026-12-30: U.S. Post Office & Courthouse (1906, James Knox Taylor), 3 stories + basement, flat parapeted roof, 5-bay principal facade 98ft, cream-yellow brick + cut limestone, granite ashlar basement, rusticated first story; text + photos viewed.
Match: certain: point-in footprint, score 90, 1084.9m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (49.42 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='76001354'; NAME='U.S. Post Office and Courthouse'; GERS='dcee6772-0a66-49b5-bac8-0c59394bf6f0'
ANG=49.42; EAVE=12.0; TOTAL=12.9
WALL=[0.85, 0.78, 0.62, 1]; ROOF=[0.35, 0.34, 0.32, 1]; ACCENT=[0.28, 0.38, 0.44, 1]; TEXTURE='brick'
ANCHOR=(-97.0327543750,47.9255502500)
FOOTPRINTS=[{"gersId": 'dcee6772-0a66-49b5-bac8-0c59394bf6f0', "version": 1, "outline": [[-97.0324443, 47.9255888], [-97.0327492, 47.9257615], [-97.0330644, 47.9255117], [-97.0327596, 47.925339], [-97.0324443, 47.9255888]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000043dc4191134258c09ec59cb179f6474017be1990184258c0ad32535a7ff647405c2a25ba1d4258c05ec8d92a77f6474053a8b8bb184258c04f5b238271f6474043dc4191134258c09ec59cb179f64740',-97.0327543750,47.9255502500)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,4.50,6.70,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,4.50,6.70,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,4.50,6.70,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,4.50,6.70,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,4.50,6.70,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,4.50,6.70,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,4.50,6.70,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,4.50,6.70,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,4.50,6.70,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,4.50,6.70,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,4.50,6.70,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,4.50,6.70,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,4.50,6.70,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,4.50,6.70,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,8.10,10.30,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,8.10,10.30,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,8.10,10.30,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,8.10,10.30,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,8.10,10.30,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,8.10,10.30,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,8.10,10.30,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,8.10,10.30,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,8.10,10.30,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,8.10,10.30,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,8.10,10.30,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,8.10,10.30,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,8.10,10.30,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,8.10,10.30,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): 5-bay S principal facade with rusticated first-story bands, pilasters, tall arched + upper sash, arched entry/steps and limestone cornice (accent now glass).

    # 5-bay principal facade (S): rusticated first story, pilasters, limestone cornice
    for h in (0.7,1.45,2.2,2.95): s.seg((X(0.05),Y(0.04)-0.24),(X(0.95),Y(0.04)-0.24),h,h+0.30,'trim')
    for i in range(6): s.box(X(0.07+0.172*i)-0.34,X(0.07+0.172*i)+0.34,Y(0.04)-0.40,Y(0.04)-0.02,3.6,EAVE,mat='trim')
    for t in (0.156,0.328,0.5,0.672,0.844):
        s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),t,1.9,4.35,7.35,'arch')
        s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),t,1.7,8.25,10.95,'rect')
    s.win(((X(0.04),Y(0.04)-0.26),(X(0.96),Y(0.04)-0.26)),0.5,2.7,0.45,3.95,'arch')
    s.steps(((X(0.04),Y(0.04)-0.2),(X(0.96),Y(0.04)-0.2)),0.5,w=4.6,top=0.95,n=5)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.25,EAVE+0.5,mat='trim',off=0.26)
    s.brackets(((X(0.04),Y(0.04)-0.3),(X(0.96),Y(0.04)-0.3)),EAVE-0.85,n=16)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.0m, total 12.9m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
