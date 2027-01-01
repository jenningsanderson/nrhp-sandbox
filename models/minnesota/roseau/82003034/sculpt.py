#!/usr/bin/env python3
"""Canadian National Depot (82003034), 121 Main Ave. N.E., Warroad.
Evidence: 1914 Canadian National (Canadian Northern) depot, rectangular brick approx. 115x27ft: two-story central portion with combination gable-hip roof (stationmaster's quarters above, ticket/railroad offices below), one-story waiting-room and baggage-room extensions to either side, broad hipped canopy roof on large open brackets on stone impost blocks sheltering the entire perimeter, original sash and doors, asphalt-composition shingle roof; now Warroad City Hall/offices. Nomination photo viewed (central gable, chimney, bracketed canopy, baggage door).
MATCH: Score 31.5, dist 8.5m, area 487.4m2, name 'Warroad City Office' - the depot's documented current use as city offices/hall, confirming identity despite score below 34; assumptive flag per brief. Footprint 12.9x39.8m exceeds the 27x115ft (8.2x35m) walls because it captures the perimeter canopy roof; walls modelled inset within it. Marvin Home Center candidate (3627m2) rejected as oversize/wrong building. Anchor = footprint ring vertex-mean, never the NRHP point.
Frame: u at 16deg from east, bounds u -7.6..5.3, v -24.0..16.0 (m about anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003034"; NAME="Canadian National Depot"; GERS="2b96050c-ed4d-418a-883c-2bdfd30242ac"
ANG=16; EAVE=3.7; TOTAL=9.0; U0,U1,V0,V1=-7.6,5.3,-24.0,16.0
WALL=[0.42, 0.24, 0.18, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.72, 0.66, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-95.3182919,48.9064117)
FOOTPRINTS=[
 {'gersId': '2b96050c-ed4d-418a-883c-2bdfd30242ac', 'version': 1, 'outline': [[-95.3182921, 48.906562], [-95.3184511, 48.9065302], [-95.3182915, 48.9061861], [-95.3181325, 48.906218], [-95.3182921, 48.906562]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cf04d4e55ed457c0efe53e390a74484004f8b88061d457c00deb7c2e0974484011c64fe35ed457c07ecbf7e7fd734840ddd26a485cd457c0f58590f3fe734840cf04d4e55ed457c0efe53e390a744840",-95.3182919,48.9064117)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-5.5,3.2,-21.0,-6.0,0,3.6)  # one-story wing
    s.walls(-5.5,3.2,6.0,13.0,0,3.6)  # one-story wing
    s.walls(-5.5,3.2,-6.0,6.0,0,6.8)  # two-story centre
    s.roof_hip(-7.6,5.3,-24.0,16.0,3.7,5.4,5.5,over=0.2)  # broad perimeter canopy
    s.roof_gable(-5.5,3.2,-6.0,6.0,6.8,9.0,axis='v',over=0.45)  # centre gable-hip, gable shown

    EF=((3.2,-21.0),(3.2,13.0)); WF=((-5.5,13.0),(-5.5,-21.0))
    for seg in (EF,WF):
        for t in (0.10,0.24,0.38,0.62,0.76,0.90): s.win(seg,t,1.05,1.1,3.1)
        s.win(seg,0.5,1.4,0.15,3.0,'door')
    CF=((3.2,-6.0),(3.2,6.0))
    for t in (0.25,0.5,0.75): s.win(CF,t,1.05,4.6,6.4)
    CW=((-5.5,6.0),(-5.5,-6.0))
    for t in (0.25,0.5,0.75): s.win(CW,t,1.05,4.6,6.4)
    NF=((-5.5,13.0),(3.2,13.0)); SF=((3.2,-21.0),(-5.5,-21.0))
    s.win(NF,0.5,2.6,0.15,3.2,'door')  # baggage door
    s.win(SF,0.5,1.2,1.1,3.0)

    for i in range(11):  # canopy brackets on stone imposts, both long sides
        v=-20+i*3.3
        s.box(3.15,5.05,v-0.14,v+0.14,2.85,3.65,mat='trim')
        s.box(-7.35,-5.45,v-0.14,v+0.14,2.85,3.65,mat='trim')
    s.chimney(-1.1,3.6,8.0,10.0,0.8)
    s.box(3.25,3.45,-3.5,1.5,3.95,4.4,mat='accent')  # station sign band, lettering not modelled
    s.band(-5.5,3.2,-21.0,13.0,0,0.5,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 9.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
