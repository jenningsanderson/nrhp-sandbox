#!/usr/bin/env python3
"""Soo Hotel (83001927), 112-114 5th St., N., Bismarck.
Evidence read/viewed 2026-12-30: Soo Hotel 1906: 4 stories + basement, ~50ft Fifth St (east) frontage x 140ft depth, glazed iron-spot Hebron brick facade, four bays paired double-hung windows each story, limestone sill courses, corbelled string courses/cornice, recessed panels, altered storefronts/portico removed, parapet shortened. Photo viewed (facade + south wall). Shared merged block footprint; east-middle portion modelled.
Match: shared merged GERS block; portion modelled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='83001927'; NAME='Soo Hotel'; GERS='46cac45a-e736-4cbc-a878-9001ce22527d'
ANG=0; EAVE=14.2; TOTAL=15.2
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-100.7852729, 46.8058935)
FOOTPRINTS=[
 {"gersId": '46cac45a-e736-4cbc-a878-9001ce22527d', "version": 3, "outline": [[-100.7848279, 46.805532], [-100.7847991, 46.8063589], [-100.7853608, 46.8063681], [-100.7853752, 46.8059547], [-100.7850451, 46.8059493], [-100.7850479, 46.805869], [-100.7851072, 46.80587], [-100.7851058, 46.8059111], [-100.7852171, 46.8059129], [-100.7852179, 46.805892], [-100.7860179, 46.805905], [-100.7860301, 46.8055515], [-100.785396, 46.8055412], [-100.7848279, 46.805532]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e00000041dfcc9e3a3259c0d4f02dac1b674740891b01263a3259c0552bb8c436674740dee3f159433259c0d204e51137674740bac55796433259c05c470b8629674740a598cd2d3e3259c0f7ddbe5829674740c8128c393e3259c01cee23b726674740aaf644323f3259c0ec6987bf2667474098b9652c3f3259c0e0fd4c1828674740a33039ff403259c05776662728674740f72e9402413259c0d40d14782767474085a4051e4e3259c0695721e527674740fc4a31514e3259c033dfc14f1c674740319a95ed433259c051ca5af91b67474041dfcc9e3a3259c0d4f02dac1b674740',-100.7852729,46.8058935)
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
    s.walls(X(0.52),X(0.97),Y(0.44),Y(0.62),0,14.2)
    s.box(X(0.52),X(0.97),Y(0.44),Y(0.62),14.2,15.1,mat='roof')

def identity(s):
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.125,1.5,0.7,3.6,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.500,1.5,0.15,3.10,"door")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.500,1.5,0.15,3.10,"door")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.875,1.5,0.7,3.6,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.125,1.5,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.375,1.5,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.625,1.5,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.875,1.5,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.125,1.5,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.375,1.5,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.625,1.5,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.875,1.5,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.125,1.5,10.8,13.3,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.375,1.5,10.8,13.3,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.625,1.5,10.8,13.3,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.97),Y(0.62))),0.875,1.5,10.8,13.3,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.083,1.2,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.250,1.2,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.417,1.2,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.583,1.2,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.750,1.2,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.917,1.2,4.4,6.9,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.083,1.2,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.250,1.2,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.417,1.2,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.583,1.2,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.750,1.2,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.917,1.2,7.6,10.1,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.083,1.2,10.8,13.3,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.250,1.2,10.8,13.3,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.417,1.2,10.8,13.3,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.583,1.2,10.8,13.3,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.750,1.2,10.8,13.3,"rect")
    s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),0.917,1.2,10.8,13.3,"rect")

def finish(s):
    s.band(X(0.52),X(0.97),Y(0.44),Y(0.62),13.6,14.3,mat='trim',off=0.12)
    s.band(X(0.52),X(0.97),Y(0.44),Y(0.62),7.15,7.5,mat='accent',off=0.08)
    s.band(X(0.52),X(0.97),Y(0.44),Y(0.62),10.35,10.7,mat='accent',off=0.08)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.46,0.505,0.55,0.595): s.box(X(0.968),X(0.981),Y(f)-0.30,Y(f)+0.30,3.6,14.2,mat='accent')  # east bay piers, 4 paired bays
    for h in (3.9,7.15,10.35,13.55): s.band(X(0.52),X(0.97),Y(0.44),Y(0.62),h,h+0.38,mat='accent',off=0.13)  # limestone sill/string courses every floor
    s.brackets(((X(0.99),Y(0.44)),(X(0.99),Y(0.62))),13.7,n=10)  # corbelled cornice
    s.band(X(0.52),X(0.97),Y(0.44),Y(0.62),14.15,14.85,mat='trim',off=0.20)  # parapet silhouette
    for f in (0.20,0.45,0.70): s.win(((X(0.97),Y(0.44)),(X(0.52),Y(0.44))),f,3.2,0.6,3.6)  # altered storefronts, south
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 14.2m, total 15.2m from Section 7/photo proportions; Overture height 10.572680473327637.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
