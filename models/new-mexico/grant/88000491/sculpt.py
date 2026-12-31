#!/usr/bin/env python3
"""Mimbres School (88000491), E of NM 61 and Forest Rt. 73, Mimbres.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1890s stuccoed adobe school, corrugated metal gabled roofs, wood shingles in gables, 6/1 and 6/6 double-hung singly/tandem, double doors with transom, central front gable in photo, adobe room added north rear 1985, ornamental fence/sheds not modelled. Photo 35 viewed.
MATCH: Nearest 5.4m score 34.6; 282m2 footprint larger than school alone (may include rear addition/yard structures), model at school scale. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18m at 90deg, v depth 10m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000491"; NAME='Mimbres School'; GERS="eefe63a6-1897-47c0-87c4-4ac7ba672964"
ANG=90; EAVE=3.8; TOTAL=5.8; W=18; D=8.6; CU=0; CV=0
WALL=[0.92, 0.89, 0.82, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.38, 0.3, 0.22, 1]; TEXTURE='stucco'
ANCHOR=(-107.98171642, 32.8548027)
FOOTPRINTS=[
 {'gersId': 'eefe63a6-1897-47c0-87c4-4ac7ba672964', 'version': 4, 'outline': [[-107.9816107, 32.8547699], [-107.9817767, 32.8549258], [-107.981875, 32.8548519], [-107.981709, 32.854696], [-107.9816107, 32.8547699]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000005000000d679afb5d2fe5ac0770d9f19696d4040639ef06dd5fe5ac0d9c067356e6d4040a4703d0ad7fe5ac034b67cc96b6d4040164cfc51d4fe5ac0d102b4ad666d4040d679afb5d2fe5ac0770d9f19696d4040',-107.98171642,32.8548027)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(-6,6,-D2-2.6,-D2,0,2.7)  # rear adobe addition, demoted
    s.roof_gable(U0,U1,V0,V1,EAVE,4.85,axis='u',over=0.32)  # lower flanking wing roofs
    # Stage 2: openings/features
    for t in (0.09,0.16,0.84,0.91): s.win(F,t,1.15,0.95,2.65,'rect')  # tandem wing windows
    for t in (0.167, 0.5, 0.833): s.win(Lf,t,0.95,1.00,2.50,'rect'); s.win(Rt,t,0.95,1.00,2.50,'rect'); s.win(Bk,t,0.95,1.00,2.50,'rect')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.walls(-3.7,3.7,D2-1.2,D2+1.7,0,4.7); s.roof_gable(-3.7,3.7,D2-1.2,D2+1.7,4.7,7.05,axis='v',over=0.3)  # FULL-HEIGHT central front gable (photo-defining)
    # Stage 6: wood-shingle field clipped to the gable TRIANGLE (was a dark
    # rectangular billboard), with tapering shingle courses.
    s.B.g.triangle('accent',P(T(-3.55,D2+1.72),4.68),P(T(3.55,D2+1.72),4.68),P(T(0,D2+1.72),6.98))
    for h,wdt in ((5.05,3.05),(5.5,2.4),(5.95,1.72),(6.4,1.05)): s.box(-wdt,wdt,D2+1.7,D2+1.8,h,h+0.1,mat='roof')  # shingle courses
    s.win(((-3.7,D2+1.7),(3.7,D2+1.7)),0.5,2.1,0.12,3.15,'door')  # double door
    s.win(((-3.7,D2+1.7),(3.7,D2+1.7)),0.5,2.1,3.22,3.72,'rect')  # transom
    s.win(((-3.7,D2+1.78),(3.7,D2+1.78)),0.5,0.95,5.55,6.35,'rect')  # gable window in shingle field
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.8m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
