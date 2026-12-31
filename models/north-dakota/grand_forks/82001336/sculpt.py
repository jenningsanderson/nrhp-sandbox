#!/usr/bin/env python3
"""Roller Office Supply (82001336), 7 N. 3rd St., Grand Forks.
Evidence read/viewed 2026-12-30: Roller Office Supply narrow brick storefront, sandstone trim, flat roof, classical cornice, striped awning and sign band, large shop windows; photo viewed. Footprint is merged downtown block, narrow strip interpreted.
Match: score 90.0 dist 0.0m area 2382m2 evidence ['point-in-footprint', 'dist 0.0m']. Held: held: point-in merged 2382m2 block footprint, narrow storefront strip interpreted
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (140.16 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001336'; NAME='Roller Office Supply'; GERS='7890fe1b-a1ad-48f8-89a5-02c24f90305c'
ANG=140.16; EAVE=10.5; TOTAL=11.2
WALL=[0.38, 0.2, 0.15, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.03170807, 47.92542756)
FOOTPRINTS=[{'gersId': '7890fe1b-a1ad-48f8-89a5-02c24f90305c', 'version': 2, 'outline': [[-97.0317846, 47.9258094], [-97.0321576, 47.9255118], [-97.0319787, 47.9254111], [-97.0319377, 47.9254438], [-97.0318714, 47.9254065], [-97.0318082, 47.9254569], [-97.0317057, 47.9253993], [-97.031689, 47.9254126], [-97.0315634, 47.9253418], [-97.0315791, 47.9253293], [-97.0313446, 47.9251973], [-97.0310768, 47.9254109], [-97.0317846, 47.9258094]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000000d6146c2084258c029aa23ec80f647405814c0de0e4258c0f387b02b77f64740caaa63f00b4258c07dedf4de73f647409b406c440b4258c09aa443f174f64740602b572e0a4258c0bf805eb873f64740a8af4225094258c0c4ad275f75f6474032265877074258c0e39ef87b73f6474026a94c31074258c036278aeb73f6474009b07e22054258c0964fa09971f647402d6f5864054258c0eac3c43071f64740fff9c78c014258c07bec78dd6cf6474084ea8b29fd4158c0546e47dd73f647400d6146c2084258c029aa23ec80f64740',-97.03170807,47.92542756)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.435),X(0.565),Y(0.05),Y(0.75),0,EAVE)
    s.box(X(0.435),X(0.565),Y(0.05),Y(0.75),EAVE,EAVE+0.45,mat='roof')
def identity(s):
    s.win(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),0.167,1.1,0.90,2.80,'arch')
    s.win(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),0.833,1.1,0.90,2.80,'arch')
    s.win(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),0.167,1.1,4.00,5.90,'arch')
    s.win(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),0.500,1.1,4.00,5.90,'arch')
    s.win(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),0.833,1.1,4.00,5.90,'arch')
    s.win(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),0.167,1.1,7.10,9.00,'arch')
    s.win(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),0.500,1.1,7.10,9.00,'arch')
    s.win(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),0.833,1.1,7.10,9.00,'arch')
    s.win(((X(0.62),Y(0.75)),(X(0.38),Y(0.75))),0.167,1.1,0.90,2.80,'arch')
    s.win(((X(0.62),Y(0.75)),(X(0.38),Y(0.75))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.62),Y(0.75)),(X(0.38),Y(0.75))),0.833,1.1,0.90,2.80,'arch')
    s.win(((X(0.62),Y(0.75)),(X(0.38),Y(0.75))),0.167,1.1,4.00,5.90,'arch')
    s.win(((X(0.62),Y(0.75)),(X(0.38),Y(0.75))),0.500,1.1,4.00,5.90,'arch')
    s.win(((X(0.62),Y(0.75)),(X(0.38),Y(0.75))),0.833,1.1,4.00,5.90,'arch')
    s.win(((X(0.62),Y(0.75)),(X(0.38),Y(0.75))),0.167,1.1,7.10,9.00,'arch')
    s.win(((X(0.62),Y(0.75)),(X(0.38),Y(0.75))),0.500,1.1,7.10,9.00,'arch')
    s.win(((X(0.62),Y(0.75)),(X(0.38),Y(0.75))),0.833,1.1,7.10,9.00,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.083,1.1,0.90,2.80,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.250,1.1,0.90,2.80,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.417,1.1,0.90,2.80,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.583,1.1,0.90,2.80,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.750,1.1,0.90,2.80,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.917,1.1,0.90,2.80,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.083,1.1,4.00,5.90,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.250,1.1,4.00,5.90,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.417,1.1,4.00,5.90,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.583,1.1,4.00,5.90,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.750,1.1,4.00,5.90,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.917,1.1,4.00,5.90,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.083,1.1,7.10,9.00,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.250,1.1,7.10,9.00,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.417,1.1,7.10,9.00,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.583,1.1,7.10,9.00,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.750,1.1,7.10,9.00,'arch')
    s.win(((X(0.62),Y(0.05)),(X(0.62),Y(0.75))),0.917,1.1,7.10,9.00,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.083,1.1,0.90,2.80,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.250,1.1,0.90,2.80,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.417,1.1,0.90,2.80,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.583,1.1,0.90,2.80,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.750,1.1,0.90,2.80,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.917,1.1,0.90,2.80,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.083,1.1,4.00,5.90,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.250,1.1,4.00,5.90,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.417,1.1,4.00,5.90,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.583,1.1,4.00,5.90,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.750,1.1,4.00,5.90,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.917,1.1,4.00,5.90,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.083,1.1,7.10,9.00,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.250,1.1,7.10,9.00,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.417,1.1,7.10,9.00,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.583,1.1,7.10,9.00,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.750,1.1,7.10,9.00,'arch')
    s.win(((X(0.38),Y(0.75)),(X(0.38),Y(0.05))),0.917,1.1,7.10,9.00,'arch')
    s.win(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.435),X(0.565),Y(0.05),Y(0.75),0,0.85,mat='trim',off=0.06)
    s.band(X(0.435),X(0.565),Y(0.05),Y(0.75),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.435),Y(0.05)),(X(0.565),Y(0.05))),EAVE-0.1,n=6)
    s.box(X(0.44),X(0.56),Y(0.05)-0.18,Y(0.05)+0.05,3.35,4.05,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): massing strip narrowed within the merged block footprint to the Roller storefront width, with sandstone piers, large shop windows and central door, striped awning, sign band, three regular upper windows per floor and classical cornice (merged-footprint identity unchanged, still flagged; accent now glass).

    # narrow Roller storefront read on the short front: shop windows, striped awning, sign, 3 upper windows
    for f in (0.435,0.565): s.box(X(f)-0.30,X(f)+0.30,Y(0.05)-0.32,Y(0.05),0,EAVE,mat='trim')
    for t in (0.25,0.75): s.win(((X(0.435),Y(0.05)-0.20),(X(0.565),Y(0.05)-0.20)),t,2.6,0.35,3.1,'rect')
    s.win(((X(0.435),Y(0.05)-0.22),(X(0.565),Y(0.05)-0.22)),0.5,1.7,0.12,3.05,'door')
    for i in range(8): s.box(X(0.44+0.015*i),X(0.455+0.015*i),Y(0.05)-1.8,Y(0.05)-0.05,3.2,3.45,mat='trim' if i%2 else 'accent')
    s.seg((X(0.435),Y(0.05)-0.26),(X(0.565),Y(0.05)-0.26),3.6,4.35,'trim')
    for t in (0.22,0.5,0.78):
        for h in (4.9,7.6): s.win(((X(0.435),Y(0.05)-0.20),(X(0.565),Y(0.05)-0.20)),t,1.35,h,h+2.1,'rect')
    s.box(X(0.425),X(0.575),Y(0.05)-0.45,Y(0.05)+0.1,EAVE-0.25,EAVE+0.65,mat='trim')
    s.brackets(((X(0.435),Y(0.05)-0.34),(X(0.565),Y(0.05)-0.34)),EAVE-0.4,n=7)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m total 11.2m from Section 7/photo proportions; Overture height 12.416618347167969.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
