#!/usr/bin/env python3
"""Traill County Courthouse (80002928), Off U.S. 81, Hillsboro.
Evidence read/viewed 2026-12-30: Buechner & Orth courthouse 1905: brown brick over white stone foundation, 2 stories over raised foundation, projecting central pavilion with paired columns/pilasters + dentiled pediment, modillion/dentil cornice, flat roof, tall domed tower with bull's-eye windows, belvedere + knob finial, stone Corinthian columns at tower angles, keystone-arch tower/centre-bay windows, linteled others, garlands/festoons. Photo viewed (rear from west).
Match: confident: named footprint, score 115. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='80002928'; NAME='Traill County Courthouse'; GERS='18e3cfc1-ff67-4e1d-9c6c-6cc409231a27'
ANG=0; EAVE=9.2; TOTAL=17.0
WALL=[0.52, 0.34, 0.26, 1]; ROOF=[0.45, 0.48, 0.46, 1]; ACCENT=[0.3, 0.36, 0.4, 1]; TEXTURE='brick'
ANCHOR=(-97.0637745, 47.4036188)
FOOTPRINTS=[
 {"gersId": '18e3cfc1-ff67-4e1d-9c6c-6cc409231a27', "version": 2, "outline": [[-97.0638312, 47.4034942], [-97.0638283, 47.4034791], [-97.0637633, 47.4034853], [-97.0637172, 47.4034888], [-97.0636972, 47.4034904], [-97.0637, 47.4035056], [-97.063622, 47.4035123], [-97.0636486, 47.4036567], [-97.0636739, 47.4037875], [-97.0637518, 47.4037807], [-97.0637548, 47.4037963], [-97.063886, 47.403785], [-97.063883, 47.4037694], [-97.0639562, 47.4037631], [-97.0639043, 47.4034879], [-97.0638312, 47.4034942]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000010000000b91d75cf154458c01690acb2a5b34740cb434bc3154458c04c8f0134a5b34740d80baab2144458c058f50368a5b34740558c4ef1134458c0b1266085a5b3474031b66b9d134458c0ff1fcc92a5b3474055302aa9134458c05ee04d12a6b3474097530262124458c05204824aa6b34740eadb93d1124458c0d8a7d205abb34740f686b13b134458c04d840d4fafb34740ea036e82144458c0c4a00216afb34740a23d038f144458c0775fdf98afb34740062b4eb5164458c0c4ce143aafb347404ef1b8a8164458c0121038b7aeb3474018d8bedb174458c071ea5e82aeb34740b9a40f02174458c0766ad37da5b34740b91d75cf154458c01690acb2a5b34740',-97.0637745,47.4036188)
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
    s.walls(X(0.08),X(0.88),Y(0.10),Y(0.90),0,9.2)
    s.box(X(0.08),X(0.88),Y(0.10),Y(0.90),9.2,10.0,mat='roof')
    s.walls(X(0.88),X(0.99),Y(0.32),Y(0.68),0,9.6)
    s.box(X(0.88),X(0.99),Y(0.32),Y(0.68),9.6,10.4,mat='roof')
    s.cyl(X(0.48),Y(0.50),3.4,10.0,13.2,mat='wall',seg=8)
    s.cone(X(0.48),Y(0.50),3.7,13.2,16.2,seg=8)
    s.cyl(X(0.48),Y(0.50),0.9,16.2,17.4,mat='trim',seg=8)
    s.cone(X(0.48),Y(0.50),1.1,17.4,18.4,seg=8)

def identity(s):
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.100,1.2,2.0,4.7,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.300,1.2,2.0,4.7,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.500,1.2,0.15,3.10,"door")
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.700,1.2,2.0,4.7,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.900,1.2,2.0,4.7,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.100,1.2,5.7,8.5,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.300,1.2,5.7,8.5,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.500,1.2,5.7,8.5,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.700,1.2,5.7,8.5,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.88),Y(0.90))),0.900,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.100,1.2,2.0,4.7,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.300,1.2,2.0,4.7,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.500,1.2,0.15,3.10,"door")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.700,1.2,2.0,4.7,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.900,1.2,2.0,4.7,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.100,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.300,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.500,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.700,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.08),Y(0.10))),0.900,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.100,1.2,2.0,4.7,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.300,1.2,2.0,4.7,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.500,1.2,2.0,4.7,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.700,1.2,2.0,4.7,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.900,1.2,2.0,4.7,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.100,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.300,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.500,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.700,1.2,5.7,8.5,"rect")
    s.win(((X(0.08),Y(0.90)),(X(0.88),Y(0.90))),0.900,1.2,5.7,8.5,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.100,1.2,2.0,4.7,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.300,1.2,2.0,4.7,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.500,1.2,2.0,4.7,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.700,1.2,2.0,4.7,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.900,1.2,2.0,4.7,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.100,1.2,5.7,8.5,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.300,1.2,5.7,8.5,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.500,1.2,5.7,8.5,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.700,1.2,5.7,8.5,"rect")
    s.win(((X(0.88),Y(0.10)),(X(0.08),Y(0.10))),0.900,1.2,5.7,8.5,"rect")
    s.column(X(0.99),Y(0.38),1.2,9.2,r=0.28)
    s.column(X(0.99),Y(0.62),1.2,9.2,r=0.28)
    s.win(((X(0.99),Y(0.32)),(X(0.99),Y(0.68))),0.5,1.4,5.7,8.5,'arch')
    s.win(((X(0.48),Y(0.50)),(X(0.60),Y(0.50))),0.5,0.9,10.8,12.8,'arch')

def finish(s):
    s.band(X(0.08),X(0.88),Y(0.10),Y(0.90),0,1.2,mat='trim',off=0.08)
    s.band(X(0.08),X(0.88),Y(0.10),Y(0.90),8.9,9.5,mat='trim',off=0.12)
    s.steps(((X(0.99),Y(0.32)),(X(0.99),Y(0.68))),0.5,w=3.0,top=1.2,n=6)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.cyl(X(0.48),Y(0.50),4.3,9.6,14.6,mat='wall',seg=8); s.cone(X(0.48),Y(0.50),4.7,14.6,18.6,seg=8)  # tall domed tower enlarged
    s.cyl(X(0.48),Y(0.50),1.15,18.6,20.0,mat='trim',seg=8); s.cone(X(0.48),Y(0.50),1.35,20.0,21.2,seg=8)  # belvedere + finial
    s.win(((X(0.48)-4.3,Y(0.50)-4.3),(X(0.48)+4.3,Y(0.50)-4.3)),0.5,1.5,11.2,13.8,'arch')
    for f in (0.36,0.44,0.56,0.64): s.column(X(1.005),Y(f),1.2,9.4,r=0.30)  # paired pavilion columns, east
    s.pyramid(X(0.985),Y(0.50),1.1,4.6,9.4,11.0,mat='trim')  # pavilion pediment
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2m, total 17.0m from Section 7/photo proportions; Overture height 10.386451721191406.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
