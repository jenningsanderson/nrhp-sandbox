#!/usr/bin/env python3
"""McClure--Hilton House (89002058), 16 Tinker Rd., Merrimack.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1.5-story Cape Cod, 5x3 bays, faces south, white clapboard, granite foundation, asphalt gable, large central brick chimney + secondary NE chimney, off-center 4-panel door w/ transom + low gable lattice porch, 9/6 sash, 1-story east wing (former woodshed) gable roof, wing south door+porch, 9/6 and triple 12/8 windows, east gable 2x 9/6. Barn across Tinker Rd is second contributing building, not in matched footprint.
MATCH: assumptive: nearest <=25m (6.9m, score 33.1), house class, house+wing plan; all other candidates >180m; identity_held. GERS ae54e333-0598-4d9c-a63c-18e8b72b889b v2 score 33.1 dist 6.9m area 167.7m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 10deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="89002058"; NAME="McClure--Hilton House"; GERS="ae54e333-0598-4d9c-a63c-18e8b72b889b"
ANG=10; EAVE=3.3; TOTAL=6.4
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.528691419,42.811413663)
FOOTPRINTS=[
 {'gersId': 'ae54e333-0598-4d9c-a63c-18e8b72b889b', 'version': 2, 'outline': [[-71.528557, 42.8114359], [-71.5285689, 42.8114808], [-71.5286862, 42.811464], [-71.5286874, 42.8114684], [-71.5288384, 42.8114469], [-71.5288161, 42.8113626], [-71.5287527, 42.8113716], [-71.5287512, 42.8113657], [-71.528719, 42.8113703], [-71.5287201, 42.8113743], [-71.52867, 42.8113814], [-71.5286797, 42.811418], [-71.5286621, 42.8114205], [-71.528661, 42.8114165], [-71.5286459, 42.8114187], [-71.528647, 42.811423], [-71.528557, 42.8114359]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000009a44bde0d3e151c071a6ae21dd674540b1cba612d4e151c07caa549ade6745402db6a4fed5e151c0d0f0660dde674540aa33ad03d6e151c065de4f32de6745409d37047dd8e151c065f8f47ddd6745404ac67b1fd8e151c04919ccbada674540fd8a9015d7e151c09c734b06db67454021ee450fd7e151c04f4ccdd4da67454086713788d6e151c00db963fbda674540398fd48cd6e151c04ea8f11cdb6745401618b2bad5e151c096ca8058db674540c86361e3d5e151c060b1868bdc6745409f888f99d5e151c0e8667fa0dc674540ec6af294d5e151c0a777f17edc67454087ea9c55d5e151c071ee6591dc6745403a083a5ad5e151c0711c78b5dc6745409a44bde0d3e151c071a6ae21dd674540",-71.528691419,42.811413663)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11,1.2,-4,5.7,0,3.3)  # main Cape block 12.2x9.7m
    s.roof_gable(-11,1.2,-4,5.7,3.3,6.4,axis='u',over=0.25)
    s.walls(1.2,11.2,0,5.6,0,2.8)  # east 1-story wing, footprint-rooted (front stepped north)
    s.roof_gable(1.2,11.2,0,5.6,2.8,4.7,axis='u',over=0.25)

    F=((1.2,-4),(-11,-4)); Bk=((-11,5.7),(1.2,5.7)); Wf=((-11,-4),(-11,5.7)); Ef=((11.2,5.6),(11.2,0))
    WF=((11.2,0),(1.2,0))
    for t in (0.18,0.36,0.68,0.86): s.win(F,t,0.9,0.9,2.7)
    s.win(F,0.52,1.0,0.1,2.5,'door')
    for t in (0.3,0.55,0.8): s.win(Wf,t,0.85,0.9,2.6)
    for t in (0.35,0.65): s.win(Wf,t,0.7,3.9,5.2)
    for t in (0.3,0.6): s.win(Bk,t,0.85,0.9,2.6)
    s.win(WF,0.82,0.95,0.1,2.4,'door')
    for t in (0.25,0.45,0.62): s.win(WF,t,0.95,0.9,2.5)
    for t in (0.35,0.65): s.win(Ef,t,0.85,0.9,2.5)

    s.chimney(-4.9,0.85,5.2,7.6,w=1.5,mat='accent')  # large central brick chimney
    s.chimney(0.2,4.2,4.6,6.4,w=0.8,mat='accent')  # secondary NE chimney
    s.box(-6.2,-4.4,-4.9,-4,2.55,2.75,mat='trim')  # entrance porch roof
    s.column(-6.0,-4.75,0,2.55,0.07); s.column(-4.6,-4.75,0,2.55,0.07)
    s.box(2.2,3.8,-0.9,0,2.4,2.58,mat='trim')
    s.column(2.4,-0.75,0,2.4,0.07); s.column(3.6,-0.75,0,2.4,0.07)
    s.band(-11,1.2,-4,5.7,0,0.45,mat='accent',off=0.05)  # granite foundation
    s.steps(F,0.52,w=1.4,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3/total 6.4m: 1.5-story Cape form + photo proportion; Overture height 5.9m corroborates roof scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
