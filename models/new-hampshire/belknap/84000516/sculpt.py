#!/usr/bin/env python3
"""Dana Meeting House (84000516), Dana Hill Rd., New Hampton.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-belknap-1).
1-story wooden meetinghouse, eastern long side to Dana Hill Rd, clapboard cornerboards fieldstone foundation, 12/12 sash moulded trim, box cornice lateral eaves, close gable verges returns, asphalt gable roof, brick chimney north slope near ridge; each facade 5 bays, east central double doors pilasters/lintel sheltered 1-story open gable entry porch basket arches sign, 2 windows each side; north/south gable ends central door flanked 2 windows each side + attic louver; west rear 5 high windows central higher. Photo 1 east/north viewed.
MATCH: CONFIDENT exact-name candidate 712a06cf score50 name-sim1.00 area171.6m2 (dist46.2m NRHP point offset); others unnamed far, rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 84deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000516"; NAME="Dana Meeting House"; GERS="712a06cf-3700-41e2-be23-32c5f707c6f2"
ANG=84; EAVE=4.2; TOTAL=7.4
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.8, 0.78, 0.74, 1]; TEXTURE="clapboard"
ANCHOR=(-71.632264425, 43.642663225)
FOOTPRINTS=[{'gersId': '712a06cf-3700-41e2-be23-32c5f707c6f2', 'version': 2, 'outline': [[-71.6323254, 43.642736], [-71.6323452, 43.6426014], [-71.6322034, 43.6425905], [-71.6321837, 43.642725], [-71.6323254, 43.642736]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000875bf40478e851c01efb592c45d245401672005878e851c091ae3ec340d24540e1da3f0576e851c0321ccf6740d245401d249fb275e851c02aa913d044d24540875bf40478e851c01efb592c45d24540",-71.632264425,43.642663225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.5,7.5,-5.8,5.8,0,4.2)
    s.roof_gable(-7.5,7.5,-5.8,5.8,4.2,7.4,axis='u',over=0.35)
    # east front -v, u=north
    s.win(((-7.5,-5.8),(7.5,-5.8)),0.5,1.7,0.3,3.1,'door')
    for t in (0.12,0.3,0.7,0.88): s.win(((-7.5,-5.8),(7.5,-5.8)),t,1.05,1.5,3.7)
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(((-7.5,5.8),(7.5,5.8)),t,1.05,1.6,3.8)
    for seg in [((-7.5,-5.8),(-7.5,5.8)),((7.5,-5.8),(7.5,5.8))]:
        s.win(seg,0.5,1.25,0.3,3.0,'door')
        for t in (0.14,0.3,0.7,0.86): s.win(seg,t,1.0,1.5,3.7)
        s.win(seg,0.5,0.7,5.2,6.1)
    # entry porch east
    s.roof_gable(-1.9,1.9,-8.3,-5.7,3.15,4.35,axis='v',over=0.2)
    for u in (-1.75,1.75):
        for v in (-8.1,-6.0): s.column(u,v,0,3.15,r=0.13)
    s.band(-7.5,7.5,-5.8,5.8,3.9,4.25,mat='trim',off=0.09)
    s.chimney(1.2,1.6,5.8,7.9,w=0.8,mat='accent')
    s.steps(((-7.5,-5.8),(7.5,-5.8)),0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2/total 7.4m from 1-story form + Photo 1 proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
