#!/usr/bin/env python3
"""Nesbit, G. V., House (82000378), 308 W. Liberty, Weiser, Idaho.
Evidence read/viewed: Double-level bungalow, full two stories, two-story gabled cross-wing, main block hipped to rear of cross-wing, hip-roofed outset two-story sleeping porch beyond, narrow clapboard siding, front gables square-shingled with figure-four brackets/half-timber strips/small square attic lights, entry right of center under gabled overdoor on square posts, tripartite sitting-room window left of entry, exposed rafters, corbelled brick interior chimney, stone retaining wall. Photo view from southeast.
MATCH: Chosen candidate 0 score 31.7 dist 8.3m area 314.9m2: nearest <=25m on W. Liberty, assumptive flagged, margin 16.8. Footprint includes cross-wing/sleeping porch. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 68deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000378"; NAME='Nesbit, G. V., House'; GERS="34971fcd-0611-4313-9ad8-23fb0a631874"
ANG=68; EAVE=6.0; TOTAL=9.2
WALL=[0.84, 0.82, 0.76, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.972942738,44.249359875)
FOOTPRINTS=[
 {'gersId': '34971fcd-0611-4313-9ad8-23fb0a631874', 'version': 1, 'outline': [[-116.9730935, 44.2493069], [-116.9729943, 44.2492785], [-116.9729947, 44.2492778], [-116.9729095, 44.2492539], [-116.9728204, 44.249417], [-116.9728676, 44.2494302], [-116.9728633, 44.249438], [-116.9729986, 44.2494767], [-116.9730935, 44.2493069]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d09cf529473e5dc06515db49e91f4640716ce289453e5dc0488c9e5be81f46409beb8f8b453e5dc0364fbf55e81f4640ef1d3526443e5dc04273428de71f46406db87eb0423e5dc0810871e5ec1f4640a2557776433e5dc03fd12b54ed1f4640a23e6e64433e5dc098309a95ed1f46407183eb9b453e5dc098ce3ddaee1f4640d09cf529473e5dc06515db49e91f4640",-116.972942738,44.249359875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.0,2.0,-6.8,3.0,0,6.0)
    s.roof_gable(-10.0,2.0,-6.8,3.0,6.0,9.2,axis='v',over=0.35,gable='roof')  # square-shingled front gable
    s.walls(-2.0,10.4,-4.0,9.0,0,6.0)
    s.roof_hip(-2.0,10.4,-4.0,9.0,6.0,8.6,4.5,over=0.35)
    s.walls(4.0,10.4,3.0,9.0,0,5.4,mat='trim')  # hip-roofed sleeping porch, distinct
    s.roof_hip(4.0,10.4,3.0,9.0,5.4,7.2,2.5,over=0.35)
    s.box(0.5,5.5,-6.8,-4.6,0,0.7,mat='trim')
    s.roof_hip(0.5,5.5,-6.8,-4.6,3.4,4.25,1.1,over=0.22)
    s.column(0.80,-6.55,0.7,3.4,0.13)
    s.column(3.00,-6.55,0.7,3.4,0.13)
    s.column(5.20,-6.55,0.7,3.4,0.13)
    s.win(((-10.0,-6.8),(2.0,-6.8)),0.900,1.1,0.7,2.9,'door')
    s.win(((-10.0,-6.8),(2.0,-6.8)),0.458,2.8,1.0,2.9,'rect')
    s.win(((-10.0,-6.8),(2.0,-6.8)),0.292,1.0,4.0,5.7,'rect')
    s.win(((-10.0,-6.8),(2.0,-6.8)),0.625,1.0,4.0,5.7,'rect')
    s.win(((-10.0,-6.8),(2.0,-6.8)),0.458,0.8,7.0,8.0,'rect')
    s.win(((10.4,-4.0),(10.4,9.0)),0.308,1.2,1.0,2.9,'rect')
    s.win(((10.4,-4.0),(10.4,9.0)),0.731,1.2,3.8,5.4,'rect')
    s.win(((-10.0,3.0),(-10.0,-6.8)),0.490,1.2,1.0,2.9,'rect')
    s.win(((-10.0,3.0),(-10.0,-6.8)),0.490,1.0,4.0,5.7,'rect')
    s.brackets(((-10.0,-6.6),(2.0,-6.6)),6.0,n=6)
    s.chimney(3.0,2.0,7.0,9.6,0.8,mat='wall')
    s.steps(((0.5,-6.8),(5.5,-6.8)),0.500,w=2.2,top=0.7,n=4)
    s.box(-10.2,2.2,-7.0,-6.55,0.0,0.65,mat='trim')
    # stage-5 judge fix
    # sleeping-porch glazing both floors, east + north; rear/side openings
    for tt in (0.22,0.5,0.78):
        s.win(((10.4,3.0),(10.4,9.0)),tt,1.15,1.0,2.9,'rect'); s.win(((10.4,3.0),(10.4,9.0)),tt,1.15,3.6,5.2,'rect')
        s.win(((4.0,9.0),(10.4,9.0)),tt,1.15,1.0,2.9,'rect'); s.win(((4.0,9.0),(10.4,9.0)),tt,1.15,3.6,5.2,'rect')
    s.band(4.0,10.4,3.0,9.0,3.15,3.45,mat='roof',off=0.12)
    for tt in (0.18,0.5,0.82):
        s.win(((-10.0,3.0),(-10.0,-6.8)),tt,1.05,1.0,2.9,'rect'); s.win(((-10.0,3.0),(-10.0,-6.8)),tt,1.0,4.0,5.7,'rect')
        s.win(((-2.0,9.0),(4.0,9.0)),tt,1.05,1.0,2.9,'rect'); s.win(((-2.0,9.0),(4.0,9.0)),tt,1.0,3.8,5.6,'rect')
    s.win(((-10.0,-6.8),(2.0,-6.8)),0.12,1.0,1.0,2.9,'rect'); s.win(((-10.0,-6.8),(2.0,-6.8)),0.82,1.0,4.0,5.7,'rect')
    # enlarged gabled overdoor on square posts at entry (right of centre)
    s.roof_gable(0.2,5.8,-7.3,-4.4,3.55,4.75,axis='v',over=0.18,gable='roof')
    for u in (0.55,5.45): s.box(u-0.14,u+0.14,-7.0,-6.72,0.7,3.55,mat='trim')
    for u in (-9.4,-6.2,-3.0,0.2,1.6): s.box(u-0.1,u+0.1,-6.98,-6.8,6.0,7.6,mat='roof')  # half-timber gable strips
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.2m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
