#!/usr/bin/env python3
"""Robinson, Col. William H., House (77001035), 127 4th Ave., NE, Mayville.
Evidence read/viewed 2026-12-30: 2.5-story wood-frame house ~38x52ft, hip-roofed rectangular volume, octagonal tower NE corner, 1-story Ionic porch SE, lower 2-story gabled extension, semicircular stair tower south, brick chimney. Photo viewed (facade east+north).
Match: confident: score 36.6, dist 3.4m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001035'; NAME='Robinson, Col. William H., House'; GERS='c4b5ab49-7840-4d64-9042-2db3ad786f35'
ANG=0; EAVE=7.0; TOTAL=10.2
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.28, 0.36, 0.4, 1]; TEXTURE='clapboard'
ANCHOR=(-97.3225847, 47.5029122)
FOOTPRINTS=[
 {"gersId": 'c4b5ab49-7840-4d64-9042-2db3ad786f35', "version": 2, "outline": [[-97.3227629, 47.5029269], [-97.3227205, 47.5028472], [-97.3226811, 47.5028568], [-97.3226668, 47.50283], [-97.3225372, 47.5028614], [-97.3225409, 47.5028683], [-97.3224905, 47.5028805], [-97.3225035, 47.5029048], [-97.3225133, 47.5029024], [-97.3225332, 47.5029398], [-97.3225251, 47.5029501], [-97.3225313, 47.5029676], [-97.322557, 47.5029768], [-97.3225819, 47.5029705], [-97.3226003, 47.5029472], [-97.3226093, 47.5029642], [-97.3227629, 47.5029269]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000002df7b825a85458c0abe39de85fc04740ec4fe273a75458c04d710b4c5dc0474063e2a0cea65458c01e49939c5dc047405160a692a65458c04eb9c2bb5cc04740946f1173a45458c0dcb529c35dc04740d6479682a45458c0fa580bfd5dc0474053b131afa35458c0e8a562635ec047401d56b8e5a35458c02f803a2f5fc047409a01d30ea45458c03b8a181b5fc04740f3774a62a45458c0ab6dd45460c04740e7285140a45458c08d823bab60c04740ed5b525aa45458c04b79083e61c0474023861dc6a45458c0c852358b61c0474005b28d2ea55458c0282d5c5661c04740828bba7ba55458c0b1cee79260c04740ab387aa1a55458c08707832161c047402df7b825a85458c0abe39de85fc04740',-97.3225847,47.5029122)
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
    s.walls(X(0.15),X(0.82),Y(0.18),Y(0.85),0,7.0)
    s.roof_hip(X(0.15),X(0.82),Y(0.18),Y(0.85),7.0,10.0,inset=min(WD,DP)*0.22)
    s.walls(X(0.02),X(0.15),Y(0.35),Y(0.75),0,5.6)
    s.roof_gable(X(0.02),X(0.15),Y(0.35),Y(0.75),5.6,8.2,axis='u')
    s.walls(X(0.55),X(0.95),Y(0.02),Y(0.18),0,3.3)
    s.roof_shed_v(X(0.55),X(0.95),Y(0.02),Y(0.18),3.3,3.9)
    s.cyl(X(0.86),Y(0.86),2.2,0,8.2,mat='wall',seg=8)
    s.cone(X(0.86),Y(0.86),2.7,8.2,11.2,seg=8)
    s.cyl(X(0.48),Y(0.14),1.6,0,6.4,mat='wall',seg=10)
    s.cone(X(0.48),Y(0.14),1.9,6.4,8.4,seg=10)

def identity(s):
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.85))),0.250,1.15,0.15,2.90,"door")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.85))),0.500,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.85))),0.833,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.85))),0.167,1.1,4.0,6.5,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.85))),0.500,1.1,4.0,6.5,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.85))),0.833,1.1,4.0,6.5,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.167,1.1,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.500,1.1,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.833,1.1,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.167,1.1,4.0,6.5,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.500,1.1,4.0,6.5,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.833,1.1,4.0,6.5,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.167,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.500,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.833,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.167,1.1,4.0,6.5,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.500,1.1,4.0,6.5,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.833,1.1,4.0,6.5,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.15),Y(0.18))),0.250,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.15),Y(0.18))),0.750,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.15),Y(0.18))),0.250,1.0,4.0,6.5,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.15),Y(0.18))),0.750,1.0,4.0,6.5,"rect")
    s.dormer(X(0.45),Y(0.32),'S',6.8,w=1.4,h=1.5)

def finish(s):
    s.chimney(X(0.42),Y(0.60),8.8,10.8,0.8)
    s.steps(((X(0.55),Y(0.02)),(X(0.95),Y(0.02))),0.4,w=1.8,top=0.7,n=4)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.cyl(X(0.48),Y(0.10),2.05,0,7.0,mat='wall',seg=12); s.cone(X(0.48),Y(0.10),2.35,7.0,9.2,seg=12)  # semicircular stair tower enlarged
    for f in (0.333,0.667): s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.85))),f,1.05,4.1,6.3)  # regular sash rhythm, east upper
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.85))),0.667,1.05,1.1,3.1)
    s.box(X(0.38),X(0.46),Y(0.56),Y(0.64),7.5,10.8,mat='wall')  # chimney rooted into roof mass
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 10.2m from Section 7/photo proportions; Overture height 6.537410259246826.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
