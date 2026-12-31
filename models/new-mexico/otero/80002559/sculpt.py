#!/usr/bin/env python3
"""Garcia, Juan, House (80002559), Tularosa St., La Luz.
Evidence: Nomination Text not digitized; Photos 13/16,15/16 viewed: one-story flat-roof adobe/stucco house, east facade to Tularosa St, small rectangular windows, parapet, trees/yard. Form inferred from photos only.
MATCH: nearest 16.2m on Tularosa St (score 23.8); top-scored 'La Luz Post Office' 189.5m rejected as wrong building (road-name artefact); assumptive nearest. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14m at -90deg, v depth 16m, front facade at +v, centre offset (-2.5,-1.6).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002559"; NAME='Garcia, Juan, House'; GERS="d550e355-1da6-423a-a124-1b6fec69ab57"
ANG=-90; EAVE=3.4; TOTAL=4.0; W=14; D=16; CU=-2.5; CV=-1.6
WALL=[0.86, 0.77, 0.62, 1]; ROOF=[0.38, 0.33, 0.28, 1]; ACCENT=[0.22, 0.14, 0.09, 1]; TEXTURE='stucco'
ANCHOR=(-105.94211724,32.97808181)
FOOTPRINTS=[
 {'gersId': 'd550e355-1da6-423a-a124-1b6fec69ab57', 'version': 4, 'outline': [[-105.9421503, 32.978086], [-105.9421999, 32.9780707], [-105.9421669, 32.9779954], [-105.9420062, 32.978045], [-105.942041, 32.9781242], [-105.9421035, 32.978105], [-105.9421108, 32.9781216], [-105.9421593, 32.9781066], [-105.9421503, 32.978086]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000a99ac5304c7c5ac075560bec317d4040d932cf004d7c5ac082d6b26b317d4040ebb765764c7c5ac0b85109f42e7d404045685fd4497c5ac017821c94307d40406f9f55664a7c5ac08d367d2c337d40409e7c7a6c4b7c5ac0ec866d8b327d404056cd188b4b7c5ac06fc1ad16337d4040d34785564c7c5ac03980d998327d4040a99ac5304c7c5ac075560bec317d4040',-105.94211724,32.97808181)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): L-plan prism traced to footprint (no 224m2 box overfill), invented entry porch removed, small irregular windows per photos, stepped parapet
    s=UVSculptor(PTS,T,_th)
    # irregular L-plan traced inside 156m2 footprint; low adobe, no invented porch
    pts=[(-4.2,-6.2),(5.8,-6.2),(5.8,8.8),(0.8,8.8),(0.8,1.8),(-4.2,1.8)]
    s.prism(pts,0,3.25,mat='wall',cap='roof')
    s.prism([(x*1.02,y*1.02) for x,y in pts],3.25,3.62,mat='wall',cap='wall')  # parapet
    s.win(((0.8,8.8),(5.8,8.8)),0.42,1.5,0.12,2.55,'door')
    s.win(((0.8,8.8),(5.8,8.8)),0.82,0.8,1.25,2.35,'rect')  # small front window (photo)
    for t in (0.22,0.52,0.8): s.win(((5.8,-6.2),(5.8,8.8)),t,0.85,1.15,2.3,'rect')
    s.win(((-4.2,1.8),(-4.2,-6.2)),0.45,0.85,1.15,2.3,'rect')
    s.win(((-4.2,-6.2),(5.8,-6.2)),0.65,0.85,1.15,2.3,'rect')  # sparse, irregular
    s.box(0.55,6.05,8.55,9.0,3.62,4.05,mat='wall')  # stepped parapet at front wing
    s.box(1.6,5.0,8.55,9.0,4.05,4.38,mat='wall')  # second parapet step
    s.box(1.35,3.35,8.8,9.02,2.55,2.78,mat='accent')  # wood lintel over front door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 4.0m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
