#!/usr/bin/env python3
"""Glennwanis Hotel (03000199), 209-215 E. Barnard St., Glennville.
Evidence: 1926 two-story brick U-shaped hotel, front facade bottom of U, gable-on-hip roof wide eaves, running-bond brick, stringcourse between floors, two interior chimneys, single+paired double-hung windows, symmetrical nine-bay front, three-part arched loggia (arched open window either side of open entry; center three bays enclosed arched multi-light flanking recessed entrance), rear courtyard inside U. Photo 1 viewed (9 arches).
MATCH: chosen GERS 340e942b-fe16-4eb8-a9fe-7454eaf47a90 v4, score 90.0, dist 0.0m, area 698.4m2. Margin 68.0 over next candidate; evidence ['point-in-footprint', 'dist 0.0m']; name=None.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=26.8m at -20.9deg, v=26.1m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: U courtyard open at rear as documented; loggia arches modelled as arched openings on front plane."""
import math, sys
from pathlib import Path
REF="03000199"; NAME="Glennwanis Hotel"; GERS="340e942b-fe16-4eb8-a9fe-7454eaf47a90"
ANG=-20.94; EAVE=6.9; TOTAL=9.4; W=26.78; D=26.08
WALL=[0.55, 0.36, 0.3, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.2, 0.23, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-81.92598085,31.93533824)
FOOTPRINTS=[{'gersId': '340e942b-fe16-4eb8-a9fe-7454eaf47a90', 'version': 4, 'outline': [[-81.9259265, 31.9353751], [-81.9259921, 31.9352287], [-81.9258796, 31.9351924], [-81.9257721, 31.9354323], [-81.9260614, 31.9355256], [-81.9261647, 31.9352949], [-81.9260559, 31.9352598], [-81.9259945, 31.9353971], [-81.9259265, 31.9353751]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fcff3861427b54c024fe17be74ef3f40ae765e74437b54c0d5c7e8256bef3f402682829c417b54c0be77e5c468ef3f4027439fd93f7b54c03f1fc07d78ef3f40a1c50897447b54c01e92109b7eef3f406b4d4e48467b54c0979d8f7c6fef3f402431f77f447b54c07543ae2f6def3f40a8716f7e437b54c0f345312f76ef3f40fcff3861427b54c024fe17be74ef3f40",-81.92598085,31.93533824)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: U blocks scaled to outline extents (deeper front block, wider wings, narrower courtyard)
    s.walls(-W2,W2,-1.0,D2,0,EAVE); s.walls(-W2,-2.7,-D2,-1.0,0,EAVE); s.walls(2.7,W2,-D2,-1.0,0,EAVE)
    s.roof_hip(-W2,W2,-1.0,D2,EAVE,TOTAL,3.2,over=0.85); s.roof_hip(-W2,-2.7,-D2,-1.0,EAVE,TOTAL-0.4,2.6,over=0.7); s.roof_hip(2.7,W2,-D2,-1.0,EAVE,TOTAL-0.4,2.6,over=0.7)
    # Stage 2: openings/features
    for i in range(9):
        t=(i+0.5)/9
        if 3<=i<=5: s.win(F,t,1.7,0.35,3.35,'arch')  # centre three enclosed arched multi-light
        else: s.win(F,t,2.0,0.25,3.35,'arch',mat='trim')  # open side loggia arches, lighter/open read
        if i%2:  # paired upper windows as photographed
            s.win(F,t-0.022,0.72,4.45,6.35); s.win(F,t+0.022,0.72,4.45,6.35)
        else: s.win(F,t,1.15,4.45,6.35)
    s.win(F,0.5,1.8,0.15,3.2,'door'); s.box(-1.6,1.6,D2,D2+1.15,3.35,3.52,mat='trim')  # entry awning in Photo 1
    for t in (0.2,0.45,0.7,0.9):
        s.win(Lf,t,1.05,1.2,3.1); s.win(Lf,t,1.05,4.45,6.35); s.win(Rt,t,1.05,1.2,3.1); s.win(Rt,t,1.05,4.45,6.35)
    s.win(Bk,0.20,1.05,1.2,3.1); s.win(Bk,0.80,1.05,1.2,3.1)  # wing-back centres
    # Stage 3: materials/refinement
    s.band(-W2,W2,-1.0,D2,3.75,4.05,mat='trim',off=0.09); s.band(-W2,W2,-1.0,D2,EAVE-0.32,EAVE,mat='trim',off=0.09)
    s.chimney(-W*0.30,D2*0.55,EAVE+0.6,TOTAL+0.65,0.85); s.chimney(W*0.30,D2*0.55,EAVE+0.6,TOTAL+0.65,0.85)
    s.steps(F,0.5,w=2.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 9.4m from stories + nomination/photo proportion; Overture height 5.414224624633789 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
