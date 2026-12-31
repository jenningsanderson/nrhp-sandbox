#!/usr/bin/env python3
"""Iddings Block (82001329), 9 N. 3rd St., Grand Forks.
Evidence read/viewed 2026-12-30: Iddings Block (1892): 3-story rectangular brick flat-roofed commercial vernacular with classical detailing, 50x100ft, red brick trimmed in stone, storefront; text + photos viewed.
Match: held merged: point-in 2382.3m2 footprint is whole block; strip interpreted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-39.69 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001329'; NAME='Iddings Block'; GERS='7890fe1b-a1ad-48f8-89a5-02c24f90305c'
ANG=-39.69; EAVE=11.0; TOTAL=11.9
WALL=[0.55, 0.33, 0.26, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-97.0317080667,47.9254275583)
FOOTPRINTS=[{"gersId": '7890fe1b-a1ad-48f8-89a5-02c24f90305c', "version": 2, "outline": [[-97.0317846, 47.9258094], [-97.0321576, 47.9255118], [-97.0319787, 47.9254111], [-97.0319377, 47.9254438], [-97.0318714, 47.9254065], [-97.0318082, 47.9254569], [-97.0317057, 47.9253993], [-97.031689, 47.9254126], [-97.0315634, 47.9253418], [-97.0315791, 47.9253293], [-97.0313446, 47.9251973], [-97.0310768, 47.9254109], [-97.0317846, 47.9258094]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000000d6146c2084258c029aa23ec80f647405814c0de0e4258c0f387b02b77f64740caaa63f00b4258c07dedf4de73f647409b406c440b4258c09aa443f174f64740602b572e0a4258c0bf805eb873f64740a8af4225094258c0c4ad275f75f6474032265877074258c0e39ef87b73f6474026a94c31074258c036278aeb73f6474009b07e22054258c0964fa09971f647402d6f5864054258c0eac3c43071f64740fff9c78c014258c07bec78dd6cf6474084ea8b29fd4158c0546e47dd73f647400d6146c2084258c029aa23ec80f64740',-97.0317080667,47.9254275583)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.0),X(0.32),Y(0.05),Y(0.95),0,EAVE)
    s.prism([(X(0.0),Y(0.05)),(X(0.32),Y(0.05)),(X(0.32),Y(0.95)),(X(0.0),Y(0.95))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.1,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.3,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.7,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.9,1.1,0.40,3.40,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.1,1.1,0.40,3.40,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.3,1.1,0.40,3.40,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.7,1.1,0.40,3.40,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.9,1.1,0.40,3.40,'rect')
    s.win(((X(0.32),Y(0.05)),(X(0.32),Y(0.95))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.32),Y(0.05)),(X(0.32),Y(0.95))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.1,1.1,4.17,6.19,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.3,1.1,4.17,6.19,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.5,1.1,4.17,6.19,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.7,1.1,4.17,6.19,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.9,1.1,4.17,6.19,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.1,1.1,4.17,6.19,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.3,1.1,4.17,6.19,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.5,1.1,4.17,6.19,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.7,1.1,4.17,6.19,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.9,1.1,4.17,6.19,'rect')
    s.win(((X(0.32),Y(0.05)),(X(0.32),Y(0.95))),0.25,1.1,4.17,6.19,'rect')
    s.win(((X(0.32),Y(0.05)),(X(0.32),Y(0.95))),0.75,1.1,4.17,6.19,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.25,1.1,4.17,6.19,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.75,1.1,4.17,6.19,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.1,1.1,7.43,9.46,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.3,1.1,7.43,9.46,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.5,1.1,7.43,9.46,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.7,1.1,7.43,9.46,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.9,1.1,7.43,9.46,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.1,1.1,7.43,9.46,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.3,1.1,7.43,9.46,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.5,1.1,7.43,9.46,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.7,1.1,7.43,9.46,'rect')
    s.win(((X(0.32),Y(0.95)),(X(0.0),Y(0.95))),0.9,1.1,7.43,9.46,'rect')
    s.win(((X(0.32),Y(0.05)),(X(0.32),Y(0.95))),0.25,1.1,7.43,9.46,'rect')
    s.win(((X(0.32),Y(0.05)),(X(0.32),Y(0.95))),0.75,1.1,7.43,9.46,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.25,1.1,7.43,9.46,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.75,1.1,7.43,9.46,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.0),X(0.32),Y(0.05),Y(0.95),0,0.8,mat='trim',off=0.06)
    s.band(X(0.0),X(0.32),Y(0.05),Y(0.95),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.0),Y(0.05)),(X(0.32),Y(0.05))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): 4-bay S storefront with awning/sign band, stone pilasters, regular upper sash and bracketed classical cornice (merged strip still flagged).

    # storefront + classical detailing (S front of strip)
    for i in range(5): s.box(X(0.01+0.075*i)-0.28,X(0.01+0.075*i)+0.28,Y(0.05)-0.36,Y(0.05)-0.02,0,EAVE,mat='trim')
    for t in (0.16,0.38,0.62,0.84):
        s.win(((X(0.0),Y(0.05)-0.22),(X(0.32),Y(0.05)-0.22)),t,2.6,0.35,3.45,'rect')
        for h in (4.45,7.65): s.win(((X(0.0),Y(0.05)-0.22),(X(0.32),Y(0.05)-0.22)),t,1.5,h,h+2.2,'rect')
    s.box(X(0.01),X(0.31),Y(0.05)-1.35,Y(0.05)-0.1,3.65,3.88,mat='roof')
    s.seg((X(0.0),Y(0.05)-0.26),(X(0.32),Y(0.05)-0.26),4.0,4.5,'accent')
    s.band(X(0.0),X(0.32),Y(0.05),Y(0.95),EAVE-0.15,EAVE+0.55,mat='trim',off=0.24)
    s.brackets(((X(0.0),Y(0.05)-0.28),(X(0.32),Y(0.05)-0.28)),EAVE-0.8,n=10)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m, total 11.9m from Section 7/photo proportions; Overture height 12.416618347167969.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
