#!/usr/bin/env python3
"""Bangs--Wineman Block (85002797), 402--408 Fourth St., Devils Lake.
Evidence read/viewed 2026-12-30: Bangs-Wineman Block 3-story brick commercial/opera block, raised parapets Fourth Street/Fourth Avenue, brick parapet panelling dentilled cornice patterned brickwork, red sandstone coquillons, Chicago-style 3-part windows west 2nd/3rd floors, double-hung north, altered storefronts varied materials signage, 1-story concrete-block alley addition excluded. Section 7 read; Photos PDF fetched.
Match: reassigned: named Bangs-Wineman Block footprint 776m2; GIS point ~900m north, top candidate rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='85002797'; NAME='Bangs--Wineman Block'; GERS='1ca4fd16-9b54-4a27-a474-9f3b8010992d'
ANG=-169.2; EAVE=12.0; TOTAL=13.0
WALL=[0.6, 0.34, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.72, 0.4, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-98.86016488571428,48.11143808571428)
FOOTPRINTS=[
 {"gersId": '1ca4fd16-9b54-4a27-a474-9f3b8010992d', "version": 1, "outline": [[-98.860143, 48.1114376], [-98.8601405, 48.1116501], [-98.8603391, 48.1116511], [-98.8603438, 48.1112625], [-98.860023, 48.1112607], [-98.8600213, 48.111402], [-98.8601435, 48.1114026], [-98.860143, 48.1114376]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000800000088b839950cb758c0bac55796430e4840c45dbd8a0cb758c02d0cec8c4a0e4840167ebacb0fb758c0fe874f954a0e48403f1471df0fb758c0b7627fd93d0e4840b3b3e89d0ab758c040ea65ca3d0e48404257c7960ab758c0c05ab56b420e48407d9752970cb758c03dd8bd70420e484088b839950cb758c0bac55796430e4840',-98.86016488571428,48.11143808571428)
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
    s.walls(X(0.05),X(0.95),Y(0.05),Y(0.95),0,12.0)
    s.box(X(0.05),X(0.95),Y(0.05),Y(0.95),12.0,13.0,mat="roof")

def identity(s):
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.083,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.250,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.750,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.917,1.7,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.071,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.071,1.7,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.214,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.214,1.7,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.357,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.357,1.7,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.500,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.500,1.7,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.643,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.643,1.7,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.786,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.786,1.7,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.929,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.929,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.083,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.250,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.417,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.583,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.750,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.917,1.25,5.0,7.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.071,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.071,1.25,5.0,7.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.214,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.214,1.25,5.0,7.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.357,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.357,1.25,5.0,7.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.500,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.500,1.25,5.0,7.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.643,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.643,1.25,5.0,7.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.786,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.786,1.25,5.0,7.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.929,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.929,1.25,5.0,7.8,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.083,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.250,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.417,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.583,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.750,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.917,1.25,8.8,11.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.071,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.071,1.25,8.8,11.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.214,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.214,1.25,8.8,11.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.357,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.357,1.25,8.8,11.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.500,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.500,1.25,8.8,11.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.643,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.643,1.25,8.8,11.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.786,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.786,1.25,8.8,11.4,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.929,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.929,1.25,8.8,11.4,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.5,1.8,0.15,3.4,"door")

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),11.45,12.0,mat="trim",off=0.09)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),0,0.9,mat="accent",off=0.07)
    s.box(X(0.33999999999999997),X(0.66),Y(0.05)-0.14,Y(0.05)+0.02,4.050000000000001,4.75,mat="trim")
    s.box(X(0.050)-0.28,X(0.050)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.6,mat="trim")
    s.box(X(0.230)-0.28,X(0.230)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.6,mat="trim")
    s.box(X(0.410)-0.28,X(0.410)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.6,mat="trim")
    s.box(X(0.590)-0.28,X(0.590)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.6,mat="trim")
    s.box(X(0.770)-0.28,X(0.770)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.6,mat="trim")
    s.box(X(0.950)-0.28,X(0.950)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.6,mat="trim")

def stage5(s):
# raised parapets, dentilled cornice, Chicago 3-part windows, storefronts, oriel
    s.box(X(0.05),X(0.95),Y(0.05)-0.16,Y(0.05)+0.35,12.0,13.35,mat="wall")
    s.box(X(0.95)-0.35,X(0.95)+0.16,Y(0.05),Y(0.95),12.0,13.35,mat="wall")
    s.brackets(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),12.05,n=24)
    for f in (0.20,0.50,0.80):
        s.box(X(f)-0.85,X(f)+0.85,Y(0.05)-0.14,Y(0.05)-0.02,12.35,13.05,mat="trim")
    for t in (0.17,0.5,0.83):
        for h0,h1 in ((4.6,7.6),(8.4,11.2)):
            s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),t,2.6,h0,h1,"rect")
    for t in (0.14,0.32,0.68,0.86):
        s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),t,2.2,0.35,3.7,"rect")
    s.box(X(0.44),X(0.56),Y(0.05)-0.85,Y(0.05),4.4,11.4,mat="wall")
    s.win(((X(0.44),Y(0.05)-0.85),(X(0.56),Y(0.05)-0.85)),0.5,1.7,5.0,11.0,"rect")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.0m, total 13.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
