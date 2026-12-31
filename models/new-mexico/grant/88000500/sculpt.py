#!/usr/bin/env python3
"""Andazola, Trinidad, House (88000500), SE of NM 61 and S of Eby Ranch Rd., Dwyer.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1893 stuccoed adobe Hispanic vernacular: single-file section side-facing gables, gabled rear addition, Anglo shed-roofed front porch, asphalt shingle gables, 2/2 double-hung + wood casements, stuccoed exterior chimney. Photo 68 (N/W sides) viewed.
MATCH: Nearest 6.6m score 33.4 assumptive (just under 34); clear nearest by 40m margin, 185m2 fits house+addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16m at 90deg, v depth 9m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000500"; NAME='Andazola, Trinidad, House'; GERS="124a0ee9-7778-4dba-8013-d4072df8ac19"
ANG=90; EAVE=3.3; TOTAL=4.35; W=16; D=9; CU=0; CV=0
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.42, 0.38, 0.35, 1]; ACCENT=[0.34, 0.26, 0.18, 1]; TEXTURE='stucco'
ANCHOR=(-107.87653526, 32.62020236)
FOOTPRINTS=[
 {'gersId': '124a0ee9-7778-4dba-8013-d4072df8ac19', 'version': 4, 'outline': [[-107.8764481, 32.620216], [-107.8765219, 32.6202875], [-107.876666, 32.6201819], [-107.8765922, 32.6201104], [-107.8764481, 32.620216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000000c89c5b917f85ac05c3ae63c634f404094ae4fef18f85ac00e4faf94654f4040f8e0b54b1bf85ac01b09d91e624f404070bb2b161af85ac06af40fc75f4f40400c89c5b917f85ac05c3ae63c634f4040',-107.87653526,32.62020236)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(-4.2,3.2,-D2-4.2,-D2,0,3.0); s.roof_gable(-4.2,3.2,-D2-4.2,-D2,3.0,4.35,axis='v',over=0.25)  # narrower, lower gabled rear addition, distinct plane
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    for t in (0.09,0.24,0.76,0.91): s.win(F,t,1.25,0.8,2.78,'rect')  # 2/2 front windows clear of porch door
    for t in (0.22, 0.5, 0.78): s.win(Lf,t,1.05,0.85,2.65,'rect'); s.win(Rt,t,1.05,0.85,2.65,'rect')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,0.9,2.6,'rect')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    # Stage 6: main pitch shallowed; porch roof dropped clear of the eave
    # with a shadow gap and fascia so the planes no longer merge.
    s.box(-W2+0.3,W2-0.3,D2-0.05,D2+0.12,3.02,3.3,mat='trim')  # eave shadow gap above porch
    s.roof_shed_v(-W2+0.4,W2-0.4,D2+0.15,D2+2.05,2.92,2.42,over=0.16)  # porch shed, separated plane
    s.box(-W2+0.4,W2-0.4,D2+1.95,D2+2.12,2.28,2.46,mat='accent')  # porch fascia
    for i in range(5): s.column(-W2+1+i*3.5,D2+1.85,0,2.42,0.1,mat='accent')
    s.chimney(W2-0.4,0,2.6,5.05,0.62)  # stuccoed chimney, reduced
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.2m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
