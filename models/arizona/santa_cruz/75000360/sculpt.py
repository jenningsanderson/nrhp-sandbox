#!/usr/bin/env python3
"""Kitchen, Pete, Ranch (75000360), 3.5 mi. N of Nogales off U.S. 89, Nogales.
Evidence read/viewed: NPS Text description + Photos 1,3 viewed. 5-acre ranch complex: adobe stronghold with flat dirt roof and defensive parapet, two added wings, reconstructed original adobe house west, replica Kino chapel, cemetery/corral/smokehouse. Photo 1: long adobe stronghold front with tile-roofed porch/veranda, small openings, wing at right. Only the stronghold+wings mass in the matched footprint is modelled.
MATCH: Score37.0 dist3.0m area568.6m2, margin 29.9 over 283.9m2 neighbour; irregular outline is the stronghold+wings complex, modelled as main block + lower wing within it, openings on those walls only.
Frame: u at 161.5deg, modelled block u[-13,11] v[-14,0] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000360"; NAME='Kitchen, Pete, Ranch'; GERS="2483f242-6274-425b-ab7c-e203e8d7a102"
ANG=161.5; EAVE=3.2; TOTAL=3.9
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.6, 0.42, 0.3, 1]; ACCENT=[0.32, 0.24, 0.17, 1]; TEXTURE="adobe"
ANCHOR=(-110.95495915,31.40245468)
FOOTPRINTS=[{'gersId': '2483f242-6274-425b-ab7c-e203e8d7a102', 'version': 2, 'outline': [[-110.9550945, 31.4024227], [-110.9551167, 31.4023662], [-110.9549432, 31.4023164], [-110.9549226, 31.4023688], [-110.9548888, 31.4023591], [-110.954833, 31.4025011], [-110.954792, 31.4024893], [-110.9547701, 31.4025449], [-110.9550194, 31.4026164], [-110.9550518, 31.4025341], [-110.955017, 31.4025241], [-110.9550607, 31.402413], [-110.9550945, 31.4024227]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000ba85ae4420bd5bc003ab8f2c05673f404397cba120bd5bc00b04a67801673f40686215ca1dbd5bc0fba42435fe663f40864dae731dbd5bc047ee44a401673f4045d4e9e51cbd5bc07dbf870101673f400f09dffb1bbd5bc0a11ae54f0a673f40e09ee74f1bbd5bc06c7dec8909673f40b7ac0cf41abd5bc0edabbc2e0d673f40ea82b0091fbd5bc050d54ede11673f401abf95911fbd5bc059068b790c673f40f0879fff1ebd5bc0125ac5d10b673f40790ceab61fbd5bc0397cd28904673f40ba85ae4420bd5bc003ab8f2c05673f40",-110.95495915,31.40245468)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-13,11,-14,0
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    # stronghold (west, tall parapet) + stepped lower wings, not two slabs
    s.walls(U0,2,V0+2,V1,0,EAVE); s.box(U0+0.2,1.8,V0+2.2,V1-0.2,EAVE-0.15,EAVE,mat='roof'); s.walls(U0,2,V0+2,V1,EAVE,TOTAL)
    s.walls(2,U1,V0+4,V1,0,2.8); s.box(2.2,U1-0.2,V0+4.2,V1-0.2,2.65,2.8,mat='roof'); s.walls(2,U1,V0+4,V1,2.8,3.25)
    s.walls(-9,3,0,10,0,2.9); s.box(-8.8,2.8,0.2,9.8,2.75,2.9,mat='roof'); s.walls(-9,3,0,10,2.9,3.3)
    # Stage 2
    for seg in (((-13,0),(-9,0)),((7,0),(11,0))):
        s.win(seg,0.5,0.85,1.25,2.45)
    s.win(((-9,10),(3,10)),0.5,1.05,0.15,2.45,'door')
    for t in (0.22,0.78): s.win(((-9,10),(3,10)),t,0.8,1.25,2.4)
    for t in (0.3,0.7): s.win(Bk,t,0.8,1.3,2.45)
    s.win(Lf,0.5,0.85,1.3,2.45); s.win(Rt,0.5,0.85,1.3,2.45)
    # Stage 3
    # prominent tile-roofed front porch/veranda across stronghold+wing front (v=0 face, projecting to v=3.4 where no wing; wing front porch at v=10)
    s.roof_shed_v(-12.5,10.5,0,3.4,3.15,2.5,over=0.2)
    s.box(-12.5,10.5,3.15,3.4,2.3,2.55,mat='trim')  # veranda beam
    for u in (-12,-8,-4,0,4,8,10.2): s.column(u,3.25,0,2.5,0.14)
    s.roof_shed_v(-9,3,10,12.6,2.95,2.45,over=0.15)
    for u in (-8.5,-4,0,2.5): s.column(u,12.4,0,2.45,0.13)
    # unevidenced chimney removed (judge detail check)
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Total 3.9m matches Overture height 3.88m; eave 3.2m parapet photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
