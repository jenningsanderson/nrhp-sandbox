#!/usr/bin/env python3
"""Knearl School (97000017), 314 S. Clayton St., Brush.
Evidence (text+photos): Brick school garden basement, hipped roof broad boxed eaves, projecting gable-roof main entry 7-step stoop brick balustrade pilasters entablature, double-hung sash concrete sills, 2 brick chimneys, rear hip extension. Photo1 viewed.
MATCH: candidate#0 score36.1 dist3.9m area320m2 name=Brush Area Museum & Cultural Center evidence=['dist 3.9m']; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 23.0m at 166.7deg, v depth 22.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='97000017'; NAME='Knearl School'; GERS='e4983e59-045b-418c-9cf0-bc0d26a52004'
ANG=166.7; EAVE=5.0; TOTAL=7.2; W=23.0; D=22.9
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.62370599285714, 40.25079892142857)
FOOTPRINTS=[{"gersId":'e4983e59-045b-418c-9cf0-bc0d26a52004',"version":2,"outline":[[-103.623683, 40.2508317], [-103.623684, 40.2508828], [-103.6238129, 40.2508786], [-103.623809, 40.2508171], [-103.6238389, 40.2508164], [-103.6238356, 40.2506972], [-103.6236762, 40.2506994], [-103.6236805, 40.2507594], [-103.6236546, 40.2507564], [-103.6236557, 40.2507338], [-103.6235669, 40.2507977], [-103.6236525, 40.2508509], [-103.6236511, 40.2508318], [-103.623683, 40.2508317]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e0000008e041a6ceae759c06926ce401b20444076c24b70eae759c0809076ed1c204440ab14f18cece759c015223bca1c204440d47c957cece759c087e354c61a2044403f5efef9ece759c075a675c01a204440280527ecece759c0719989d816204440ca92944feae759c03c10feea16204440caa99d61eae759c011154fe218204440ffbffbf4e9e759c0a0a124c918204440b2dd98f9e9e759c03b808f0b182044408f972485e8e759c0bdb497231a20444065e42cece9e759c00ad6dde11b20444053a74de6e9e759c0fee5a4411b2044408e041a6ceae759c06926ce401b204440',-103.62370599285714,40.25079892142857)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,6.4,over=0.45)
    # Stage 2: openings/features
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.63,'rect')
        s.win(Bk,t,1.05,0.9,3.63,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,0.9,3.63,'rect'); s.win(Rt,t,1.0,0.9,3.63,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(6.4,0,EAVE-0.4,TOTAL+0.9,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 7.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
