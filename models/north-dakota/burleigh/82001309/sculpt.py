#!/usr/bin/env python3
"""Bismarck Tribune Building (82001309), 22 N. 4th St., Bismarck.
Evidence read/viewed 2026-12-30: Tribune Building 1920 Prairie School: 2 stories, 50ft Fourth (east) x 140ft Thayer (north), deep-red Hebron brick + cream terra-cotta, pilasters 3 bays east/7 north, fretwork stringcourse + parapet coping, diamond terra-cotta panels, rounded-arch centre east parapet, decorated entries + First Printers relief. Photo viewed (from southeast). Footprint 3883m2 merged block; north-strip portion modelled.
Match: merged block footprint; portion modelled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='82001309'; NAME='Bismarck Tribune Building'; GERS='7e8d7d96-ab9f-4bd6-a6cf-6c162c352a6b'
ANG=0; EAVE=8.2; TOTAL=9.4
WALL=[0.48, 0.24, 0.2, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-100.786586, 46.8070088)
FOOTPRINTS=[
 {"gersId": '7e8d7d96-ab9f-4bd6-a6cf-6c162c352a6b', "version": 2, "outline": [[-100.786319, 46.806593], [-100.786298, 46.807418], [-100.786853, 46.807424], [-100.786874, 46.8066], [-100.786319, 46.806593]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004d4eed0c533259c05d177e703e67474041bad8b4523259c0d2191879596747409b70afcc5b3259c0b4006dab59674740a704c4245c3259c0107a36ab3e6747404d4eed0c533259c05d177e703e674740',-100.786586,46.8070088)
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
    s.walls(X(0.03),X(0.97),Y(0.76),Y(0.97),0,8.2)
    s.box(X(0.03),X(0.97),Y(0.76),Y(0.97),8.2,9.1,mat='roof')
    s.box(X(0.93),X(0.99),Y(0.80),Y(0.93),8.2,9.4,mat='wall')
    s.win(((X(0.99),Y(0.80)),(X(0.99),Y(0.93))),0.5,1.4,8.3,9.3,'arch')

def identity(s):
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.071,1.6,0.7,3.8,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.214,1.6,0.7,3.8,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.357,1.6,0.7,3.8,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.500,1.6,0.7,3.8,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.643,1.6,0.7,3.8,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.786,1.6,0.7,3.8,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.929,1.6,0.7,3.8,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.071,1.6,4.8,7.4,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.214,1.6,4.8,7.4,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.357,1.6,4.8,7.4,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.500,1.6,4.8,7.4,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.643,1.6,4.8,7.4,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.786,1.6,4.8,7.4,"rect")
    s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),0.929,1.6,4.8,7.4,"rect")
    s.win(((X(0.97),Y(0.76)),(X(0.97),Y(0.97))),0.167,1.4,0.7,3.8,"rect")
    s.win(((X(0.97),Y(0.76)),(X(0.97),Y(0.97))),0.500,1.4,0.15,3.10,"door")
    s.win(((X(0.97),Y(0.76)),(X(0.97),Y(0.97))),0.833,1.4,0.7,3.8,"rect")
    s.win(((X(0.97),Y(0.76)),(X(0.97),Y(0.97))),0.167,1.4,4.8,7.4,"rect")
    s.win(((X(0.97),Y(0.76)),(X(0.97),Y(0.97))),0.500,1.4,4.8,7.4,"rect")
    s.win(((X(0.97),Y(0.76)),(X(0.97),Y(0.97))),0.833,1.4,4.8,7.4,"rect")

def finish(s):
    s.band(X(0.03),X(0.97),Y(0.76),Y(0.97),7.6,8.15,mat='accent',off=0.10)
    s.band(X(0.03),X(0.97),Y(0.76),Y(0.97),4.05,4.45,mat='accent',off=0.07)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for i in range(8): s.box(X(0.03+i*0.134)-0.32,X(0.03+i*0.134)+0.32,Y(0.962),Y(0.973),0.6,8.2,mat='accent')  # pilasters, 7 north bays
    for f in (0.80,0.865,0.93): s.box(X(0.968),X(0.983),Y(f)-0.32,Y(f)+0.32,0.6,8.2,mat='accent')  # pilasters, 3 east bays
    for i in range(7): s.win(((X(0.03),Y(0.97)),(X(0.97),Y(0.97))),(i+0.5)/7,0.85,6.15,7.15,'disc')  # diamond terra-cotta panels (discs)
    s.brackets(((X(0.03),Y(0.99)),(X(0.97),Y(0.99))),7.65,n=24)  # fretwork stringcourse
    s.box(X(0.90),X(1.0),Y(0.79),Y(0.94),8.2,9.9,mat='wall'); s.win(((X(1.0),Y(0.79)),(X(1.0),Y(0.94))),0.5,1.7,8.4,9.7,'arch')  # rounded-arch centre parapet, east
    s.band(X(0.03),X(0.97),Y(0.76),Y(0.97),8.15,8.75,mat='accent',off=0.18)  # parapet coping silhouette
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m, total 9.4m from Section 7/photo proportions; Overture height 6.719429969787598.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
