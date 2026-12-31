#!/usr/bin/env python3
"""St. Paul's Episcopal Church (82001657), 637 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. Symmetrical church, rectangular plan, broad medium-pitch gable roof, roof and gable ends shingled, concrete-block rusticated walls, three small gabled dormers each roof side, stained-glass pointed-arch window in front pediment, shed roof over narthex and two side chambers below pediment, entry marked by ridge roof with expressed framing. Photo: steep front gable, entry porch, side dormers.
MATCH: assumptive nearest <=25m, elongated 35x9m footprint is church-like nave; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.8m at 91.0deg, v depth 34.7m, front facade at +v (front W). Modelled main mass u -4.2..4.2, v -15.3..15.3; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Dormers moved off the gable ends onto the long roof slopes (three per side, aligned with side windows); nave shortened at the rear within the oversize footprint, front-aligned.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001657"; NAME="St. Paul's Episcopal Church"; GERS="d7d674d8-1e59-492a-ae79-12badd31764b"
ANG=90.95; EAVE=4.3; TOTAL=7.6; W=8.83; D=34.67
WALL=[0.58, 0.5, 0.43, 1]; ROOF=[0.4, 0.35, 0.3, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-114.62168385,32.71525413)
U0,U1,V0,V1=-4.24,4.24,-13.0,15.26  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': 'd7d674d8-1e59-492a-ae79-12badd31764b', 'version': 4, 'outline': [[-114.6214996, 32.7152966], [-114.6218697, 32.7152915], [-114.6218681, 32.7152116], [-114.621498, 32.7152168], [-114.6214996, 32.7152966]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000891e42a6c6a75cc052f8c7d68e5b4040e5f791b6cca75cc0abcdffab8e5b40403efbdbafcca75cc024dcbf0d8c5b4040e2218c9fc6a75cc05fc65e398c5b4040891e42a6c6a75cc052f8c7d68e5b4040",-114.62168385,32.71525413)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,4.3)
    s.roof_gable(U0,U1,V0,V1,4.3,7.6,axis='v',over=0.32)
    s.win(((U0,V1),(U1,V1)),0.5,1.5,3.2,6.4,'gothic')
    s.win(((U0,V1),(U1,V1)),0.5,1.4,0.15,2.9,'door')
    for v in (-8.5,0.5,9.5):
        s.win(((U0,v-2.2),(U0,v+2.2)),0.5,0.95,1.4,3.6,'gothic')
        s.win(((U1,v+2.2),(U1,v-2.2)),0.5,0.95,1.4,3.6,'gothic')
    s.win(((U1,V0),(U0,V0)),0.5,1.2,1.6,3.8,'gothic')
    # three dormers per LONG roof slope, spaced along the nave
    for v in (-8.5,0.5,9.5):
        s.dormer(U0+0.55,v,'W',4.85,w=1.05,h=1.3,depth=1.7)
        s.dormer(U1-0.55,v,'E',4.85,w=1.05,h=1.3,depth=1.7)
    s.box(U0-0.2,U1+0.2,V1,V1+1.7,2.95,3.35,mat='roof')  # shed narthex roof
    s.roof_gable(-1.3,1.3,V1+0.7,V1+2.5,3.05,4.0,axis='v',over=0.15)
    s.column(-1.05,V1+2.3,0,3.05,0.09); s.column(1.05,V1+2.3,0,3.05,0.09)
    s.band(U0,U1,V0,V1,4.05,4.3,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.6m from nomination form, story count and photo proportion; Overture height 3.9726650714874268 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
