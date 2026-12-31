#!/usr/bin/env python3
"""Rice Meetinghouse (80001337), NE of McCall, McCall, Idaho.
Evidence read/viewed: Modest hand-hewn log meeting house, approx. 60x35 ft, gabled roof, saddle-notched squared log ends, long horizontal log-framed windows (no glass, interior shutters) on north and east, door centre of south side, one open interior with log trusses, no additions. Photos (SW and NW views, 1979): low log walls, steep corrugated-metal gable roof, boarded long openings.
MATCH: Chosen top candidate score 36.5, dist 3.5 m, area 141 m2, 13.7x10.3 m; margin over next (11.7). Footprint is somewhat smaller than the nominal 18.3x10.7 m text dimensions (approx. in text); model rooted at footprint scale, flagged. Rejected 28 m shed-sized candidate and distant blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg, W=13.7m D=10.3m (documented/footprint dimensions above).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001337"; NAME='Rice Meetinghouse'; GERS="05b00353-b4c3-4ea5-8d9f-654102d77770"
ANG=0; EAVE=2.35; TOTAL=5.9; W=13.7; D=9.4  # Stage-5: depth inset in too-small outline, steeper roof
WALL=[0.36, 0.27, 0.19, 1]; ROOF=[0.55, 0.56, 0.55, 1]; ACCENT=[0.25, 0.19, 0.13, 1]; TEXTURE="clapboard"  # horizontal log courses
ANCHOR=(-116.0647336,44.9293468)
FOOTPRINTS=[
 {'gersId': '05b00353-b4c3-4ea5-8d9f-654102d77770', 'version': 4, 'outline': [[-116.064664, 44.929384], [-116.064838, 44.929384], [-116.064838, 44.929291], [-116.064664, 44.929291], [-116.064664, 44.929384]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a04e797423045dc07cb60e0ef67646406f62484e26045dc07cb60e0ef67646406f62484e26045dc0cbbbea01f3764640a04e797423045dc0cbbbea01f3764640a04e797423045dc07cb60e0ef6764640",-116.0647336,44.9293468)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    # Stage-5: inset depth (9.4m in 10.3m outline) + low eave/steep ridge
    # for documented 60x35ft proportions; log-course bands seated on walls.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    for h in (0.55,1.0,1.45,1.9): s.band(-W2,W2,-D2,D2,h,h+0.09,mat='accent',off=0.035)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.win(((-W2,-D2),(W2,-D2)),0.5,1.1,0.1,2.2,'door')
    for t in (0.22,0.78): s.win(((-W2,-D2),(W2,-D2)),t,2.4,1.05,2.0)  # south boarded openings in photo
    for t in (0.28,0.72): s.win(((-W2,D2),(W2,D2)),t,2.6,1.05,2.0)
    s.win(((W2,-D2),(W2,D2)),0.5,2.6,1.05,2.0)
    for u,v in ((-W2,-D2),(W2,-D2),(-W2,D2),(W2,D2)): s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,EAVE,mat='accent')
    s.band(-W2,W2,-D2,D2,0.0,0.35,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Stage-5 eave 2.35m/total 5.9m steep corrugated gable;  from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
