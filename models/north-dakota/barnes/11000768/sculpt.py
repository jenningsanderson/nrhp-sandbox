#!/usr/bin/env python3
"""Green Consolidated School, 39 R St. SE., Valley City.
Evidence: Green Consolidated School, 39 R St SE, Valley City vicinity. Section 7 (Photos PDF not digitized; Text photos): two-story frame, 48x42ft + 15x16ft two-story south entrance, full concrete basement, hipped roof exposed rafter tails, smaller hip over entrance, ribbons of six 1/1 windows east/west both stories (west upper sided over), tripartite window over entry, tall brick chimney south roof slope, rear addition. Overture-named Green Consolidated School footprint 242m from NRHP point, shape/dims converge.
Match: reassignment: named footprint 242m from point, dims/shape converge. GERS 0735e390-f267-4165-a440-5e8e05c10a18 v1, score 25.0, 242.3m from NRHP point, 281.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.1222085625, 46.849034724999996), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='11000768'; NAME='Green Consolidated School'; GERS='0735e390-f267-4165-a440-5e8e05c10a18'
ANG=0; EAVE=8.4; TOTAL=11.2
WALL=[0.9, 0.86, 0.74, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.24, 0.3, 0.36, 1]; TEXTURE='clapboard'
ANCHOR=(-98.1222085625,46.849034724999996)
FOOTPRINTS=[
 {"gersId": '0735e390-f267-4165-a440-5e8e05c10a18', "version": 1, "outline": [[-98.1220935, 46.8491393], [-98.1223192, 46.8491403], [-98.1223204, 46.8490128], [-98.1222744, 46.8490126], [-98.1222747, 46.8489807], [-98.1221459, 46.8489801], [-98.1221456, 46.8490061], [-98.1220948, 46.8490059], [-98.1220935, 46.8491393]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000078634161d08758c0c99fb998b06c474011ebe813d48758c09a1b1da1b06c47408e68f118d48758c054f19073ac6c4740d5480158d38758c02b72e371ac6c474035684359d38758c0b4b74a66ab6c4740cb75093dd18758c0373a4261ab6c47406b56c73bd18758c060cd5c3bac6c4740bf40b566d08758c0374eaf39ac6c474078634161d08758c0c99fb998b06c4740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-8.5,8.8,-2.4,11.7,0,8.4)
    s.roof_hip(-8.5,8.8,-2.4,11.7,8.4,11.2,6)
    s.walls(-5,4.8,-6,-2.4,0,8.0)
    s.roof_hip(-5,4.8,-6,-2.4,8.0,9.6,3.5)

def identity(s):
    s.win(((-5,-6),(4.8,-6)),0.5,2.2,0.5,3.6,"door")
    row(s,((-5,-6),(4.8,-6)),[0.28,0.5,0.72],1.1,5.4,7.6)
    for seg in [((8.8,-2.4),(8.8,11.7)),((-8.5,11.7),(-8.5,-2.4))]:
        row(s,seg,[0.14,0.28,0.42,0.56,0.7,0.84],1.1,2.2,4.6)
        row(s,seg,[0.14,0.28,0.42,0.56,0.7,0.84],1.1,5.6,8.0)
    row(s,((8.8,11.7),(-8.5,11.7)),[0.25,0.5,0.75],1.2,5.6,8.0)
    row(s,((-8.5,-2.4),(-5,-2.4)),[0.5],1.1,5.6,8.0)
    row(s,((4.8,-2.4),(8.8,-2.4)),[0.5],1.1,5.6,8.0)

def finish(s):
    s.band(-8.5,8.8,-2.4,11.7,8.05,8.45,mat="trim",off=0.14)
    s.chimney(0,1.5,10.2,12.4,0.85,mat="wall")
    s.steps(((-5,-6),(4.8,-6)),0.5,w=3.0,top=0.8,n=5)
    s.rail(((8.95,2),(8.95,9)),4.8,5.7,n=9)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m basement + 2 stories (12ft ceilings), hip ridge 11.2m.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
