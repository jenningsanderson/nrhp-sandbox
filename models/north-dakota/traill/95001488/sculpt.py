#!/usr/bin/env python3
"""Plummer, Amos and Lillie, House (95001488), 306 W. Caledonia Ave., Hillsboro.
Evidence read/viewed 2026-12-30: 2.5-story rose-brick Queen Anne house, hip roof with gables each direction, dormer with carved pediment over triplet window, eyebrow window over 2nd-story balcony, south portico with round columns/initials pediment, wraparound veranda south+east, porte cochere east with Greek-portico gable, granite foundation. Photo viewed (south facade).
Match: confident: point-in-footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='95001488'; NAME='Plummer, Amos and Lillie, House'; GERS='733d8518-ca51-492f-8616-3f3a394838ae'
ANG=0; EAVE=7.2; TOTAL=10.6
WALL=[0.66, 0.44, 0.38, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE='brick'
ANCHOR=(-97.0663939, 47.403199)
FOOTPRINTS=[
 {"gersId": '733d8518-ca51-492f-8616-3f3a394838ae', "version": 2, "outline": [[-97.0663911, 47.403305], [-97.066489, 47.4032965], [-97.0664729, 47.4032112], [-97.0664939, 47.4032094], [-97.0664857, 47.4031657], [-97.0664647, 47.4031675], [-97.0664508, 47.4030939], [-97.0663288, 47.4031044], [-97.0663347, 47.4031356], [-97.0662805, 47.4031403], [-97.066294, 47.4032116], [-97.0663171, 47.4032096], [-97.0663284, 47.4032697], [-97.0663836, 47.403265], [-97.0663911, 47.403305]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000b6cf74c03f4458c01aa88c7f9fb34740cd22145b414458c0af0b3f389fb347407fe48c17414458c0c2b0b26c9cb347408b78a16f414458c04b38995d9cb34740b5c93c4d414458c03a2f04ef9ab34740a93528f5404458c0b1a71dfe9ab34740c132dbba404458c0cadbb69498b347401bb226bb3e4458c0d56fcbec98b34740c2c5e5d33e4458c03aed84f299b3474034f790f03d4458c08d19f2199ab34740f27a30293e4458c015af0d709cb3474099ea138a3e4458c074b7465f9cb34740f23279b93e4458c0df7b6e579eb3474068bfffa03f4458c08b4f01309eb34740b6cf74c03f4458c01aa88c7f9fb34740',-97.0663939,47.403199)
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
    s.walls(X(0.12),X(0.76),Y(0.20),Y(0.90),0,7.2)
    s.roof_hip(X(0.12),X(0.76),Y(0.20),Y(0.90),7.2,10.4,inset=min(WD,DP)*0.22)
    s.walls(X(0.12),X(0.82),Y(0.06),Y(0.20),0,3.4,sides='EW')
    s.roof_shed_v(X(0.12),X(0.82),Y(0.06),Y(0.20),3.4,4.0)
    s.walls(X(0.76),X(0.86),Y(0.20),Y(0.70),0,3.4,sides='NS')
    s.roof_shed_u(X(0.76),X(0.86),Y(0.20),Y(0.70),4.0,3.4)
    s.box(X(0.86),X(0.99),Y(0.34),Y(0.58),3.2,3.55,mat='roof')
    s.column(X(0.97),Y(0.36),0,3.2,r=0.16)
    s.column(X(0.97),Y(0.56),0,3.2,r=0.16)
    s.box(X(0.34),X(0.56),Y(0.02),Y(0.10),3.4,3.8,mat='trim')

def identity(s):
    s.win(((X(0.76),Y(0.20)),(X(0.12),Y(0.20))),0.125,1.1,1.0,2.9,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.12),Y(0.20))),0.420,1.15,0.15,2.90,"door")
    s.win(((X(0.76),Y(0.20)),(X(0.12),Y(0.20))),0.625,1.1,1.0,2.9,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.12),Y(0.20))),0.875,1.1,1.0,2.9,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.12),Y(0.20))),0.125,1.1,4.1,6.7,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.12),Y(0.20))),0.375,1.1,4.1,6.7,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.12),Y(0.20))),0.625,1.1,4.1,6.7,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.12),Y(0.20))),0.875,1.1,4.1,6.7,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.76),Y(0.90))),0.167,1.1,1.0,2.9,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.76),Y(0.90))),0.500,1.1,1.0,2.9,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.76),Y(0.90))),0.833,1.1,1.0,2.9,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.76),Y(0.90))),0.167,1.1,4.1,6.7,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.76),Y(0.90))),0.500,1.1,4.1,6.7,"rect")
    s.win(((X(0.76),Y(0.20)),(X(0.76),Y(0.90))),0.833,1.1,4.1,6.7,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.12),Y(0.20))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.12),Y(0.20))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.12),Y(0.20))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.12),Y(0.20))),0.167,1.0,4.1,6.7,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.12),Y(0.20))),0.500,1.0,4.1,6.7,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.12),Y(0.20))),0.833,1.0,4.1,6.7,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.76),Y(0.90))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.76),Y(0.90))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.76),Y(0.90))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.76),Y(0.90))),0.167,1.0,4.1,6.7,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.76),Y(0.90))),0.500,1.0,4.1,6.7,"rect")
    s.win(((X(0.12),Y(0.90)),(X(0.76),Y(0.90))),0.833,1.0,4.1,6.7,"rect")
    s.dormer(X(0.44),Y(0.34),'S',7.0,w=1.9,h=1.7)
    s.dormer(X(0.76),Y(0.55),'E',7.0,w=1.5,h=1.6)
    s.dormer(X(0.12),Y(0.55),'W',7.0,w=1.5,h=1.6)

def finish(s):
    s.band(X(0.12),X(0.76),Y(0.20),Y(0.90),0,0.6,mat='trim',off=0.07)
    s.chimney(X(0.62),Y(0.70),9.0,11.0,0.8)
    s.steps(((X(0.12),Y(0.06)),(X(0.82),Y(0.06))),0.42,w=2.6,top=0.8,n=5)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.16,0.32,0.48,0.64,0.80): s.column(X(f),Y(0.075),0.25,3.5,r=0.16)  # veranda columns, south
    for f in (0.28,0.44,0.60): s.column(X(0.845),Y(f),0.25,3.5,r=0.16)  # veranda columns, east
    s.box(X(0.11),X(0.87),Y(0.05),Y(0.21),0,0.25,mat='trim'); s.box(X(0.75),X(0.87),Y(0.19),Y(0.71),0,0.25,mat='trim')
    s.pyramid(X(0.925),Y(0.46),1.5,2.6,3.55,4.9,mat='roof')  # porte-cochere Greek-portico gable
    s.win(((X(0.76),Y(0.20)),(X(0.12),Y(0.20))),0.5,2.2,5.6,6.5,'arch')  # eyebrow window
    s.rail(((X(0.34),Y(0.12)),(X(0.56),Y(0.12))),3.8,4.55,n=8)  # balcony rail
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m, total 10.6m from Section 7/photo proportions; Overture height 5.37936544418335.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
