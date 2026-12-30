#!/usr/bin/env python3
"""Locke Block (86001915), 405 Fifth St., Devils Lake.
Evidence read/viewed 2026-12-30: Locke Block 1909 4-story steel-frame retail/residential, brown pressed brick facades tan common brick south/east, flat roof, light tan brick quoins NW/NE/SW corners, dentiled consoled limestone cornice limestone-coped parapet, flat limestone lintels continuous sill bands 2nd-4th, single/double/triple double-hung windows, limestone plaque west, wooden pent roof over shop windows west/north, altered storefronts. Section 7 read; Photos PDF fetched.
Match: certain: point-in footprint score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='86001915'; NAME='Locke Block'; GERS='3c5391e7-2bce-4466-9c69-178c1152b645'
ANG=-90.5; EAVE=15.0; TOTAL=16.0
WALL=[0.5, 0.32, 0.24, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.84, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-98.8597957,48.112551425)
FOOTPRINTS=[
 {"gersId": '3c5391e7-2bce-4466-9c69-178c1152b645', "version": 1, "outline": [[-98.8597061, 48.1126785], [-98.8598822, 48.1126795], [-98.8598853, 48.1124243], [-98.8597092, 48.1124234], [-98.8597061, 48.1126785]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000fdeabb6c05b758c02e3bc43f6c0e484067da594f08b758c0feb627486c0e4840ea735a5c08b758c04ae361eb630e48408084bc7905b758c00e27d5e3630e4840fdeabb6c05b758c02e3bc43f6c0e4840',-98.8597957,48.112551425)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.05),X(0.95),Y(0.05),Y(0.95),0,15.0)
    s.box(X(0.05),X(0.95),Y(0.05),Y(0.95),15.0,16.0,mat="roof")

def identity(s):
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.100,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.300,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.700,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.900,1.6,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.6,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.6,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.6,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.6,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.6,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.6,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.100,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.300,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.500,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.700,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.900,1.2,5.2,8.0,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.2,5.2,8.0,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.2,5.2,8.0,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.2,5.2,8.0,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.2,5.2,8.0,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.2,5.2,8.0,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.2,5.2,8.0,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.100,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.300,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.500,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.700,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.900,1.2,9.0,11.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.2,9.0,11.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.2,9.0,11.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.2,9.0,11.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.2,9.0,11.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.2,9.0,11.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.2,9.0,11.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.100,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.300,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.500,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.700,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.900,1.1,12.6,14.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.1,12.6,14.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.1,12.6,14.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.1,12.6,14.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.1,12.6,14.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.1,12.6,14.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.1,12.6,14.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.5,1.7,0.15,3.4,"door")

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),14.45,15.0,mat="trim",off=0.09)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),0,0.9,mat="accent",off=0.07)
    s.roof_shed_v(X(0.05),X(0.95),Y(0.05)-1.5,Y(0.05)+0.1,3.9,4.5)
    s.box(X(0.33999999999999997),X(0.66),Y(0.05)-0.14,Y(0.05)+0.02,4.050000000000001,4.75,mat="trim")

def stage5(s):
# dentiled consoled cornice, quoins, sill bands, plaque, pent roofs, side windows
    s.brackets(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),15.05,n=22)
    s.brackets(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),15.05,n=22)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),15.0,15.42,mat="trim",off=0.08)
    for fx,fy in ((0.05,0.05),(0.95,0.05),(0.05,0.95)):
        for i in range(10):
            s.box(X(fx)-0.30,X(fx)+0.30,Y(fy)-0.30,Y(fy)+0.30,0.5+i*1.45,1.15+i*1.45,mat="trim")
    for h in (6.15,9.75,13.35):
        s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),h,h+0.26,mat="trim",off=0.06)
    s.box(X(0.44),X(0.56),Y(0.05)-0.18,Y(0.05)-0.04,10.6,12.1,mat="trim")
    s.roof_shed_u(X(0.95)-0.1,X(0.95)+1.5,Y(0.05),Y(0.95),4.5,3.9)
    for t in (0.2,0.4,0.6,0.8):
        for h0,h1 in ((4.9,7.1),(8.5,10.7),(12.1,14.3)):
            s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),t,1.15,h0,h1,"rect")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 15.0m, total 16.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
