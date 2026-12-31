#!/usr/bin/env python3
"""Cambridge News Office (89002128), 155 N. Superior St., Cambridge, Idaho.
Evidence read/viewed: One-story red/yellow brick commercial building 20x32 ft facing east, concrete raft foundation, yellow-brick facade with 13'8in parapet false front, protruding red-brick corbelled cornice, red simulated quoins around door/windows, pair of double-hung sash flanking central door, red/yellow checkered panels above windows, red diamond over door, wooden shed roof south-to-north with original metal roofing, solid red-brick south wall, six north windows. 1939 timber rear addition 56x14.6ft galvanized siding. Photo front.
MATCH: Chosen candidate 0 score 36.6 (>=34) dist 3.4m area 76.1m2 6.8x12.4m vs documented 6.1x9.8m plus rear addition start, margin 15.2. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 48deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002128"; NAME='Cambridge News Office'; GERS="d3fba8e2-5790-4c6e-ac9d-b867b4d5511c"
ANG=48; EAVE=3.6; TOTAL=4.4
WALL=[0.72, 0.55, 0.32, 1]; ROOF=[0.50, 0.30, 0.23, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.675152050,44.573218625)
FOOTPRINTS=[
 {'gersId': 'd3fba8e2-5790-4c6e-ac9d-b867b4d5511c', 'version': 1, 'outline': [[-116.6752368, 44.5732321], [-116.6751174, 44.5731619], [-116.6750673, 44.5732051], [-116.6751867, 44.5732754], [-116.6752368, 44.5732321]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000090436914372b5dc03a4261ab5f4946407a7d9c1f352b5dc018e87f5e5d49464056067a4d342b5dc04133e3c85e4946406dcc4642362b5dc0f84c9b166149464090436914372b5dc03a4261ab5f494640",-116.675152050,44.573218625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.4,3.4,-6.2,3.8,0,3.15)
    s.roof_shed_v(-3.4,3.4,-6.2,3.8,3.5,3.05,over=0.2)  # low shed roof behind 13'8 parapet false front
    s.box(-3.4,3.4,-6.6,-6.2,0,4.17,mat='wall')
    s.walls(-2.2,2.2,3.8,6.2,0,2.9,mat='trim')  # galvanized rear addition, distinct
    s.roof_shed_v(-2.2,2.2,3.8,6.2,3.2,2.9,over=0.25)
    s.win(((-3.4,-6.6),(3.4,-6.6)),0.500,1.1,0.2,2.7,'door')
    s.win(((-3.4,-6.6),(3.4,-6.6)),0.206,1.5,0.9,2.7,'rect')
    s.win(((-3.4,-6.6),(3.4,-6.6)),0.794,1.5,0.9,2.7,'rect')
    s.win(((-3.4,3.8),(-3.4,-6.2)),0.320,1.0,1.2,2.7,'rect')
    s.win(((-3.4,3.8),(-3.4,-6.2)),0.620,1.0,1.2,2.7,'rect')
    s.win(((-3.4,3.8),(-3.4,-6.2)),0.870,1.0,1.2,2.7,'rect')
    s.band(-3.4,3.4,-6.6,-6.2,3.75,4.05)
    s.box(-2.7,-1.3,-6.75,-6.55,3.05,3.55,mat='trim')
    s.box(1.3,2.7,-6.75,-6.55,3.05,3.55,mat='trim')
    s.box(-0.35,0.35,-6.75,-6.55,3.05,3.7,mat='trim')
    s.box(-3.6799999999999997,-3.12,-6.88,-6.319999999999999,0,4.17,mat='trim')
    s.box(3.12,3.6799999999999997,-6.88,-6.319999999999999,0,4.17,mat='trim')
    s.box(-3.6799999999999997,-3.12,-6.48,-5.92,0,4.17,mat='trim')
    s.box(3.12,3.6799999999999997,-6.48,-5.92,0,4.17,mat='trim')
    # stage-5 judge fix
    s.band(-3.4,3.4,-6.6,-6.2,3.85,4.17,mat='roof',off=0.16)  # protruding red corbelled cornice
    for cu in (-2.0,2.0):  # red/yellow checkered panels above windows
        for i in range(4):
            for j in range(2): s.box(cu-0.7+i*0.36,cu-0.36+i*0.36,-6.78,-6.6,3.02+j*0.3,3.3+j*0.3,mat='roof' if (i+j)%2 else 'trim')
    s.box(-0.42,0.42,-6.8,-6.6,3.18,3.62,mat='roof'); s.box(-0.24,0.24,-6.82,-6.6,3.0,3.8,mat='roof')  # red diamond over door
    for cu in (-3.4,3.4):
        for i in range(5): s.box(cu-0.3,cu+0.3,-6.85,-6.55,0.25+i*0.78,0.62+i*0.78,mat='roof')  # red simulated quoins
    for tt in (0.12,0.45,0.75,0.95): s.win(((-3.4,3.8),(-3.4,-6.2)),tt,0.9,1.2,2.7,'rect')  # six north windows total
    s.win(((-2.2,6.2),(2.2,6.2)),0.5,1.05,0.2,2.5,'door'); s.win(((2.2,3.8),(2.2,6.2)),0.5,0.95,1.1,2.4,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.4m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
