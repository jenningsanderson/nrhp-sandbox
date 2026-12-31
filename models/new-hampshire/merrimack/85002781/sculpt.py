#!/usr/bin/env python3
"""Millville School (85002781), 2 Fiske Rd., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1923 brick Georgian Revival school, 1 story over semi-exposed basement, abbreviated T plan, broad hipped roof, granite beltcourses, 6/6 main and 3/3 basement windows; south front 7 bays, center 3-bay pavilion, pedimented columned porch, double doors+transom, shed dormer above, arched/fanlight recessed windows; 1954 flat-roof kindergarten wing east with secondary entrance; chimneys at ridge ends+center. Photos viewed front.
MATCH: Chosen 93cc8094 score34.1 dist5.9m area506.7m2 stepped outline matching main+pavilion+east wing; margin over all others (score0, >216m). Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 39.8m at 14.4deg, v depth 16.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002781"; NAME="Millville School"; GERS="93cc8094-22f0-49d6-bcfb-ec2f48274430"
ANG=14.4; EAVE=5.8; TOTAL=8.6; W=39.8; D=16.4
WALL=[0.50, 0.27, 0.19, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-71.5741257,43.1973659)
FOOTPRINTS=[
 {'gersId': '93cc8094-22f0-49d6-bcfb-ec2f48274430', 'version': 1, 'outline': [[-71.5739179, 43.1975004], [-71.5743932, 43.197411], [-71.574354, 43.1973004], [-71.5742437, 43.1973212], [-71.574232, 43.197288], [-71.5740924, 43.1973143], [-71.5741036, 43.1973459], [-71.5740097, 43.1973636], [-71.5740208, 43.1973949], [-71.5738894, 43.1974197], [-71.5739179, 43.1975004]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b2c52412bbe451c035796fb147994540de42b2dbc2e451c0726f7ec344994540ea944737c2e451c06ebeb62341994540c7dba568c0e451c05b6732d24199454044149337c0e451c056f2b1bb4099454075b80ceebde451c03ec450984199454004a1061dbee451c0f63f65a1429945408e452e93bce451c0deb5df354399454052cebcc1bce451c0d7f26f3c4499454059219b9abae451c0068b790c45994540b2c52412bbe451c035796fb147994540",-71.5741257,43.1973659)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1
    s.walls(-19.8,9.1,-2.4,10.2,0,EAVE); s.roof_hip(-19.8,9.1,-2.4,10.2,EAVE,TOTAL,7.0,over=0.45)
    s.walls(-10.5,1.2,-6.2,-2.4,0,EAVE); s.roof_shed_v(-10.5,1.2,-6.2,-2.4,5.45,6.15,over=0.35)  # pavilion: subordinate shed roof, no own hip (stage-5)
    s.walls(9.1,19.2,1.6,10.2,0,3.9); s.box(8.9,19.4,1.4,10.4,3.9,4.15,mat='roof')  # 1954 wing: lowered/shortened flat roof (stage-5)
    # stage 2
    P=((-10.5,-6.2),(1.2,-6.2))
    s.win(P,0.5,2.0,0.7,3.6,'door')
    for t in (0.18,0.82): s.win(P,t,1.1,2.2,4.7); s.win(P,t,1.0,0.35,1.5)
    for seg,ts in ((((-19.8,-2.4),(-10.5,-2.4)),(0.25,0.55,0.85)),(((1.2,-2.4),(9.1,-2.4)),(0.2,0.5,0.82))):
     for t in ts: s.win(seg,t,1.15,2.2,4.9,'arch'); s.win(seg,t,1.0,0.35,1.5)
    for seg in (((-19.8,10.2),(-19.8,-2.4)),((9.1,-2.4),(9.1,1.0))):
     for t in (0.3,0.6): s.win(seg,t,1.1,2.2,4.7)
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(((20.0,10.2),(-19.8,10.2)),t,1.1,2.2,4.7)
    for t in (0.3,0.55,0.8): s.win(((9.1,1.6),(19.2,1.6)),t,1.5,1.6,3.4)
    s.win(((19.2,1.6),(19.2,10.2)),0.5,1.1,0.4,2.6,'door')
    s.dormer(-4.65,-4.6,'S',5.9,w=2.6,h=1.25,depth=1.8)
    # stage 3
    s.band(-19.8,9.1,-2.4,10.2,1.75,2.05,mat='trim',off=0.08); s.band(-10.5,1.2,-6.2,-2.4,1.75,2.05,mat='trim',off=0.08)
    s.box(-7.6,-1.7,-8.15,-6.2,4.55,4.85,mat='trim'); s.roof_gable(-7.6,-1.7,-8.15,-6.2,4.85,5.8,axis='v',over=0.18,gable='trim')  # pedimented porch gable, not pyramid (stage-5)
    for u in (-7.3,-5.6,-3.7,-2.0): s.column(u,-7.9,0.7,4.55,0.16)
    s.steps(P,0.5,w=3.2,top=0.7,n=4)
    s.chimney(-16.5,3.9,7.2,9.3,w=0.95,mat='wall'); s.chimney(6.0,3.9,7.2,9.3,w=0.95,mat='wall'); s.chimney(-4.65,1.5,7.6,9.9,w=1.05,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.6m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
