#!/usr/bin/env python3
"""Strand Theatre (04000299), 618 Hill Ave., Grafton.
Evidence read/viewed 2026-12-30: Art Moderne 3-story theatre 1946-47, L plan 34x131.5ft lobby/auditorium plus 16x40ft boiler/apartment wing at SE; flat roof coped parapets; stucco brick N/S/E walls; west facade porcelain-enameled steel panels, marquee with attraction board, curved ticket booth, poster frames, six entry doors, horizontal louvers. Section 7 read; Photos PDF fetched.
Match: reassigned: named Strand Twin Theatres footprint 355m2 dist 3.7m score 57; top candidate is 37x5m facade strip, rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='04000299'; NAME='Strand Theatre'; GERS='2f08fc41-50a8-4cd5-b7df-66130452cfbb'
ANG=-89.5; EAVE=9.5; TOTAL=10.2
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.65, 0.2, 0.16, 1]; TEXTURE='stucco'
ANCHOR=(-97.41074499999999,48.41814184)
FOOTPRINTS=[
 {"gersId": '2f08fc41-50a8-4cd5-b7df-66130452cfbb', "version": 1, "outline": [[-97.4105036, 48.4181764], [-97.4107128, 48.4181764], [-97.4110025, 48.4181764], [-97.4110025, 48.41809], [-97.4105036, 48.41809], [-97.4105036, 48.4181764]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000fa38e4b0455a58c0c1fae4cd863548401c03571e495a58c0c1fae4cd86354840c0046edd4d5a58c0c1fae4cd86354840c0046edd4d5a58c06f641ef983354840fa38e4b0455a58c06f641ef983354840fa38e4b0455a58c0c1fae4cd86354840',-97.41074499999999,48.41814184)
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
    s.walls(X(0.03),X(0.97),Y(0.15),Y(0.85),0,9.5)
    s.box(X(0.03),X(0.97),Y(0.15),Y(0.85),9.5,10.2,mat="roof")
    s.walls(X(0.78),X(0.97),Y(0.85),Y(1.0),0,6.5)
    s.box(X(0.78),X(0.97),Y(0.85),Y(1.0),6.5,7.0,mat="roof")

def identity(s):
    s.win(((X(0.97),Y(0.15)),(X(0.97),Y(0.85))),0.100,1.1,5.5,8.2,"rect")
    s.win(((X(0.03),Y(0.85)),(X(0.03),Y(0.15))),0.100,1.1,5.5,8.2,"rect")
    s.win(((X(0.97),Y(0.15)),(X(0.97),Y(0.85))),0.300,1.1,5.5,8.2,"rect")
    s.win(((X(0.03),Y(0.85)),(X(0.03),Y(0.15))),0.300,1.1,5.5,8.2,"rect")
    s.win(((X(0.97),Y(0.15)),(X(0.97),Y(0.85))),0.500,1.1,5.5,8.2,"rect")
    s.win(((X(0.03),Y(0.85)),(X(0.03),Y(0.15))),0.500,1.1,5.5,8.2,"rect")
    s.win(((X(0.97),Y(0.15)),(X(0.97),Y(0.85))),0.700,1.1,5.5,8.2,"rect")
    s.win(((X(0.03),Y(0.85)),(X(0.03),Y(0.15))),0.700,1.1,5.5,8.2,"rect")
    s.win(((X(0.97),Y(0.15)),(X(0.97),Y(0.85))),0.900,1.1,5.5,8.2,"rect")
    s.win(((X(0.03),Y(0.85)),(X(0.03),Y(0.15))),0.900,1.1,5.5,8.2,"rect")
    s.win(((X(0.03),Y(0.15)),(X(0.97),Y(0.15))),0.5,3.2,0.15,3.4,"door")

def finish(s):
    s.band(X(0.03),X(0.97),Y(0.15),Y(0.85),8.95,9.5,mat="trim",off=0.09)
    s.band(X(0.03),X(0.97),Y(0.15),Y(0.85),0,0.9,mat="accent",off=0.07)
    s.box(X(0.28),X(0.72),Y(0.15)-2.6,Y(0.15)+0.1,3.6,4.7,mat="accent")
    s.cyl(X(0.5),Y(0.15)-1.2,1.1,0,3.6,mat="trim",seg=12)
    s.box(X(0.33999999999999997),X(0.66),Y(0.15)-0.14,Y(0.15)+0.02,8.25,8.95,mat="trim")

def stage5(s):
# porcelain-panel west facade (front), big marquee + attraction board, 6 doors
    s.seg((X(0.03),Y(0.15)-0.12),(X(0.97),Y(0.15)-0.12),0,9.5,"trim",off=0.0)
    for f in (0.18,0.34,0.66,0.82):
        s.box(X(f)-0.07,X(f)+0.07,Y(0.15)-0.24,Y(0.15)-0.10,0.2,9.3,mat="accent")
    s.box(X(0.16),X(0.84),Y(0.15)-3.4,Y(0.15)-0.1,4.4,5.9,mat="accent")
    s.box(X(0.20),X(0.80),Y(0.15)-3.45,Y(0.15)-3.30,4.65,5.65,mat="trim")
    s.box(X(0.42),X(0.58),Y(0.15)-3.2,Y(0.15)-0.1,5.9,9.2,mat="accent")
    s.box(X(0.45),X(0.55),Y(0.15)-3.28,Y(0.15)-3.16,6.2,8.9,mat="trim")
    for t in (0.14,0.26,0.38,0.62,0.74,0.86):
        s.win(((X(0.03),Y(0.15)),(X(0.97),Y(0.15))),t,1.05,0.1,3.3,"door")
    for f in (0.10,0.90):
        s.box(X(f)-0.65,X(f)+0.65,Y(0.15)-0.30,Y(0.15)-0.12,1.2,3.4,mat="accent")
    s.cyl(X(0.5),Y(0.15)-1.7,1.35,0,4.4,mat="trim",seg=16)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5m, total 10.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
