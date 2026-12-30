#!/usr/bin/env python3
"""Edinburg WPA Auditorium (13000863), 67 Main St., Edinburg.
Evidence read/viewed 2026-12-30: Edinburg WPA Auditorium Art Deco/Moderne, 100x40ft with center projection on main facade, cement stucco over wood studs simulating monumental concrete, concrete/rubble fieldstone foundation visible at entrance, longspan truss roof, raised main floor 7ft above sidewalk, former monumental exterior stair removed c.1990. Photos placeholder; figures in Text PDF. Section 7 read.
Match: assumptive: nearest footprint 11.4m score 28.6, 100x40ft auditorium in outline; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='13000863'; NAME='Edinburg WPA Auditorium'; GERS='63f05c42-bbab-4ad5-a9d5-8506a2bc7065'
ANG=64.9; EAVE=7.5; TOTAL=10.0
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.55, 0.5, 0.42, 1]; TEXTURE='stucco'
ANCHOR=(-97.863788925,48.4964943)
FOOTPRINTS=[
 {"gersId": '63f05c42-bbab-4ad5-a9d5-8506a2bc7065', "version": 1, "outline": [[-97.8636023, 48.4964987], [-97.8639016, 48.4965929], [-97.8639755, 48.4964899], [-97.8636763, 48.4963957], [-97.8636023, 48.4964987]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000006d09442457758c0d580f7448d3f484093bdef294a7758c081762c5b903f4840e542e55f4b7758c0aca525fb8c3f484023b5f578467758c001b0f0e4893f484006d09442457758c0d580f7448d3f4840',-97.863788925,48.4964943)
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
    s.walls(X(0.05),X(0.95),Y(0.12),Y(0.88),0,7.5)
    s.box(X(0.05),X(0.95),Y(0.12),Y(0.88),7.5,8.05,mat="roof")
    s.walls(X(0.38),X(0.62),Y(0.0),Y(0.14),0,6.0)
    s.box(X(0.38),X(0.62),Y(0.0),Y(0.14),6.0,6.6,mat="roof")

def identity(s):
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.100,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.300,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.500,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.700,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.900,1.2,3.2,6.2,"rect")
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.083,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.083,1.2,3.2,6.2,"rect")
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.250,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.250,1.2,3.2,6.2,"rect")
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.417,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.417,1.2,3.2,6.2,"rect")
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.583,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.583,1.2,3.2,6.2,"rect")
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.750,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.750,1.2,3.2,6.2,"rect")
    s.win(((X(0.95),Y(0.12)),(X(0.95),Y(0.88))),0.917,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.88)),(X(0.05),Y(0.12))),0.917,1.2,3.2,6.2,"rect")
    s.win(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.5,1.8,0.15,3.0,"door")

def finish(s):
    s.box(X(0.33999999999999997),X(0.66),Y(0.12)-0.14,Y(0.12)+0.02,6.65,7.35,mat="trim")
    s.steps(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# stepped Art Deco pylons flanking centre projection, raised-floor stair
    for f,h in ((0.30,8.6),(0.36,9.4),(0.64,9.4),(0.70,8.6)):
        s.box(X(f)-0.42,X(f)+0.42,Y(0.0)-0.25,Y(0.14),0,h,mat="wall")
        s.box(X(f)-0.52,X(f)+0.52,Y(0.0)-0.32,Y(0.14),h,h+0.3,mat="trim")
    s.box(X(0.38),X(0.62),Y(0.0)-0.30,Y(0.14),6.6,8.9,mat="wall")
    s.box(X(0.36),X(0.64),Y(0.0)-0.38,Y(0.14),8.9,9.25,mat="trim")
    s.win(((X(0.38),Y(0.0)),(X(0.62),Y(0.0))),0.5,2.0,2.2,6.2,"rect")
    s.steps(((X(0.05),Y(0.12)),(X(0.95),Y(0.12))),0.5,w=6.0,top=2.1,n=7)
    s.band(X(0.05),X(0.95),Y(0.12),Y(0.88),0,1.9,mat="accent",off=0.06)
    s.band(X(0.05),X(0.95),Y(0.12),Y(0.88),7.15,7.55,mat="trim",off=0.07)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m, total 10.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
