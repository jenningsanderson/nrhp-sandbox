#!/usr/bin/env python3
"""Patterson, E. G., Building (82001310), 412-414 Main St., Bismarck.
Evidence read/viewed 2026-12-30: E.G. Patterson Building: 2-story 50x110ft, white enameled brick south facade, two copper-veneer bay windows + three 1/1 sash upper, Bedford stone bands, Roman arches with shell/coquillage, copper entablature/dentiled cornice, stepped parapet 1905/E.G.Patterson plates, two storefronts + central stair entry. Photo viewed (south facade c.1906). Shared merged block footprint; SW portion modelled.
Match: shared merged GERS block; portion modelled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='82001310'; NAME='Patterson, E. G., Building'; GERS='46cac45a-e736-4cbc-a878-9001ce22527d'
ANG=0; EAVE=7.8; TOTAL=9.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.55, 0.38, 0.28, 1]; TEXTURE='brick'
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
    s.walls(X(0.06),X(0.24),Y(0.02),Y(0.40),0,7.8)
    s.box(X(0.06),X(0.24),Y(0.02),Y(0.40),7.8,8.7,mat='roof')
    s.box(X(0.08),X(0.13),Y(-0.01),Y(0.03),4.2,7.4,mat='accent')
    s.box(X(0.17),X(0.22),Y(-0.01),Y(0.03),4.2,7.4,mat='accent')
    s.box(X(0.10),X(0.20),Y(0.0),Y(0.04),7.8,8.9,mat='wall')

def identity(s):
    s.win(((X(0.24),Y(0.02)),(X(0.06),Y(0.02))),0.100,0.95,4.7,7.0,"arch")
    s.win(((X(0.24),Y(0.02)),(X(0.06),Y(0.02))),0.300,0.95,4.7,7.0,"arch")
    s.win(((X(0.24),Y(0.02)),(X(0.06),Y(0.02))),0.500,0.95,4.7,7.0,"arch")
    s.win(((X(0.24),Y(0.02)),(X(0.06),Y(0.02))),0.700,0.95,4.7,7.0,"arch")
    s.win(((X(0.24),Y(0.02)),(X(0.06),Y(0.02))),0.900,0.95,4.7,7.0,"arch")
    s.win(((X(0.24),Y(0.02)),(X(0.06),Y(0.02))),0.500,2.2,0.15,3.10,"door")
    s.win(((X(0.24),Y(0.02)),(X(0.06),Y(0.02))),0.500,2.2,0.15,3.10,"door")

def finish(s):
    s.band(X(0.06),X(0.24),Y(0.02),Y(0.40),7.35,7.9,mat='accent',off=0.11)
    s.band(X(0.06),X(0.24),Y(0.02),Y(0.40),4.15,4.5,mat='trim',off=0.08)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.105,0.195):  # copper bay windows rebuilt proud of white facade
        s.box(X(f)-1.35,X(f)+1.35,Y(0.010),Y(0.028),4.0,7.6,mat='accent')
        s.win(((X(f)-1.35,Y(0.010)),(X(f)+1.35,Y(0.010))),0.5,1.7,4.6,7.1,'arch')
        s.pyramid(X(f),Y(0.0),1.5,1.1,7.6,8.3,mat='accent')
    for f in (0.06,0.15,0.24): s.box(X(f)-0.30,X(f)+0.30,Y(0.012),Y(0.028),0.5,7.8,mat='trim')  # Bedford stone piers
    s.brackets(((X(0.06),Y(0.012)),(X(0.24),Y(0.012))),7.45,n=12)  # dentiled copper cornice
    s.box(X(0.06),X(0.24),Y(0.0),Y(0.05),7.8,8.55,mat='wall'); s.box(X(0.10),X(0.20),Y(0.0),Y(0.05),8.55,9.35,mat='wall')  # stepped parapet
    for f in (0.105,0.195): s.win(((X(0.24),Y(0.02)),(X(0.06),Y(0.02))),(0.24-f)/0.18,2.6,0.6,3.9)  # twin storefronts
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m, total 9.0m from Section 7/photo proportions; Overture height 10.572680473327637.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
