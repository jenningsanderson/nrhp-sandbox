#!/usr/bin/env python3
"""Huechling, Otto, House (88000496), E of NM 61, Mimbres.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1917 stuccoed adobe center-hall house, asphalt shingle hipped roof with gablets, 2/2 double-hung + later sliders, single doors, porch with chamfered posts on three sides, SW facade centered door flanked symmetrically, SE facade two window/door/window groupings. Photo 38 viewed.
MATCH: Nearest 16.9m score 23.1 assumptive; 138m2 footprint fits house+porch scale; 25m2 neighbour rejected as outbuilding fragment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14m at 135deg, v depth 10m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000496"; NAME='Huechling, Otto, House'; GERS="d738b6ba-8ac6-4e49-8302-2d0451daa185"
ANG=135; EAVE=3.4; TOTAL=5.8; W=14; D=10; CU=0; CV=0
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.4, 0.36, 0.34, 1]; ACCENT=[0.36, 0.28, 0.2, 1]; TEXTURE='stucco'
ANCHOR=(-107.96803816, 32.84290842)
FOOTPRINTS=[
 {'gersId': 'd738b6ba-8ac6-4e49-8302-2d0451daa185', 'version': 4, 'outline': [[-107.9679664, 32.8428844], [-107.968071, 32.8429946], [-107.9681458, 32.8429444], [-107.9680412, 32.8428343], [-107.9679664, 32.8428844]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000001ee85729f3fd5ac08027d2a2e36b40402f4d11e0f4fd5ac030da3e3fe76b4040a030cd19f6fd5ac0552c239ae56b40408fcb1363f4fd5ac039398dfee16b40401ee85729f3fd5ac08027d2a2e36b4040',-107.96803816,32.84290842)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.2,over=0.35)
    # Stage 2: openings/features
    for t in (0.125, 0.375, 0.625, 0.875): s.win(F,t,1.05,1.00,2.50,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Lf,t,0.95,1.00,2.50,'rect'); s.win(Rt,t,0.95,1.00,2.50,'rect'); s.win(Bk,t,0.95,1.00,2.50,'rect')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.box(-W2-1.8,W2+1.8,D2,D2+2.0,2.85,3.1,mat='roof')  # wraparound porch roof front
    s.box(-W2-1.8,-W2,-D2,D2+2.0,2.85,3.1,mat='roof'); s.box(W2,W2+1.8,-D2,D2+2.0,2.85,3.1,mat='roof')
    for i in range(6): s.column(-W2-1.4+i*3.3,D2+1.8,0,2.85,0.09,mat='trim')
    s.chimney(2.5,0,4.6,6.4,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.8m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
