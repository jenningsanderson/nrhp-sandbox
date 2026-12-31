#!/usr/bin/env python3
"""Bancroft, Timothy, House (86003241), N side of access road to Mosquitobush, off Tolman Pond Rd., Harrisville.
Evidence read/seen: NPS Text (Harrisville survey IP-12 + continuation) + Photos p.1 viewed. Large red clapboard dwelling, southern exposure, north side of Mosquitobush access road. Easternmost smaller older (1785) two-story section with leanto, center chimney in sharply peaked roof; west larger mid-19th-c. 2.5-story gable-end-to-road Greek Revival section added perpendicular, sidehall plan, covered entry in righthand bay, symmetrical 6/6 fenestration, very wide cornerboards, pronounced overhanging eaves. Photo: taller west gable section left, lower east section with center chimney and east leanto right, bush obscures fronts.
MATCH assumptive identity_held: candidate 1de3104e dist26.8m score13.2, 111.3m2 L footprint = east block 8.7x8.8m + west strip 9.0x4.1m set back north, converging with two-section perpendicular plan and north-side/southern-exposure location; same GERS is 75.2m from Wildwood Cottage (south side) and is rejected for that ref, assigned here. West depth may be ML-truncated, flagged. Anchor=footprint ring vertex-mean.
Frame: u at -8.0deg (east-ish), v north-ish. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="86003241"; NAME="Bancroft, Timothy, House"; GERS="1de3104e-43c2-470d-a560-de8eb09ba4fa"
ANG=-8.0; EAVE=5.5; TOTAL=8.0
WALL=[0.5, 0.2, 0.16, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.92, 0.91, 0.88, 1]; TEXTURE="clapboard"
ANCHOR=(-72.09902071666666,42.96507183333333)
FOOTPRINTS=[
 {'gersId': '1de3104e-43c2-470d-a560-de8eb09ba4fa', 'version': 4, 'outline': [[-72.0990274, 42.9650313], [-72.0989222, 42.9650204], [-72.0989069, 42.9650992], [-72.0991208, 42.9651215], [-72.0991279, 42.965085], [-72.0990191, 42.9650736], [-72.0990274, 42.9650313]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001b1a0577560652c0e58e4825867b45404c76c7bd540652c086fcd8c9857b454052369b7d540652c0a8b2de5e887b45409d96c4fe570652c04f95ef19897b4540c1278c1c580652c01a6ec0e7877b45407b0b3554560652c0d21d1f88877b45401b1a0577560652c0e58e4825867b4540",-72.09902071666666,42.96507183333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # MASSING east older section + leanto
    s.walls(0.1,7.4,-4.51,4.3,0,4.7)
    s.roof_gable(0.1,7.4,-4.51,4.3,4.7,7.0,axis='u',over=0.3)
    s.walls(7.4,8.76,-4.51,4.3,0,2.6)
    s.roof_shed_u(7.4,8.76,-4.51,4.3,3.5,2.7,over=0.2)
    # Stage-5: west Greek Revival section rebuilt at FULL depth (8.8m, was
    # 4.1m north strip) with south gable front aligned with east front
    # (v=-4.51); extends south of the ML-truncated L footprint, noted.
    s.walls(-8.85,-0.9,-4.51,4.3,0,5.5)
    s.roof_gable(-8.85,-0.9,-4.51,4.3,5.5,8.0,axis='v',over=0.45)
    s.walls(-0.9,0.1,-3.0,3.0,0,4.7)  # connector
    s.roof_gable(-0.9,0.1,-3.0,3.0,4.7,6.2,axis='v',over=0.2)
    # OPENINGS west front (south gable): covered entry righthand (west) bay,
    # symmetrical regular 6/6 rhythm
    WF=((-0.9,-4.51),(-8.85,-4.51))
    for u in (-1.9,-3.7,-5.5):
        s.win(WF,(-0.9-u)/7.95,0.95,3.25,4.65)
    for u in (-1.9,-3.7):
        s.win(WF,(-0.9-u)/7.95,0.95,1.0,2.45)
    s.win(WF,(-0.9+7.1)/7.95,1.1,0.15,2.5,'door')
    s.win(WF,0.5,0.85,6.0,7.15)  # gable window centred
    # west section side windows, regular
    for seg in (((-8.85,-4.51),(-8.85,4.3)),((-0.9,4.3),(-0.9,-4.51))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,0.9,1.0,2.45); s.win(seg,t,0.9,3.25,4.65)
    EF=((8.76,-4.51),(0.1,-4.51))
    for t in (0.38,0.65):
        s.win(EF,t,0.9,1.0,2.4); s.win(EF,t,0.9,3.1,4.35)
    s.win(EF,0.12,0.8,1.1,2.3)
    s.win(((8.76,-4.51),(8.76,4.3)),0.5,0.9,0.15,2.4,'door')
    for t in (0.15,0.4,0.65,0.88): s.win(((-8.85,4.3),(8.76,4.3)),t,0.9,1.2,2.5)
    for t in (0.15,0.65,0.88): s.win(((-8.85,4.3),(8.76,4.3)),t,0.9,3.2,4.5)
    # REFINEMENT
    s.chimney(4.4,-0.1,6.2,8.0,w=0.95,mat='wall')  # brick, not white accent
    for u in (-8.85,-0.9): s.box(u-0.18,u+0.18,-4.69,-4.33,0,5.5,mat='trim')  # very wide cornerboards
    s.band(-8.85,-0.9,-4.51,4.3,5.12,5.5,mat='trim',off=0.09)  # pronounced eaves
    s.band(0.1,8.76,-4.51,4.3,0,0.4,mat='roof',off=0.06)
    s.box(-8.0,-6.2,-5.55,-4.51,2.55,2.8,mat='trim')  # covered entry
    s.column(-7.8,-5.35,0,2.55,0.09); s.column(-6.4,-5.35,0,2.55,0.09)
    s.steps(WF,(-0.9+7.1)/7.95,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m (west 2.5-story section)/total 8.0m from documented section heights and photo proportion; east eave 4.7m.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
