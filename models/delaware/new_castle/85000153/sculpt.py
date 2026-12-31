#!/usr/bin/env python3
"""Keil, Max, Building (712-714 N. Market St., Wilmington).
Evidence: 712-714 N Market (nomination; NPS point layer swaps 700/712): mid-19c 3-story single-bay Italianate refronted 1936/38 Art Deco/Moderne, rectangular load-bearing brick, single-story rear wing; curving glass display, terra-cotta base, recessed entrance, fluted metal strip + sign over storefront; floors 2-3 peach terra-cotta, parapet, vertical bands both sides, large central structural glass-block window floor 2 (photo: tall grid window spanning upper front, Lucille's sign). Distinct building from 700 (85000152): narrower, mid-block.
MATCH: DISTINCT from 85000152 (700). REASSIGNED by nomination: named a9ab9781 score45.3 (in 85000152 list) 181.8m2; 5.5m front~19ft parcel, 33.3m depth~110.5ft, .05ac. Top-for-this-ref Braunstein 405e012d at 700 corner rejected (swapped point). Identity confident.
Frame u at -28 deg (depth ESE from Market/Poplar), v NE along front; anchor = footprint ring vertex-mean, never NRHP point. Bespoke, explicit dims."""
import sys
from pathlib import Path
REF="85000153"; NAME='Keil, Max, Building'; GERS="a9ab9781-477e-435a-b2da-6f3a0b750333"
ANG=-28; EAVE=11.0; TOTAL=11.6
WALL=[0.9, 0.74, 0.6, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.35, 0.45, 0.48, 1]; TEXTURE="brick"
ANCHOR=(-75.54919723333333, 39.74289898333333)
FOOTPRINTS=[{'gersId': 'a9ab9781-477e-435a-b2da-6f3a0b750333', 'version': 1, 'outline': [[-75.5490629, 39.7428768], [-75.54941, 39.7430126], [-75.5494388, 39.7429691], [-75.5491062, 39.7428389], [-75.5490933, 39.7428338], [-75.5490722, 39.7428627], [-75.5490629, 39.7428768]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000009abcb7d823e352c0837a449616df43401a868f8829e352c00ac270091bdf4340d3495b012ae352c02338899c19df4340f9c1548e24e352c02bd9565815df4340f97c395824e352c084ae8e2d15df43402389b9ff23e352c08af5fc1f16df43409abcb7d823e352c0837a449616df4340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-22.0,4.0,-2.8,2.8,0,11.0)  # main 3-story block
    s.walls(4.0,11.3,-2.6,2.6,0,4.2)  # single-story rear wing
    s.box(-22.0,4.0,-2.8,2.8,11.0,11.3,mat='roof'); s.box(4.0,11.3,-2.6,2.6,4.2,4.45,mat='roof')
def openings(s):
    F=((-22.0,-2.8),(-22.0,2.8))  # Market 5.6m
    s.win(F,0.5,1.6,0.1,3.6,"door")
    for t in (0.18,0.82): s.win(F,t,1.5,0.6,3.7)  # curving display (flat approx)
    s.win(F,0.5,2.7,5.4,10.2)  # glass-block central window
    for vface,sgn in ((-2.8,-1),(2.8,1)):
        seg=((-22.0,vface),(4.0,vface))
        for h0,h1 in ((5.4,7.6),(8.4,10.4)):
            for i in range(5): s.win(seg,(i+0.5)/5,1.1,h0,h1)
def refine(s):
    s.band(-22.0,4.0,-2.8,2.8,0,0.55,mat='accent',off=0.1)
    s.band(-22.0,4.0,-2.8,2.8,10.65,11.0,mat='trim',off=0.13)  # parapet
    for v in (-2.45,2.45): s.box(-22.35,-21.95,v-0.28,v+0.28,4.3,11.0,mat='trim')  # vertical bands
    s.box(-22.45,-21.95,-2.8,2.8,4.15,4.6,mat='trim')  # fluted strip/sign band

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0 total 11.6 m from nomination storeys/photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
