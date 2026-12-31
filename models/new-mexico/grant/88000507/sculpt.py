#!/usr/bin/env python3
"""Perrault, George O., House (88000507), E of NM 61 1.7 mi. N of Mimbres Hot Springs Canyon Rd., Sherman.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Perrault compound: courtyard approx 60x70ft formed by historic adobe walls, two-story section ca30x20ft stuccoed adobe corrugated gable roof with wall dormers 2/2 windows single door exterior metal stair rear, L-shaped one-story unstuccoed adobe section ca10ft courtyard walls corrugated shed roofs 3 single + 1 double doors, 1940s barn west (flagged, simplified). Photos 54-55 viewed.
MATCH: Point-in-footprint score 90; 400m2 footprint is the compound/courtyard mass, model main two-story + L wings around courtyard, flagged complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20m at 135deg, v depth 18m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000507"; NAME='Perrault, George O., House'; GERS="e408019b-2ad4-41e4-a66a-82122a87df98"
ANG=135; EAVE=3.4; TOTAL=6.8; W=20; D=18; CU=0; CV=0
WALL=[0.78, 0.64, 0.5, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.36, 0.28, 0.2, 1]; TEXTURE='stucco'
ANCHOR=(-107.88784893, 32.74710329)
FOOTPRINTS=[
 {'gersId': 'e408019b-2ad4-41e4-a66a-82122a87df98', 'version': 4, 'outline': [[-107.8877696, 32.7470966], [-107.8878545, 32.7471721], [-107.88788, 32.7471519], [-107.887959, 32.7472221], [-107.8880524, 32.7471478], [-107.8878261, 32.7469465], [-107.8877334, 32.7470203], [-107.8877958, 32.7470757], [-107.8877696, 32.7470966]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000083989537d1f85ac0f5f983dca05f4040d046ae9bd2f85ac0e8fdda55a35f404070b1a206d3f85ac077d267aca25f4040164cfc51d4f85ac09a2c49f9a45f404099c8bbd9d5f85ac0a123038aa25f404041029024d2f85ac04bae62f19b5f40404824c09fd0f85ac05cf9765c9e5f4040ada179a5d1f85ac07391312da05f404083989537d1f85ac0f5f983dca05f4040',-107.88784893,32.74710329)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: OPEN courtyard (void, not roofed block) formed by L-shaped
    # one-storey unstuccoed wings + courtyard wall; two-storey section east.
    # Stage 6: wings narrowed/shallowed and two-storey section shifted east
    # so the open courtyard grows toward the documented 60x70 ft; wings in
    # pale unstuccoed-adobe tone (were accent-dark brown), fascia'd sheds.
    s.walls(-10,2,-9,-5.6,0,3.1,mat='trim'); s.roof_shed_v(-10,2,-9,-5.6,3.55,3.18,over=0.3)  # rear wing, shallower
    s.box(-10,2,-5.75,-5.5,3.0,3.2,mat='accent')  # rear wing fascia
    s.walls(-10,-6.6,-5.6,8.4,0,3.1,mat='trim'); s.roof_shed_u(-10,-6.6,-5.6,8.4,3.18,3.55,over=0.3)  # side wing (L), narrower
    s.box(-6.75,-6.5,-5.6,8.4,3.0,3.2,mat='accent')  # side wing fascia
    s.walls(-6.6,10,8.4,9,0,2.25,mat='trim')  # courtyard front wall only -- courtyard stays open to sky
    s.win(((-6.6,9),(10,9)),0.45,2.0,0.05,2.1,'door')  # courtyard gate, wider
    s.walls(2,10,-4,2.6,0,6.0)  # two-storey stuccoed section ca.30x20ft, east
    s.roof_gable(2,10,-4,2.6,6.0,7.5,axis='u',over=0.32)  # corrugated gable
    TF=((2,2.6),(10,2.6))
    for tt in (0.2,0.5,0.8): s.win(TF,tt,1.15,0.9,2.65,'rect'); s.win(TF,tt,1.15,3.9,5.6,'rect')
    s.dormer(4.2,2.6,'S',5.5,w=1.2,h=1.35,depth=0.8); s.dormer(8.0,2.6,'S',5.5,w=1.2,h=1.35,depth=0.8)  # wall dormers
    for tt in (0.18,0.42,0.66,0.9): s.win(((-10,-5.6),(2,-5.6)),tt,1.05,0.1,2.45,'door')  # wing doors facing courtyard
    for tt in (0.2,0.5,0.8): s.win(((-6.6,-5.6),(-6.6,8.4)),tt,1.05,0.1,2.45,'door')
    for tt in (0.3,0.65): s.win(((-10,8.4),(-10,-9)),tt,1.0,0.95,2.5,'rect')
    s.box(2,10,2.6,4.7,2.8,3.05,mat='roof')  # porch before two-storey section (photo 55)
    for u in (2.6,5.0,7.4,9.5): s.column(u,4.45,0,2.8,0.1,mat='accent')
    for i in range(7): s.box(10,11.0,-3.4+i*0.85,-2.6+i*0.85,0,0.55+i*0.72,mat='accent')  # exterior rear stair, stepped
    s.rail(((11.0,-3.4),(11.0,2.6)),3.4,4.3,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.8m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
