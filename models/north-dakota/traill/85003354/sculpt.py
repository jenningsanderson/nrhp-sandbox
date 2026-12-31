#!/usr/bin/env python3
"""Grinager Mercantile Building (85003354), 37 Main St. E, Mayville.
Evidence read/viewed 2026-12-30: 1-story rose-brick mercantile 1899, elaborate Victorian Gothic false-front gable (north) with sandstone acanthus frieze, bracketed cornice/coping, central brick Roman arch between sandstone-capped posts, dentil cornice, buff brick side walls, remodelled storefront. Photo viewed (from north, historic).
Match: confident: score 38.3, dist 1.7m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='85003354'; NAME='Grinager Mercantile Building'; GERS='07f1a88b-b867-4a12-8323-e0ffcc7f85f1'
ANG=0; EAVE=4.7; TOTAL=7.6
WALL=[0.62, 0.4, 0.34, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.8, 0.72, 0.6, 1]; TEXTURE='brick'
ANCHOR=(-97.325603, 47.5001347)
FOOTPRINTS=[
 {"gersId": '07f1a88b-b867-4a12-8323-e0ffcc7f85f1', "version": 1, "outline": [[-97.3254858, 47.5000383], [-97.3255947, 47.5002429], [-97.325692, 47.5002193], [-97.3256595, 47.5001583], [-97.3255831, 47.5000147], [-97.3254858, 47.5000383]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000fe9364c2d45458c0ac9f484101c047400f10278bd65458c032c797f507c0474068244223d85458c0fc299f2f07c047406e88f19ad75458c057a9ea2f05c0474057a87f5ad65458c07702507b00c04740fe9364c2d45458c0ac9f484101c04740',-97.325603,47.5001347)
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
    s.walls(X(0.05),X(0.95),Y(0.10),Y(0.92),0,4.7)
    s.box(X(0.05),X(0.95),Y(0.10),Y(0.92),4.7,5.4,mat='roof')
    s.box(X(0.30),X(0.70),Y(0.86),Y(0.97),4.7,6.6,mat='wall')
    s.pyramid(X(0.50),Y(0.915),3.2,0.9,6.6,7.6,mat='wall')

def identity(s):
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.167,1.7,0.6,3.8,"rect")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.500,1.7,0.15,3.10,"door")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.833,1.7,0.6,3.8,"rect")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.250,1.0,1.4,3.5,"arch")
    s.win(((X(0.95),Y(0.10)),(X(0.95),Y(0.92))),0.750,1.0,1.4,3.5,"arch")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.250,1.0,1.4,3.5,"arch")
    s.win(((X(0.95),Y(0.10)),(X(0.05),Y(0.10))),0.750,1.0,1.4,3.5,"arch")
    s.win(((X(0.30),Y(0.97)),(X(0.70),Y(0.97))),0.5,1.5,5.0,6.4,'arch')

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.10),Y(0.92),4.35,4.8,mat='accent',off=0.10)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.box(X(0.22),X(0.78),Y(0.88),Y(0.97),4.7,7.0,mat='wall'); s.pyramid(X(0.50),Y(0.915),4.6,1.1,7.0,8.6,mat='wall')  # false-front gable enlarged
    s.box(X(0.24),X(0.76),Y(0.955),Y(0.985),5.9,6.5,mat='accent')  # acanthus frieze band
    s.win(((X(0.22),Y(0.97)),(X(0.78),Y(0.97))),0.5,2.2,4.9,6.9,'arch')  # central Roman arch
    for f in (0.24,0.76): s.box(X(f)-0.35,X(f)+0.35,Y(0.93),Y(0.985),4.7,7.1,mat='accent')  # sandstone-capped posts
    s.brackets(((X(0.05),Y(0.96)),(X(0.95),Y(0.96))),4.4,n=14)
    for f in (0.22,0.78): s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),f,3.0,0.5,3.9)  # storefronts
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.7m, total 7.6m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
