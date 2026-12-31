#!/usr/bin/env python3
"""Johnson Home Farm. Evidence: NPS Text Sec.7 + Photo ph01 viewed (front looking south, wing left/east). Built c.1790 two-story five-bay gable-roof post-and-plank house 39x22 ft center-passage, interior brick chimneys each gable end, common-rafter gable heavily weathered wood shingle, exterior composite shingling resembling red brick over white weatherboard, faces north; front symmetrically fenestrated five-bay central door+transom, one-story shed porch shelters three center bays; rear four windows+central door 1st, five windows 2nd; west elevation one window 1st, two attic. Two-story wood-frame kitchen wing abuts east wall (text: mid-19th c. p.1 / early-19th c. p.2), opposing north/south entries, one-story enclosed shed porch entire rear elevation of wing. MATCH: top candidate unnamed score 34.7 dist 5.3m area 289.9 ML footprint oversize/merged; main+wing fitted to text dims inside footprint, south excess unmodelled. Identity medium. Anchor unverified.
Frame u at 20 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001133"; NAME="Johnson Home Farm"; GERS="7af8a106-a659-48e5-a293-eb500069796c"
ANG=20; EAVE=6.2; TOTAL=9.2
WALL=[0.42, 0.28, 0.22, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.15, 0.14, 0.13, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.58260253, 39.41159273)
FOOTPRINTS=[
 {'gersId': '7af8a106-a659-48e5-a293-eb500069796c', 'version': 4, 'outline': [[-75.5825893, 39.4115209], [-75.5826027, 39.4115491], [-75.5824774, 39.4115846], [-75.582497, 39.4116258], [-75.5825254, 39.4116177], [-75.5825531, 39.4116762], [-75.5826288, 39.4116547], [-75.5826192, 39.4116346], [-75.5827918, 39.4115857], [-75.5827406, 39.411478], [-75.5825893, 39.4115209]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000f89fa12449e552c06c8f83b7acb44340ecc3d55c49e552c0609912a4adb443402fea494f47e552c0c444decdaeb4434029417fa147e552c04d987a27b0b44340b7859d1848e552c035fa87e3afb44340bd2bcc8c48e552c052c543ceb1b443404b6d4eca49e552c052dfe819b1b4434063810aa249e552c076734c71b0b443402058fa754ce552c02a8018d7aeb443404ac33a9f4be552c00283a44fabb44340f89fa12449e552c06c8f83b7acb44340",-75.58260253,39.41159273)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-15.6,-3.4,-2.2,4.9,0,0.4,mat='trim'); s.box(-3.8,4.8,-4.7,4.7,0,0.35,mat='trim')  # stage5 slab to extended wing/porch
    s.walls(-15.4,-3.6,-2.0,4.7,0,6.2)  # main 11.8x6.7m = 39x22 ft, facade north v=4.7
    s.roof_gable(-15.4,-3.6,-2.0,4.7,6.2,8.7,axis="u",over=0.4)
    s.walls(-3.6,4.6,-2.2,4.5,0,5.6)  # stage5: east kitchen wing extended east toward footprint east lobe (photo 3-bay wing), lower than main
    s.roof_gable(-3.6,4.6,-2.2,4.5,5.6,7.7,axis="u",over=0.35)
    s.walls(-3.6,4.6,-4.5,-2.2,0,2.7,mat='trim')  # stage5: enclosed rear porch extended south to footprint step v=-4.5, full wing length (text)
    s.roof_shed_v(-3.6,4.6,-4.5,-2.2,2.7,3.25,over=0.2)
    s.box(-12.6,-6.4,4.7,6.1,0,0.35,mat='trim')  # front porch deck (outside footprint)
def openings(s):
    for u in (-13.9,-11.6,-7.4,-5.1):  # north facade windows both floors
        s.win(((u-0.55,4.7),(u+0.55,4.7)),0.5,0.9,1.1,3.0); s.win(((u-0.55,4.7),(u+0.55,4.7)),0.5,0.9,4.0,5.8)
    s.win(((-10.1,4.7),(-8.9,4.7)),0.5,1.1,0.35,2.75,"door"); s.win(((-10.05,4.7),(-8.95,4.7)),0.5,0.9,4.0,5.8)
    for u in (-13.9,-11.6,-7.4,-5.1): s.win(((u-0.55,-2.0),(u+0.55,-2.0)),0.5,0.9,1.1,3.0)  # rear 1st four
    for u in (-13.9,-11.6,-9.5,-7.4,-5.1): s.win(((u-0.55,-2.0),(u+0.55,-2.0)),0.5,0.9,4.0,5.8)  # rear 2nd five
    s.win(((-10.1,-2.0),(-8.9,-2.0)),0.5,1.1,0.35,2.75,"door")  # rear central door
    s.win(((-15.4,0.8),(-15.4,1.9)),0.5,0.85,1.1,2.9)  # west 1st one window
    for v in (0.4,2.3): s.win(((-15.4,v-0.4),(-15.4,v+0.4)),0.5,0.6,6.6,7.5)  # west attic two
    for u in (-2.3,0.5,3.3): s.win(((u-0.55,4.5),(u+0.55,4.5)),0.5,0.9,3.8,5.3)  # stage5 wing north 3 bays upper (ph01)
    for u in (-2.3,3.3): s.win(((u-0.55,4.5),(u+0.55,4.5)),0.5,0.9,1.1,2.9)
    s.win(((0.0,4.5),(1.0,4.5)),0.5,1.0,0.35,2.6,"door")  # opposing north entry, centre bay
    s.win(((4.6,0.6),(4.6,1.7)),0.5,0.85,1.1,2.9); s.win(((4.6,0.6),(4.6,1.7)),0.5,0.85,3.8,5.3)
    s.win(((-5.2,-2.0),(-4.4,-2.0)),0.5,0.7,0.1,1.1,"door")  # stage5 documented bulkhead door, rear wall east side
def refine(s):
    s.roof_shed_v(-12.6,-6.4,4.7,6.1,3.55,3.1,over=0.2)  # front shed porch, high at wall
    for u in (-12.2,-9.5,-6.8): s.column(u,5.85,0.35,3.15,0.09)
    s.band(-15.4,-3.6,-2.0,4.7,5.95,6.25,mat='trim',off=0.09)
    s.chimney(-14.9,1.35,6.2,9.2,0.9,mat='wall'); s.chimney(-4.1,1.35,6.2,9.2,0.9,mat='wall')
    s.steps(((-10.1,6.1),(-8.9,6.1)),0.5,w=1.9,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/ridge 8.7m two-story from ph01, chimneys 9.2; wing eave 5.6/ridge 7.7. Overture height 5.56m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
