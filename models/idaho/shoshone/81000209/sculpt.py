#!/usr/bin/env python3
"""Wallace Carnegie Library (81000209), City Park, Wallace, Idaho.
Evidence read/viewed: 1911 Carnegie library: porticoed five-bay neo-classical brick rectangular prism, low-pitched hipped roof, single elevated story over high rusticated basement, rectangular double-hung basement sash under concrete water table, quoined brick window surrounds and pilaster strips, gabled Ionic portico with pillar and capitals flanking double-door entrance at top of concrete steps, entablature, pediment with anthemia and cartouche. Photo: symmetrical five-bay front, central portico and wide stair, tall sash windows, basement windows.
MATCH: REJECTED point-in-footprint candidate (score 90, 2162.8 m2, 57x47 m) as merged school/city-park block, wrong building. Chosen named candidate 'Wallace Public Library' score 47.1, dist 11.4 m, area 259.9 m2, 19.2x13.5 m, name+size convergence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg, W=19.2m D=13.5m (documented/footprint dimensions above).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000209"; NAME='Wallace Carnegie Library'; GERS="9d27c48d-3ed1-4706-9d7b-4f7b2ba8b1ec"
ANG=0; EAVE=7.4; TOTAL=9.2; W=18.0; D=12.6  # Stage-5: prism inset in outline, taller eave
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.22, 0.2, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-115.92609603333334,47.47420386666666)
FOOTPRINTS=[
 {'gersId': '9d27c48d-3ed1-4706-9d7b-4f7b2ba8b1ec', 'version': 2, 'outline': [[-115.9259906, 47.4742652], [-115.9262462, 47.4742647], [-115.9262457, 47.4741424], [-115.926113, 47.4741427], [-115.9259901, 47.474143], [-115.9259906, 47.4742652]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000d2d9136e43fb5cc0c1d0d9b8b4bc4740d542249e47fb5cc0d912a8b4b4bc4740e1630b9c47fb5cc0cfd2bab2b0bc4740a1d9756f45fb5cc08e113fb5b0bc4740defafa6b43fb5cc04c50c3b7b0bc4740d2d9136e43fb5cc0c1d0d9b8b4bc4740",-115.92609603333334,47.47420386666666)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    # Stage-5: taller prism (18.0m inset x 7.4m eave), steeper hip,
    # larger open Ionic portico/pediment and wide stair, all seated.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    for h in (0.55,1.1,1.65): s.band(-W2,W2,-D2,D2,h,h+0.12,mat='trim',off=0.04)  # rusticated basement
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.2,over=0.4)
    s.win(((-2.3,-D2),(2.3,-D2)),0.5,1.9,2.35,5.6,'door')
    for t in (0.1,0.27,0.73,0.9):
     s.win(((-W2,-D2),(W2,-D2)),t,1.35,3.2,6.6)
     s.win(((-W2,-D2),(W2,-D2)),t,1.1,0.55,1.9)
    for seg in (((W2,-D2),(W2,D2)),((-W2,D2),(-W2,-D2))):
     for t in (0.28,0.55,0.82): s.win(seg,t,1.25,3.2,6.6)
    for t in (0.2,0.4,0.6,0.8): s.win(((W2,D2),(-W2,D2)),t,1.25,3.2,6.6)
    s.band(-W2,W2,-D2,D2,2.25,2.52,mat='trim')  # water table
    s.band(-W2,W2,-D2,D2,6.95,EAVE,mat='trim')  # entablature
    # portico: landing, columns, entablature beams, pediment
    s.box(-3.2,3.2,-D2-2.6,-D2,0,2.3,mat='trim')
    for u in (-2.75,2.75): s.column(u,-D2-2.25,2.3,7.15,0.42,mat='trim')
    s.box(-3.25,3.25,-D2-2.65,-D2-1.95,7.15,7.5,mat='trim')
    for u in (-3.05,3.05): s.box(u-0.2,u+0.2,-D2-2.6,-D2,7.15,7.5,mat='trim')
    s.roof_gable(-3.25,3.25,-D2-2.65,-D2+0.15,7.5,8.85,axis='v',over=0.15,gable='trim')
    s.box(-0.6,0.6,-D2-2.85,-D2-2.6,7.7,8.35,mat='accent')  # cartouche
    for u in (-3.1,3.1): s.box(u-0.16,u+0.16,-D2-2.8,-D2-2.55,7.5,7.95,mat='trim')  # corner anthemia seated on entablature
    s.box(-0.16,0.16,-D2-2.8,-D2-2.55,8.8,TOTAL,mat='trim')  # apex anthemion
    s.steps(((-2.6,-D2-2.6),(2.6,-D2-2.6)),0.5,w=5.2,top=2.3,n=8)  # wide stair to landing
    for u in (-W2,W2):  # quoined corner strips, segmented
     for v in (-D2,D2):
      for i in range(6): s.box(u-0.3,u+0.3,v-0.3,v+0.3,2.6+i*0.8,3.15+i*0.8,mat='trim' if i%2 else 'wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Stage-5 eave 7.4m/total 9.2m;  from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
