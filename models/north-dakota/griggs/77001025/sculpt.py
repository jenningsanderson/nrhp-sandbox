#!/usr/bin/env python3
"""Griggs County Courthouse (1884), Rollin Ave, Cooperstown. Section 7 + Photos
1-2 viewed: originally 91x48ft, 2-story raised basement, stone foundation, red
brick red mortar, white-brick recessions with black lozenge patterns under
2nd-story windows, white banding, dark water table, pilasters, corbel table
arcaded pointed arches at eaves, gables on all four elevations interrupting
multi-hipped cedar-shingle roof, round-arch gable windows, segmental-arch 1st/2nd
openings, flat basement lintels; stair tower NE corner pyramidal roof, ornate
vane, gabled dormer oculus each slope, entrance gable fanlight door; 1918 brick
vault rear south, 1960 brick auditor addition SW corner.
Match: certain: point-in-footprint 527m2, bbox 31.3x19.9m contains 91x48ft original + SW 1960 addition + S vault; named 76.7x23.1m footprint S rejected as merged courthouse-square fabric. Chosen abfbde35-5014-4196-bc83-37970267850e v2 score 90.0 0.0m 527.1m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: red-brick colour + wall factor, raised NE tower with tall pyramidal spire/vane, white-brick lozenge panels with dark centres N+S, white banding, pilasters, corbel arcade, lowered hip roof."""
import sys
from pathlib import Path
REF="77001025"; NAME='Griggs County Courthouse'; GERS="abfbde35-5014-4196-bc83-37970267850e"
ANG=0; EAVE=10.8; TOTAL=21.9
WALL=[0.54, 0.29, 0.22, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-98.12465171,47.44196751)
FOOTPRINTS=[
 {"gersId": "abfbde35-5014-4196-bc83-37970267850e", "version": 2, "outline": [[-98.1247893, 47.4420059], [-98.1248443, 47.4420058], [-98.1248438, 47.4418676], [-98.1246418, 47.4418679], [-98.1246419, 47.441896], [-98.1244284, 47.4418963], [-98.1244289, 47.4420205], [-98.1245546, 47.4420203], [-98.1245547, 47.4420476], [-98.1247894, 47.4420472], [-98.1247893, 47.4420059]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000299428cfc8758c0cc913aa693b84740e465f272fd8758c037d263a593b84740ef86d970fd8758c0bd94151e8fb84740bcad9921fa8758c07bd399208fb84740860d0522fa8758c0da1d520c90b84740642c89a2f68758c0995cd60e90b84740580ba2a4f68758c0aed4b32094b847403f64dbb3f88758c08555061f94b847400ac446b4f88758c03da3080495b84740ccf8ad8cfc8758c0e9a4ad0095b847400299428cfc8758c0cc913aa693b84740",-98.12465171,47.44196751)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-11.0,16.8,-7.9,6.7,0,10.8)                 # original 91x48ft block
    s.roof_hip(-11.0,16.8,-7.9,6.7,10.8,13.9,6.0,over=0.6)    # multi-hipped roof, lowered
    s.walls(11.2,16.8,-0.6,6.7,0,16.4)                  # NE stair tower, raised
    s.pyramid(14.0,3.05,3.1,3.95,16.4,20.7,mat="roof")  # tall pyramidal spire
    s.walls(-14.5,-7.0,-11.0,-4.0,0,4.6)                # 1960 SW auditor addition
    s.box(-14.7,-6.8,-11.2,-3.8,4.6,5.0,mat="wall")
    s.walls(-2.0,4.0,-10.6,-7.9,0,5.2)                  # 1918 S register vault
    s.box(-2.2,4.2,-10.8,-7.7,5.2,5.6,mat="wall")
    for u in (-4.0,6.0):                               # N/S roof gables
        s.roof_gable(u-2.6,u+2.6,-8.4,7.2,10.8,13.4,axis="v",over=0.3)

def identity(s):
    for u in (-8.5,-4.5,-0.5,3.5,7.5):                  # N facade segmental windows
        for h0,h1 in ((1.2,3.4),(4.6,7.4),(8.2,10.2)):
            s.win(((-11.0,6.7),(16.8,6.7)),(u+11.0)/27.8,1.5,h0,h1,"arch")
    for u in (-8.5,-4.5,7.5,10.0):                      # S rear windows
        for h0,h1 in ((4.6,7.4),(8.2,10.2)):
            s.win(((16.8,-7.9),(-11.0,-7.9)),(16.8-u)/27.8,1.5,h0,h1,"arch")
    for v in (-5,-1,3):                                 # W elevation
        for h0,h1 in ((4.6,7.4),(8.2,10.2)):
            s.win(((-11.0,-7.9),(-11.0,6.7)),(v+7.9)/14.6,1.5,h0,h1,"arch")
    for v in (-5,-2.5):                                 # E elevation S of tower
        for h0,h1 in ((4.6,7.4),(8.2,10.2)):
            s.win(((16.8,6.7),(16.8,-7.9)),(6.7-v)/14.6,1.5,h0,h1,"arch")
    s.win(((16.8,6.7),(16.8,-0.6)),0.5,1.8,0.4,3.8,"door")   # tower entrance E
    for h in (5.2,8.6,11.8):                            # tower round-arch windows
        s.win(((11.2,6.7),(16.8,6.7)),0.5,1.5,h,h+2.2,"arch")
        s.win(((16.8,6.7),(16.8,-0.6)),0.5,1.5,h,h+2.2,"arch")
    for u in (-4.0,6.0):                                # gable round-arch windows N
        s.win(((u-2.6,7.2),(u+2.6,7.2)),0.5,1.7,11.0,13.0,"arch")
    s.dormer(14.0,5.4,"N",16.9,w=1.2,h=1.5,depth=1.5)   # tower dormers w/ oculus
    s.dormer(15.6,3.0,"E",16.9,w=1.2,h=1.5,depth=1.5)

def finish(s):
    s.band(-11.0,16.8,-7.9,6.7,10.35,10.85,mat="trim",off=0.1)  # corbel table
    s.band(-11.0,16.8,-7.9,6.7,3.9,4.25,mat="accent",off=0.07)  # dark water table
    for u in (-8.5,-4.5,-0.5,3.5,7.5):                  # white-brick lozenge panels N+S
        s.box(u-0.8,u+0.8,6.7,6.9,7.5,8.1,mat="trim")
        s.box(u-0.28,u+0.28,6.9,7.02,7.65,7.95,mat="accent")  # black lozenge centre
        s.box(u-0.8,u+0.8,-8.1,-7.9,7.5,8.1,mat="trim")
        s.box(u-0.28,u+0.28,-8.22,-8.1,7.65,7.95,mat="accent")
    for _h in (4.35,7.35):                              # white brick banding courses
        s.band(-11.0,16.8,-7.9,6.7,_h,_h+0.28,mat="trim",off=0.07)
    for u in (-10.5,-6.5,-2.5,1.5,5.5,9.5):             # N pilasters between bays
        s.box(u-0.35,u+0.35,6.7,7.0,0.6,10.35,mat="wall")
    s.brackets(((-11.0,6.85),(11.2,6.85)),10.35,n=18)   # corbel-table arcade N
    s.column(14.0,3.05,20.7,21.9,r=0.05,mat="accent")   # ornate weather vane
    s.box(13.55,14.45,3.0,3.1,21.45,21.62,mat="accent")
    s.steps(((16.8,6.7),(16.8,-0.6)),0.5,w=2.6,top=0.4,n=2)
    s.chimney(-6.0,0.0,12.8,15.2,0.8,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Raised basement+2 stories eave 10.8m/multi-hip ridge 14.6m/NE tower spire 19.5m from 1976 photos; Overture height 5.21m is mean.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
