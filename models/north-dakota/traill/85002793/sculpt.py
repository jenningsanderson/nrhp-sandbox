#!/usr/bin/env python3
"""Goose River Bank (85002793), 45 Main St. E, Mayville.
Evidence read/viewed 2026-12-30: 2-story brick + pink cut sandstone bank, 50ft Main facade north, Roman-arch entrance, sandstone ground floor/sills/lintels/pilaster caps, central fluted pilasters + entablature + sandstone pediment with 1898 date/acanthus tympanum over fixed window, brick cornice, 2/1 sash upper, altered storefront. Photo viewed (from north).
Match: confident: point-in-footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='85002793'; NAME='Goose River Bank'; GERS='790bb411-c1a7-46ec-958e-6fd5678bf5a0'
ANG=0; EAVE=7.6; TOTAL=8.8
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.78, 0.62, 0.52, 1]; TEXTURE='brick'
ANCHOR=(-97.3249919, 47.5000831)
FOOTPRINTS=[
 {"gersId": '790bb411-c1a7-46ec-958e-6fd5678bf5a0', "version": 1, "outline": [[-97.3249972, 47.4999964], [-97.3248389, 47.5000348], [-97.324911, 47.5001703], [-97.3250908, 47.5001267], [-97.3250674, 47.5000827], [-97.3250459, 47.5000879], [-97.3249972, 47.4999964]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000a9520ec1cc5458c0120fcde1ffbf4740fefd1829ca5458c0536eec2301c0474015c78157cb5458c01b77949405c04740c08ea449ce5458c09f2dd62604c04740baff7ee7cd5458c0cfe5bcb502c04740bb8c518dcd5458c00ad05be102c04740a9520ec1cc5458c0120fcde1ffbf4740',-97.3249919,47.5000831)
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
    s.walls(X(0.05),X(0.95),Y(0.10),Y(0.92),0,7.6)
    s.box(X(0.05),X(0.95),Y(0.10),Y(0.92),7.6,8.4,mat='roof')

def identity(s):
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.220,1.3,0.15,3.10,"door")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.375,1.3,0.7,3.6,"arch")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.625,1.3,0.7,3.6,"arch")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.875,1.3,0.7,3.6,"arch")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.125,1.3,4.6,6.9,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.375,1.3,4.6,6.9,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.625,1.3,4.6,6.9,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.875,1.3,4.6,6.9,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.125,1.1,0.9,3.4,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.375,1.1,0.9,3.4,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.625,1.1,0.9,3.4,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.875,1.1,0.9,3.4,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.125,1.1,4.6,6.9,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.375,1.1,4.6,6.9,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.625,1.1,4.6,6.9,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.875,1.1,4.6,6.9,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.167,1.0,1.0,3.2,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.500,1.15,0.15,3.10,"door")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.833,1.0,1.0,3.2,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.167,1.0,4.6,6.9,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.500,1.0,4.6,6.9,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.833,1.0,4.6,6.9,"rect")
    s.box(X(0.36),X(0.64),Y(0.88),Y(0.97),7.6,8.6,mat='accent')
    s.pyramid(X(0.50),Y(0.925),2.6,0.8,8.6,9.4,mat='accent')

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.10),Y(0.92),0,0.8,mat='accent',off=0.05)
    s.band(X(0.05),X(0.95),Y(0.10),Y(0.92),7.25,7.75,mat='trim',off=0.10)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.box(X(0.30),X(0.70),Y(0.90),Y(0.96),7.0,7.9,mat='accent')  # entablature
    s.pyramid(X(0.50),Y(0.945),4.4,0.85,7.9,9.6,mat='accent')  # sandstone pediment enlarged
    for f in (0.34,0.66): s.box(X(f)-0.35,X(f)+0.35,Y(0.905),Y(0.945),3.9,7.0,mat='accent')  # fluted pilasters
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.5,2.0,0.2,3.8,'arch')  # Roman-arch entrance
    s.band(X(0.05),X(0.95),Y(0.10),Y(0.92),3.85,4.2,mat='accent',off=0.09)
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, total 8.8m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
