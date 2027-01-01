#!/usr/bin/env python3
"""Statenville Consolidated School (88000606), GA 94, Statenville.
Evidence: 1931 one-story textured red-brick Collegiate Gothic consolidated school (Lloyd Greer), concrete foundation, asphalt multi-hipped roof, recessed arched entryways with gabled parapets, SCS cartouche over front (north) entrance, original window openings with replaced sash, 1938-39 additions in smooth red brick, auditorium wing. Photos 1-5 viewed (main entrance facing south camera, east additions, auditorium wing/entrance, rear).
MATCH: score 90.0 point-in-footprint, margin 74.8; 3415.8m2 footprint is the merged attached school complex (original + additions), not a single block - modelled as the attached multi-hipped complex within the footprint, flagged merged/complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, main rect U-41..23 x V13..38 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000606"; NAME="Statenville Consolidated School"; GERS="0bf7554f-05f6-4648-b111-4e4f725785cc"
ANG=0; EAVE=3.8; TOTAL=6.6
U0,U1,V0,V1=-41,23,13,38
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-83.02443921,30.70283292)
FOOTPRINTS=[
 {'gersId': '0bf7554f-05f6-4648-b111-4e4f725785cc', 'version': 2, 'outline': [[-83.0245205, 30.7024153], [-83.0240749, 30.7023662], [-83.0240573, 30.7024845], [-83.0242, 30.7025002], [-83.0241505, 30.7028325], [-83.0242859, 30.7028474], [-83.0242829, 30.7028675], [-83.024227, 30.7028613], [-83.0242034, 30.7030203], [-83.0242994, 30.7030308], [-83.0242935, 30.7030709], [-83.0243649, 30.7030787], [-83.0243704, 30.7030412], [-83.0244883, 30.7030541], [-83.0244722, 30.7031628], [-83.0246407, 30.7031812], [-83.0246559, 30.7030787], [-83.0248666, 30.7031017], [-83.0248846, 30.7029793], [-83.0246725, 30.7029562], [-83.0247266, 30.7025901], [-83.0245726, 30.7025733], [-83.0245693, 30.7025957], [-83.0245463, 30.7025932], [-83.0244913, 30.7029641], [-83.0244113, 30.7029554], [-83.0244702, 30.7025581], [-83.0244988, 30.7025612], [-83.0245205, 30.7024153]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d00000038656ebe91c154c0c4b5357dd1b33e40e30973718ac154c0d8d07245ceb33e40b92ea1278ac154c069723106d6b33e400b24287e8cc154c0f76e980dd7b33e40a7eb89ae8bc154c0e010aad4ecb33e40409072e68dc154c02114a5ceedb33e408856ddd98dc154c0d9ebdd1fefb33e40882b67ef8cc154c0c11fd9b7eeb33e40eedc6a8c8cc154c092ec6c23f9b33e40ff13121f8ec154c0aa1496d3f9b33e40580053068ec154c0f0445a74fcb33e40e62acc318fc154c0a20337f7fcb33e4063bfdd488fc154c098bd1182fab33e409ee85f3791c154c097d17e5afbb33e4051aad8f390c154c088c32d7a02b43e40a32996b693c154c07b29e1ae03b43e40d20957f693c154c0a20337f7fcb33e40d070146a97c154c013431779feb33e4023cb93b597c154c0d5438f73f6b33e401327f73b94c154c03b8501f0f4b33e40d795e01e95c154c04dfeddf1dcb33e402c58f49892c154c0f58a02d8dbb33e4014ff1c8b92c154c06bcfd14fddb33e4038efa42a92c154c05964e025ddb33e405622f54391c154c017c38b74f5b33e40c8c969f48fc154c0ee8b95e2f4b33e40802e75eb90c154c0370affd8dab33e40a4326a6391c154c04370010ddbb33e4038656ebe91c154c0c4b5357dd1b33e40",-83.02443921,30.70283292)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # north original classroom/auditorium range
    # stage-5: separated narrower ranges (courtyard gaps), not overlapping slabs
    s.walls(-41,23,20,38,0,EAVE); s.roof_hip(-41,23,20,38,EAVE,6.6,6)
    # west/central classroom range running south, auditorium-height west end
    s.walls(-27,-9,-27,20,0,4.1); s.roof_hip(-27,-9,-27,20,4.1,6.4,6)
    # south-east smooth-brick addition range, detached in plan from west range
    s.walls(0,36,-51,-20,0,3.5); s.roof_hip(0,36,-51,-20,3.5,5.9,7)
    # east link block, narrower than stage-3
    s.walls(16,28,-12,20,0,3.5); s.roof_hip(16,28,-12,20,3.5,5.7,5)
    # Stage 2: openings/features
    NF=((-41,38),(23,38))
    for t in (0.06,0.15,0.24,0.33,0.42,0.68,0.77,0.86,0.95):
        s.win(NF,t,1.7,0.9,3.1)  # regular classroom rhythm
    s.win(NF,0.55,2.7,0.1,3.4,'arch')  # recessed arched main entry, enlarged
    EF=((36,-51),(36,-20))
    for t in (0.12,0.30,0.48,0.66,0.84,0.95): s.win(EF,t,1.7,0.9,3.0)
    WF=((-41,20),(-41,38))
    for t in (0.25,0.55,0.85): s.win(WF,t,1.7,0.9,3.1)
    SF=((0,-51),(36,-51))
    for t in (0.10,0.24,0.38,0.62,0.76,0.90): s.win(SF,t,1.7,0.9,3.0)
    s.win(SF,0.5,2.4,0.1,3.3,'arch')  # second recessed arched entry
    # Stage 3: materials/refinement
    # gabled parapet over main entry + cartouche plaque (lettering not modelled)
    s.box(-9.5,-2.5,37.4,38.7,3.3,5.3,mat='wall')  # projecting gabled parapet bay
    s.pyramid(-6,38.0,3.6,0.8,5.3,6.5,mat='wall')
    s.box(-7.0,-5.0,38.55,38.85,3.7,4.8,mat='trim')  # SCS cartouche, enlarged (lettering not modelled)
    s.box(15,21,-51.7,-50.4,3.2,4.9,mat='wall'); s.pyramid(18,-51.0,3.2,0.8,4.9,6.0,mat='wall')
    s.band(-41,23,20,38,3.55,3.8,mat='trim',off=0.06)
    s.steps(((-41,38),(23,38)),0.55,w=2.6,top=0.3,n=2)
    for u,v in ((-30,29),(5,29),(-18,-5),(18,-35)):
        s.chimney(u,v,4.6,6.0,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.8m from nomination stories/form + photo proportion; Overture height 3.7925992012023926 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
