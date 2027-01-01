#!/usr/bin/env python3
"""Holly Santa Fe Depot (95000935), 302 S. Main St., Holly, Colorado.
Evidence: Section7+Photos: 28x161ft one-story red brick depot E-W, concrete trim/stringcourse, east passenger gabled section 8ft overhang exposed rafters, cross-gables N/S curvilinear coping Santa Fe emblem, arched basket-handle openings, freight west stepped parapet small high windows.
MATCH: score35.8 dist4.2 margin20.1; footprint 56x15.6 merged platform, text dims 49.1x8.5 modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -4.2deg, W=49.1m D=8.5m centred CU=-10.5 CV=0.0 (footprint extents); front facade N side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000935"; NAME='Holly Santa Fe Depot'; GERS="7327aaf8-07bd-4323-86e9-bf33c64e32ff"
ANG=-4.2; EAVE=4.6; TOTAL=7.6; W=49.1; D=8.5; CU=-10.5; CV=0.0
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-102.1233427,38.05039382142858)
FOOTPRINTS=[
 {'gersId': '7327aaf8-07bd-4323-86e9-bf33c64e32ff', 'version': 1, 'outline': [[-102.1231431, 38.050334], [-102.1231326, 38.0504454], [-102.1231951, 38.0504491], [-102.1231939, 38.0504623], [-102.1233341, 38.0504704], [-102.1233354, 38.0504559], [-102.1237729, 38.0504813], [-102.1237824, 38.0503807], [-102.1234357, 38.0503606], [-102.123437, 38.0503471], [-102.1232832, 38.0503381], [-102.1232843, 38.0503261], [-102.1232348, 38.0503232], [-102.1232333, 38.0503393], [-102.1231431, 38.050334]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000098ce9893e18759c03df031587106434093848e67e18759c0e89daffe74064340c261b36de28759c06b4eb91d7506434045e4aa68e28759c02917748c75064340d27eb5b4e48759c041b566d0750643401a5c29bae48759c0f431c4567506434064682be5eb8759c0a047d62b7606434081f4030dec8759c0bf6cf1df720643402baad95ee68759c0e30055377206434072874d64e68759c067f915c6710643405c0938dfe38759c0139f967a710643400e27d5e3e38759c04fd1ec1571064340aaee3614e38759c0731d99fd70064340cd51ec0de38759c00d9aa7847106434098ce9893e18759c03df0315871064340",-102.1233427,38.05039382142858)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Bk=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Lf=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Rt=((-W2+CU,D2+CV),(-W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=1.6)
    s.roof_gable(CU+W2-13,CU+W2-5,CV-D2-1.2,CV+D2+1.2,4.6,7.6,axis='v',over=0.8)
    # STAGE2 openings/features
    s.win(F,0.82,2.2,0.4,3.6,'arch')
    for t in (0.72,0.92):
        s.win(F,t,1.7,1.0,3.6,'arch')
    for t in (0.12,0.3,0.48,0.62):
        s.win(F,t,1.1,2.4,3.7)
    for t in (0.2,0.55):
        s.win(F,t,2.6,0.3,3.5,'door')
    s.win(Bk,0.82,2.4,0.8,3.8,'arch')
    for t in (0.15,0.35,0.55,0.68):
        s.win(Bk,t,1.1,2.4,3.7)
    s.win(Rt,0.5,2.0,0.4,3.6,'arch')
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.95,4.25,mat='trim',off=0.1)
    s.box(CU+W2-10.2,CU+W2-7.8,CV+D2+0.9,CV+D2+1.15,5.6,6.9,mat='trim')
    s.box(CU-W2,CU+W2-18,CV-D2-0.15,CV-D2+0.15,4.6,5.5,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 7.6m ridge from photo + 28ft width gable; no Overture height.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
