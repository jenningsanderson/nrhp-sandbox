#!/usr/bin/env python3
"""Wetumka Cemetery Pavilion and Fence (88001391), E of Wetumka, Wetumka.
Evidence: 1935-36 WPA cemetery pavilion 20x23ft undressed uncoursed native sandstone, flat roof parapet stepped front, double doorway, symmetric wood-sash windows; circular stone watertower 15ft tall immediately rear, 845ft stone fence west (fence/tower are structures, tower modelled as rear cylinder, fence not modelled). Photos fence/front/side viewed.
MATCH: polygon-overlap 1.00 score30 area41 exactly nomination 43m2; dist127m is to cemetery/fence point, size+overlap convergence; GERS da63f0ce-844b-4c31-8100-2fe459c64f1f v2 score 30.0 dist 127.5m area 41.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 6.0m at 88.2deg, v depth 6.9m, front at +v, centre offset (0.0,-0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001391"; NAME='Wetumka Cemetery Pavilion and Fence'; GERS="da63f0ce-844b-4c31-8100-2fe459c64f1f"
ANG=88.2; EAVE=4.2; TOTAL=4.7; W=6.0; D=6.9; CU=0.0; CV=-0.0
WALL=[0.5, 0.42, 0.33, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.28, 0.25, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.20877010,35.23709638)
FOOTPRINTS=[{'gersId': 'da63f0ce-844b-4c31-8100-2fe459c64f1f', 'version': 2, 'outline': [[-96.2087309, 35.2371222], [-96.208807, 35.2371244], [-96.2088093, 35.2370705], [-96.2087332, 35.2370684], [-96.2087309, 35.2371222]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008a4ad9d85b0d58c0ea132f055a9e4140410b09185d0d58c0b48aa3175a9e414071a6ae215d0d58c0562c7e53589e4140b9e57ee25b0d58c02075e041589e41408a4ad9d85b0d58c0ea132f055a9e4140",-96.20877010,35.23709638)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-.15,W2+.15,-D2-.15,D2+.15,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,.5,1.8,.15,3.0,'door')
    for t in (.16,.84): s.win(F,t,1.0,1.2,3.0)
    for seg in (Lf,Rt): s.win(seg,.5,1.0,1.2,3.0)

    # Stage 5 fix (judge: stepped parapet/double doorway/symmetric sash
    # absent in render, rear watertower not visible): stepped front
    # parapet tiers, projecting door surround with dark double doors,
    # framed dark sash on front/sides, stone bands, and the documented
    # circular rear watertower (fence remains unmodelled).
    s.box(-W2,W2,D2-.3,D2+.28,EAVE,4.58,mat='wall')
    s.box(-2.25,2.25,D2-.3,D2+.32,4.58,4.98,mat='wall')
    s.box(-1.25,1.25,D2-.3,D2+.36,4.98,5.34,mat='trim')
    for u in (-1.12,1.12): s.box(u-.24,u+.24,D2-.06,D2+.3,0,3.35,mat='trim')
    s.box(-1.36,1.36,D2-.06,D2+.32,3.05,3.38,mat='trim')
    s.box(-.88,-.04,D2,D2+.16,.15,3.02,mat='roof'); s.box(.04,.88,D2,D2+.16,.15,3.02,mat='roof')
    for u in (-2.04,2.04):
        s.box(u-.64,u+.64,D2-.02,D2+.14,1.08,3.12,mat='trim')
        s.box(u-.48,u+.48,D2+.14,D2+.26,1.26,2.94,mat='roof')
    for su in (-1,1):
        s.box(su*W2-.14,su*W2+.14,-.64,.64,1.08,3.12,mat='trim')
        s.box(su*(W2+.14)-.06,su*(W2+.14)+.06,-.48,.48,1.26,2.94,mat='roof')
    for h in (1.0,2.35,3.7): s.band(-W2,W2,-D2,D2,h,h+.18,mat='trim',off=.1)
    s.cyl(0,-D2-1.95,1.28,0,4.6,mat='wall',seg=16)  # 15 ft watertower
    s.cyl(0,-D2-1.95,1.46,4.6,4.86,mat='trim',seg=16)
    s.cyl(0,-D2-1.95,1.32,4.86,5.06,mat='roof',seg=16)
    s.steps(F,.5,w=2.6,top=.42,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 4.7m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
