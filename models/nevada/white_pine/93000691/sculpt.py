#!/usr/bin/env python3
"""Central Theater (145 W. 15th Ave., Ely).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1939 Central Theater Art Deco tall 1-story rectangular brick, entrance+marquee SE corner stepped marquee vertical neon CENTRAL sign, recessed brick columns horizontal banding chevron capitals, flat roof stepped parapet (Photo 1).
MATCH: score 63.2 at 0.2m name-sim 0.93 Central Theatre. Chosen GERS 54810ced-9205-4d61-b219-63d7e0113e65 v2, 701.4 m2,
dist 0.2 m, score 63.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.2m', "name-sim 0.93 'Central Theatre'"].
Anchor = footprint ring vertex-mean (-114.8832919142857, 39.251030528571434), never NRHP point.
Frame u at -169 deg (footprint long axis), front -v. Heights eave 7.0 /
total 8.2 m from text/photos/Overture height 6.557011604309082.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="93000691"; NAME="Central Theater"; GERS="54810ced-9205-4d61-b219-63d7e0113e65"
ANG=-169; EAVE=7.0; TOTAL=8.2
WALL=[0.62, 0.38, 0.27, 1]; ROOF=[0.34, 0.30, 0.27, 1]; ACCENT=[0.78, 0.22, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-114.8832919142857, 39.251030528571434)
FOOTPRINTS=[
 {'gersId': '54810ced-9205-4d61-b219-63d7e0113e65', 'version': 2, 'outline': [[-114.8834886, 39.2510266], [-114.883549, 39.251019], [-114.8835262, 39.2509267], [-114.8830204, 39.2509937], [-114.8829698, 39.251048], [-114.8829926, 39.251139], [-114.8834968, 39.2510607], [-114.8834886, 39.2510266]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000e3d8c4138bb85cc08ab6bea321a0434077da1a118cb85cc05ad6fd6321a04340308a79b18bb85cc0bb18b95d1ea04340dbecfe6783b85cc04380c28f20a04340c396c39382b85cc0f4dc425722a043400ae764f382b85cc005e09f5225a04340b98729368bb85cc0cae7cbc122a04340e3d8c4138bb85cc08ab6bea321a04340",-114.8832919142857,39.251030528571434)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: entrance/marquee/blade moved to SE corner (-u/+v), generic window
    # grid removed -- auditorium walls blank with recessed columns/banding.
    pts=[(-21.9,8.2),(21.7,7.1),(21.7,-2.7),(16.5,-6.5),(-27.3,-6.5),(-27.3,3.2)]
    s.box(-27.5,21.9,-6.7,8.4,0,0.35,mat='trim')
    s.prism(pts,0.35,7.00,mat='wall',cap='roof')  # footprint-shaped auditorium block
    for a,b in [(5.85,6.18),(6.48,6.82)]:  # horizontal banding at roofline
        s.band(-27.3,21.7,-6.5,8.2,a,b,mat='trim',off=0.07)
    for u in range(-24,22,6):  # recessed brick columns + chevron capitals, S/N walls
        s.box(u-0.42,u+0.42,8.05,8.32,0.35,7.0,mat='wall'); s.box(u-0.42,u+0.42,-6.72,-6.45,0.35,7.0,mat='wall')
        for i,d in enumerate((-0.30,0,0.30)): s.box(u+d-0.16,u+d+0.16,8.30,8.48,6.02+i*0.22,6.30+i*0.22,mat='trim')
    for i,h in enumerate((7.55,7.95,8.35)):  # stepped parapet rising to SE corner
        s.box(-27.3+i*2.2,-14.0,7.95,8.35,7.0,h,mat='wall')
    s.box(-14.0,21.7,7.95,8.35,7.0,7.45,mat='wall'); s.box(-27.3,16.5,-6.75,-6.35,7.0,7.45,mat='wall')
    bk(8.22,-19.5,2.4,0.35,3.25,'door',m='roof')  # SE double-door entrance
    bk(8.22,-22.6,1.5,0.85,2.85,m='roof'); bk(8.22,-16.4,1.5,0.85,2.85,m='roof')  # poster cases
    s.box(-23.4,-15.6,8.2,10.85,3.35,3.95,mat='accent')  # stepped marquee, full scale
    s.box(-22.5,-16.5,8.2,10.35,3.95,4.42,mat='trim'); s.box(-21.6,-17.4,8.2,9.85,4.42,4.82,mat='accent')
    for u in (-23.0,-16.0): s.column(u,10.55,0,3.35,0.09)
    s.box(-19.95,-19.05,8.0,10.55,4.82,11.55,mat='accent')  # vertical CENTRAL blade (no lettering)
    s.box(-20.08,-18.92,10.42,10.68,4.82,11.55,mat='trim')
    for u in (-10,2,14): fr(-6.52,u,0.9,5.55,6.35,m='roof')  # small high vents only, N wall
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0/total 8.2 m from Section 7/photos; Overture height 6.557011604309082. Match: score 63.2 at 0.2m name-sim 0.93 Central Theatre",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
