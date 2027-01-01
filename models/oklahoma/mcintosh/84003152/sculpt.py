#!/usr/bin/env python3
"""Rock Front (84003152), Broadway, Vernon.
Evidence read/viewed: Rock Front / Vernon Post Office: single-story random-ashlar stone rectangular building, gabled roof, horizontal wood boards on west/east gables, attenuated rafters north/south, west front central panelled door flanked by fixed 3-light windows with stone lintels, no openings north/south, east rear two small 1/1 grilled windows + disused door, flagpole SW; photos show long stone side wall, pedimented stone front.
MATCH: point-in-footprint score 90.0 area 288.9 m2; frame swapped so front is short west end, depth along long axis. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.3m at 269.7deg, v depth 25.6m, centre offset (0.63,-3.82) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003152"; NAME="Rock Front"; GERS="652c4f2a-6420-4162-8b85-4ebd244df257"
ANG=269.7; EAVE=3.6; TOTAL=5.4; W=13.3; D=25.6; CU=0.63; CV=-3.82
WALL=[0.58, 0.48, 0.38, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.78, 0.7, 0.58, 1]; TEXTURE="stone"
ANCHOR=(-95.92640708,35.2141378)
FOOTPRINTS=[
 {'gersId': '652c4f2a-6420-4162-8b85-4ebd244df257', 'version': 1, 'outline': [[-95.9263079, 35.2141919], [-95.9263837, 35.2141922], [-95.9263839, 35.2141672], [-95.9265897, 35.214168], [-95.9265903, 35.2140727], [-95.9263844, 35.2140719], [-95.9263086, 35.2140716], [-95.9263081, 35.2141669], [-95.9263079, 35.2141919]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b121eea048fb57c0b8c8e2a36a9b41400ac3dbde49fb57c0760767a66a9b41409f82b2df49fb57c01df0afd4699b4140de93e23e4dfb57c0c4ec65db699b41409dd266414dfb57c0b4bbf6bb669b41409361cbe149fb57c00dbf40b5669b41403ac0dda348fb57c04e80bcb2669b414046e1c4a148fb57c05fb12bd2699b4140b121eea048fb57c0b8c8e2a36a9b4140",-95.92640708,35.2141378)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=.35)
    s.win(F,.5,1.15,.12,2.65,'door')
    for t in (.2,.8): s.win(F,t,1.05,1.05,2.55)
    s.win(Bk,.5,1.05,.12,2.5,'door')
    for t in (.25,.75): s.win(Bk,t,.75,1.5,2.5)
    s.box(U0,U1,V1,V1+.14,EAVE,TOTAL-.15,mat='accent')
    s.column(U0-1.2,V1+1.4,0,6.2,.045,mat='trim')
    s.band(U0,U1,V0,V1,.2,.5,mat='accent',off=.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.4m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
