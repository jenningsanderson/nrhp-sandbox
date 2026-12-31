#!/usr/bin/env python3
"""Delchar Theater (85002831), 20 W. Main St., Mayville.
Evidence read/viewed 2026-12-30: 1.5-story tan raked-brick Art Deco theatre 1927, brown brick perimeter band, cubic form, large flat-arch facade opening (south) with recessed ticket booth + double doors, 1945 neon marquee, two 1/1 upper windows, 19/27 date numerals, simple brick cornice. Photo viewed (from south).
Match: confident: score 39.3, dist 0.7m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='85002831'; NAME='Delchar Theater'; GERS='868de78c-d79a-4c8a-957e-5cecc8456b44'
ANG=0; EAVE=6.4; TOTAL=7.1
WALL=[0.76, 0.64, 0.48, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.42, 0.26, 0.18, 1]; TEXTURE='brick'
ANCHOR=(-97.3269884, 47.5003023)
FOOTPRINTS=[
 {"gersId": '868de78c-d79a-4c8a-957e-5cecc8456b44', "version": 1, "outline": [[-97.3270152, 47.5001012], [-97.3268175, 47.5001492], [-97.3269335, 47.5003669], [-97.326989, 47.5004712], [-97.3271866, 47.5004232], [-97.3270152, 47.5001012]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000e05229d1ed5458c05e58ed5003c04740ac90f293ea5458c06f8f94e304c04740e09d7c7aec5458c01ec0c7050cc04740b6494563ed5458c0814bb6700fc0474020ac10a0f05458c070140fde0dc04740e05229d1ed5458c05e58ed5003c04740',-97.3269884,47.5003023)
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
    s.walls(X(0.10),X(0.90),Y(0.12),Y(0.92),0,6.4)
    s.box(X(0.10),X(0.90),Y(0.12),Y(0.92),6.4,7.1,mat='roof')

def identity(s):
    s.win(((X(0.90),Y(0.12)),(X(0.10),Y(0.12))),0.250,1.0,4.4,5.9,"rect")
    s.win(((X(0.90),Y(0.12)),(X(0.10),Y(0.12))),0.750,1.0,4.4,5.9,"rect")
    s.win(((X(0.90),Y(0.12)),(X(0.90),Y(0.92))),0.167,1.0,1.2,3.4,"rect")
    s.win(((X(0.90),Y(0.12)),(X(0.90),Y(0.92))),0.500,1.0,1.2,3.4,"rect")
    s.win(((X(0.90),Y(0.12)),(X(0.90),Y(0.92))),0.833,1.0,1.2,3.4,"rect")
    s.win(((X(0.10),Y(0.12)),(X(0.90),Y(0.12))),0.5,6.5,0.4,5.2,'arch')
    s.box(X(0.42),X(0.58),Y(0.02),Y(0.12),0,2.9,mat='trim')
    s.box(X(0.28),X(0.72),Y(-0.06),Y(0.10),3.1,3.75,mat='accent')
    s.box(X(0.47),X(0.53),Y(-0.02),Y(0.08),3.75,6.2,mat='accent')

def finish(s):
    s.band(X(0.10),X(0.90),Y(0.12),Y(0.92),6.05,6.45,mat='accent',off=0.09)
    s.band(X(0.10),X(0.90),Y(0.12),Y(0.92),0,0.5,mat='accent',off=0.07)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.box(X(0.20),X(0.80),Y(0.045),Y(0.13),0.3,5.5,mat='accent')  # large flat-arch facade opening field
    s.box(X(0.40),X(0.60),Y(-0.01),Y(0.10),0,3.0,mat='trim')  # recessed ticket booth, proud of opening
    s.win(((X(0.40),Y(-0.01)),(X(0.60),Y(-0.01))),0.5,1.6,0.15,2.7,'door')
    for f in (0.30,0.70): s.box(X(f)-0.55,X(f)+0.55,Y(0.02),Y(0.10),5.55,6.25,mat='trim')  # 19 / 27 numeral plaques
    s.brackets(((X(0.26),Y(-0.07)),(X(0.74),Y(-0.07))),3.15,n=12)  # marquee soffit bulbs/brackets
    s.box(X(0.26),X(0.74),Y(-0.08),Y(0.10),3.75,4.05,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m, total 7.1m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
