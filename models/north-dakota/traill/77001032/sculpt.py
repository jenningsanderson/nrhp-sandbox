#!/usr/bin/env python3
"""Ness, Andres O., House (77001032), Oak Ave. and 6th St., Hatton.
Evidence read/viewed 2026-12-30: 2.5-story concrete-block house 36x45ft incl porches, neutral walls, maroon quoins/water table/belt/sills, hipped roof with large gabled dormer each slope (stained glass, shingled pediment), wraparound porch NE+SE with Ionic columns, polygonal corner tower conical roof/finial, roof deck balustrade, paired chimneys. Carriage house/privy excluded (principal house only). Photo viewed (SE elev).
Match: confident: point-in-footprint, score 90; complex principal house only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001032'; NAME='Ness, Andres O., House'; GERS='01263c5f-ef7e-43a5-919e-3d9ea1100769'
ANG=0; EAVE=6.8; TOTAL=10.0
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.42, 0.16, 0.16, 1]; TEXTURE='stone'
ANCHOR=(-97.4627604, 47.637298)
FOOTPRINTS=[
 {"gersId": '01263c5f-ef7e-43a5-919e-3d9ea1100769', "version": 2, "outline": [[-97.462597, 47.6373127], [-97.4626919, 47.6373916], [-97.4628337, 47.637314], [-97.4628151, 47.6372985], [-97.4628266, 47.6372922], [-97.4627959, 47.6372667], [-97.4627844, 47.6372731], [-97.4627387, 47.6372352], [-97.462597, 47.6373127]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000938e72309b5d58c0a9e9697693d14740f1a77cbe9c5d58c0605f460c96d14740263f3d119f5d58c038a4518193d1474014a639c39e5d58c01aa54bff92d1474002ae75f39e5d58c0797f72ca92d1474044ceb1729e5d58c038aa89f491d1474056c675429e5d58c06e8f392a92d14740fdc5c7829d5d58c015ee4bec90d14740938e72309b5d58c0a9e9697693d14740',-97.4627604,47.637298)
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
    s.walls(X(0.15),X(0.82),Y(0.18),Y(0.82),0,6.8)
    s.roof_hip(X(0.15),X(0.82),Y(0.18),Y(0.82),6.8,9.6,inset=min(WD,DP)*0.22)
    s.walls(X(0.10),X(0.90),Y(0.82),Y(0.96),0,3.3)
    s.roof_shed_v(X(0.10),X(0.90),Y(0.82),Y(0.96),3.9,3.3)
    s.walls(X(0.82),X(0.96),Y(0.15),Y(0.90),0,3.3)
    s.roof_shed_u(X(0.82),X(0.96),Y(0.15),Y(0.90),3.9,3.3)
    s.cyl(X(0.90),Y(0.90),2.0,0,7.6,mat='wall',seg=8)
    s.cone(X(0.90),Y(0.90),2.5,7.6,10.6,seg=8)

def identity(s):
    s.win(((X(0.15),Y(0.82)),(X(0.82),Y(0.82))),0.125,1.1,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.82),Y(0.82))),0.500,1.15,0.15,2.90,"door")
    s.win(((X(0.15),Y(0.82)),(X(0.82),Y(0.82))),0.500,1.15,0.15,2.90,"door")
    s.win(((X(0.15),Y(0.82)),(X(0.82),Y(0.82))),0.875,1.1,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.82),Y(0.82))),0.125,1.1,4.0,6.3,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.82),Y(0.82))),0.375,1.1,4.0,6.3,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.82),Y(0.82))),0.625,1.1,4.0,6.3,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.82),Y(0.82))),0.875,1.1,4.0,6.3,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.167,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.500,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.833,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.167,1.1,4.0,6.3,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.500,1.1,4.0,6.3,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.833,1.1,4.0,6.3,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.500,1.15,0.15,2.90,"door")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.167,1.0,4.0,6.3,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.500,1.0,4.0,6.3,"rect")
    s.win(((X(0.82),Y(0.18)),(X(0.15),Y(0.18))),0.833,1.0,4.0,6.3,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.15),Y(0.18))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.15),Y(0.18))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.15),Y(0.18))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.15),Y(0.18))),0.167,1.0,4.0,6.3,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.15),Y(0.18))),0.500,1.0,4.0,6.3,"rect")
    s.win(((X(0.15),Y(0.82)),(X(0.15),Y(0.18))),0.833,1.0,4.0,6.3,"rect")
    s.dormer(X(0.48),Y(0.70),'N',6.5,w=1.8,h=1.7)
    s.dormer(X(0.48),Y(0.30),'S',6.5,w=1.8,h=1.7)
    s.dormer(X(0.70),Y(0.50),'E',6.5,w=1.6,h=1.6)

def finish(s):
    s.band(X(0.15),X(0.82),Y(0.18),Y(0.82),0,0.55,mat='accent',off=0.07)
    s.band(X(0.15),X(0.82),Y(0.18),Y(0.82),3.45,3.7,mat='accent',off=0.07)
    s.chimney(X(0.40),Y(0.50),8.8,10.4,0.7)
    s.chimney(X(0.58),Y(0.50),8.8,10.4,0.7)
    s.steps(((X(0.10),Y(0.96)),(X(0.90),Y(0.96))),0.5,w=2.0,top=0.7,n=4)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.dormer(X(0.48),Y(0.84),'N',6.5,w=2.3,h=1.9,depth=1.6); s.dormer(X(0.15),Y(0.50),'W',6.5,w=2.0,h=1.8,depth=1.5)  # large gabled dormers, remaining slopes
    for f in (0.24,0.40,0.56,0.72): s.column(X(f),Y(0.945),0.25,3.4,r=0.16)  # porch Ionic columns, north
    for f in (0.28,0.46,0.64,0.82): s.column(X(0.945),Y(f),0.25,3.4,r=0.16)  # porch columns, east
    s.rail(((X(0.40),Y(0.50)),(X(0.56),Y(0.50))),9.6,10.15,n=7)  # roof-deck balustrade at ridge
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m, total 10.0m from Section 7/photo proportions; Overture height 5.1309404373168945.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
