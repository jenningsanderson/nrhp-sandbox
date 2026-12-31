#!/usr/bin/env python3
"""Former North Dakota Executive Mansion (75001301), 320 Ave. B, E., Bismarck.
Evidence read/viewed 2026-12-30: 2.5-story mid-Victorian house, spacious attic top floor, single-story rear utility wing, large 2-story front porch (1919, south) substantially altering front, widow's walk removed, chimneys, carriage house excluded. Photo viewed (front south + west). Named footprint dist 11.7m score 28.3, name convergence.
Match: named footprint (Former Governors' Mansion), score 28.3; identity by name. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='75001301'; NAME='Former North Dakota Executive Mansion'; GERS='8ff69dc6-c208-4a0b-b26f-0d0577faa91b'
ANG=0; EAVE=7.4; TOTAL=10.8
WALL=[0.72, 0.64, 0.54, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.42, 0.3, 0.24, 1]; TEXTURE='clapboard'
ANCHOR=(-100.7864525, 46.8108985)
FOOTPRINTS=[
 {"gersId": '8ff69dc6-c208-4a0b-b26f-0d0577faa91b', "version": 2, "outline": [[-100.786546, 46.810961], [-100.786546, 46.810836], [-100.786359, 46.810836], [-100.786359, 46.810961], [-100.786546, 46.810961]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000002db308c5563259c06daaee91cd6747402db308c5563259c0b1355b79c967474094fab2b4533259c0b1355b79c967474094fab2b4533259c06daaee91cd6747402db308c5563259c06daaee91cd674740',-100.7864525,46.8108985)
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
    s.walls(X(0.15),X(0.85),Y(0.22),Y(0.90),0,7.4)
    s.roof_hip(X(0.15),X(0.85),Y(0.22),Y(0.90),7.4,10.6,inset=min(WD,DP)*0.22)
    s.walls(X(0.20),X(0.80),Y(0.04),Y(0.22),0,6.4,sides='EW')
    s.roof_shed_v(X(0.20),X(0.80),Y(0.04),Y(0.22),6.4,7.0)
    s.walls(X(0.35),X(0.65),Y(0.90),Y(0.99),0,3.2)
    s.roof_gable(X(0.35),X(0.65),Y(0.90),Y(0.99),3.2,4.8,axis='v')

def identity(s):
    s.win(((X(0.85),Y(0.22)),(X(0.15),Y(0.22))),0.125,1.1,1.0,2.9,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.15),Y(0.22))),0.500,1.15,0.15,2.90,"door")
    s.win(((X(0.85),Y(0.22)),(X(0.15),Y(0.22))),0.500,1.15,0.15,2.90,"door")
    s.win(((X(0.85),Y(0.22)),(X(0.15),Y(0.22))),0.875,1.1,1.0,2.9,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.15),Y(0.22))),0.125,1.1,4.1,6.7,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.15),Y(0.22))),0.375,1.1,4.1,6.7,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.15),Y(0.22))),0.625,1.1,4.1,6.7,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.15),Y(0.22))),0.875,1.1,4.1,6.7,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.85),Y(0.90))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.85),Y(0.90))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.85),Y(0.90))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.85),Y(0.90))),0.167,1.0,4.1,6.7,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.85),Y(0.90))),0.500,1.0,4.1,6.7,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.85),Y(0.90))),0.833,1.0,4.1,6.7,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.85),Y(0.90))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.85),Y(0.90))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.85),Y(0.90))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.85),Y(0.90))),0.167,1.0,4.1,6.7,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.85),Y(0.90))),0.500,1.0,4.1,6.7,"rect")
    s.win(((X(0.85),Y(0.22)),(X(0.85),Y(0.90))),0.833,1.0,4.1,6.7,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.15),Y(0.22))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.15),Y(0.22))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.15),Y(0.22))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.15),Y(0.22))),0.167,1.0,4.1,6.7,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.15),Y(0.22))),0.500,1.0,4.1,6.7,"rect")
    s.win(((X(0.15),Y(0.90)),(X(0.15),Y(0.22))),0.833,1.0,4.1,6.7,"rect")
    s.dormer(X(0.50),Y(0.36),'S',7.2,w=1.5,h=1.6)
    s.dormer(X(0.50),Y(0.76),'N',7.2,w=1.5,h=1.6)

def finish(s):
    s.chimney(X(0.32),Y(0.55),9.2,11.2,0.8)
    s.chimney(X(0.68),Y(0.55),9.2,11.2,0.8)
    s.steps(((X(0.20),Y(0.04)),(X(0.80),Y(0.04))),0.5,w=2.4,top=0.8,n=5)
    s.rail(((X(0.20),Y(0.04)),(X(0.80),Y(0.04))),3.5,4.2,n=12)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.22,0.36,0.50,0.64,0.78): s.column(X(f),Y(0.05),0.3,6.4,r=0.17)  # 2-story porch posts
    s.box(X(0.19),X(0.81),Y(0.03),Y(0.23),0,0.3,mat='trim'); s.box(X(0.19),X(0.81),Y(0.03),Y(0.23),3.25,3.55,mat='trim')
    s.rail(((X(0.20),Y(0.045)),(X(0.80),Y(0.045))),3.55,4.35,n=14)
    for a,b in ((0.20,0.38),(0.62,0.80)):  # cross gables breaking the hip, south slope
        s.walls(X(a),X(b),Y(0.20),Y(0.58),7.0,7.4); s.roof_gable(X(a),X(b),Y(0.20),Y(0.58),7.4,10.3,axis='v',over=0.18)
        s.win(((X(a),Y(0.20)),(X(b),Y(0.20))),0.5,0.9,7.5,9.3,'arch')
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m, total 10.8m from Section 7/photo proportions; Overture height 7.244537830352783.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
