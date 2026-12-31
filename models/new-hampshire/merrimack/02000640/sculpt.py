#!/usr/bin/env python3
"""Hall, Charles S., House (02000640), 1740 Dover Rd., Epsom.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
c.1890 Second Empire/Queen Anne: square-plan one-story main block with mansard roof (patterned shingle lower slope, asphalt upper hip, dentils, two flat-roof dormers on each of three sides, interior brick stove chimneys east/west upper slopes), bay windows front+east, east entry with stickwork porch connecting square gazebo porch NE corner (pyramidal roof), one-story north ell metal gable + east stickwork porch, rear west kitchen ell + summer kitchen, 1.5-level carriage barn west end gable-front two sections, hip cross wing west, ventilator with hip roof/finial, imbricated shingle gable. Clapboard, granite foundation, 2/2 sash. Photo viewed (south: barn left, ells centre, mansard main right).
MATCH: Confident: top 4da9c1ce score90 point-in-footprint dist0, 349.2m2 merged connected assemblage (main+ells+barn) 31.8m long; modelled subdivided within footprint. Shed 19bed016 north rejected as noncontributing shed.
Anchor = footprint ring vertex-mean (-71.3462386,43.2256468), never NRHP point [-71.34619511199998, 43.22562501900006].
Frame: u at -15.3deg, dimensions explicit in build(). No procedural generator."""
import math, sys
from pathlib import Path
REF="02000640"; NAME="Hall, Charles S., House"; GERS="4da9c1ce-4cf4-4fdc-aff4-5027d274a555"
ANG=-15.3; EAVE=3.6; TOTAL=7.6
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.5, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.3462386,43.2256468)
FOOTPRINTS=[
 {'gersId': '4da9c1ce-4cf4-4fdc-aff4-5027d274a555', 'version': 2, 'outline': [[-71.3464066, 43.2256933], [-71.3464478, 43.2257016], [-71.3464758, 43.2256274], [-71.3461278, 43.2255577], [-71.3461097, 43.2256057], [-71.3460799, 43.2255997], [-71.3460687, 43.2256293], [-71.346145, 43.2256446], [-71.3461323, 43.2256782], [-71.3463926, 43.2257304], [-71.3464066, 43.2256933]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000968796862bd651c092369f84e39c45405bb164332cd651c0d3533fcae39c4540bf76d5a82cd651c06f0ad05be19c4540224f37f526d651c0356e2013df9c454004954ca926d651c046a5c7a5e09c454064134f2c26d651c063be7273e09c4540d52a55fd25d651c07b42c06be19c454022ab5b3d27d651c06fc218ece19c4540b625170827d651c0c735f405e39c4540e424de4b2bd651c044dbd6bbe49c4540968796862bd651c092369f84e39c4540",-71.3462386,43.2256468)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # uv: u east along Dover Rd frontage, v north; south front v=-7.1
    s.walls(2.0,11.3,-7.1,1.8,0,3.6)  # main block east
    s.roof_hip(2.0,11.3,-7.1,1.8,3.6,6.1,2.7,over=0.35,mat='accent')  # patterned-shingle mansard lower slope (distinct material)
    s.roof_hip(2.0,11.3,-7.1,1.8,6.05,7.6,4.4,over=0.05)  # mansard upper hip
    s.walls(11.3,13.8,-1.6,1.8,0,3.2)  # east bay
    s.roof_hip(11.3,13.8,-1.6,1.8,3.2,4.2,1.2,over=0.2)
    s.walls(-9.0,2.0,-5.2,5.6,0,3.1)  # kitchen/summer ells + north ell centre
    s.roof_gable(-9.0,2.0,-5.2,5.6,3.1,5.2,axis='u',over=0.3)
    s.walls(-18.0,-9.0,-7.1,5.6,0,4.4)  # carriage barn west, gable-front south
    s.roof_gable(-18.0,-9.0,-7.1,5.6,4.4,7.8,axis='v',over=0.3)
    s.walls(-18.0,-14.5,-7.1,-2.0,0,3.4)  # barn hip cross wing SW
    s.roof_hip(-18.0,-14.5,-7.1,-2.0,3.4,5.0,1.6,over=0.25)
    s.walls(7.4,11.3,1.8,5.6,0,3.0)  # north ell east portion
    s.roof_gable(7.4,11.3,1.8,5.6,3.0,4.8,axis='u',over=0.25)
    # Stage-5: documented front (south) bay window, projecting, glazed 3 sides
    s.walls(5.4,8.6,-8.05,-7.1,0,3.1); s.roof_hip(5.4,8.6,-8.05,-7.1,3.1,3.85,0.45,over=0.18)
    # Stage-5: NE square gazebo porch (open, pyramidal roof) + east stickwork link
    s.box(11.2,14.0,1.7,4.7,0,0.35,mat='trim')  # gazebo deck
    for gu,gv in ((11.45,1.95),(13.75,1.95),(13.75,4.45),(11.45,4.45),(12.6,4.45),(13.75,3.2)):
        s.column(gu,gv,0.35,3.15,0.09)
    s.box(11.15,14.05,1.65,4.75,3.15,3.35,mat='trim')  # gazebo entablature/stickwork band
    s.pyramid(12.6,3.2,1.55,1.65,3.35,5.15)  # pyramidal gazebo roof
    s.rail(((11.45,4.45),(13.75,4.45)),0.35,1.15,n=7); s.rail(((13.75,1.95),(13.75,4.45)),0.35,1.15,n=7)
    for gv in (-0.6,0.6,1.7): s.column(13.95,gv,0.2,3.0,0.08)  # east stickwork porch posts
    s.box(11.2,14.1,-1.7,1.9,3.0,3.18,mat='roof')  # east porch roof to gazebo

    F=((2.0,-7.1),(11.3,-7.1))
    for t in (0.18,0.42,0.66,0.88): s.win(F,t,0.85,1.0,2.7)
    s.win(((11.3,-7.1),(11.3,1.8)),0.82,1.05,0.1,2.6,'door')  # east entry (approx, bay/porch zone)
    for t in (0.25,0.55,0.85): s.win(((13.8,-1.6),(13.8,1.8)),t,0.8,1.0,2.6)
    for t in (0.2,0.45,0.7,0.9): s.win(((-9.0,-5.2),(2.0,-5.2)),t,0.8,1.0,2.5)
    BF=((-18.0,-7.1),(-9.0,-7.1))
    s.win(BF,0.62,2.6,0.1,3.2,'door')  # carriage opening
    s.win(BF,0.62,0.85,5.2,6.6); s.win(BF,0.25,0.8,1.4,2.6)
    for t in (0.25,0.5,0.75): s.win(((-18.0,5.6),(-18.0,-7.1)),t,0.65,1.6,2.5)
    for t in (0.25,0.6): s.dormer(2.0+9.3*t,-6.4,'S',4.1,w=1.0,h=1.3,depth=1.2)
    for uu in (4.6,8.6): s.dormer(uu,1.25,'N',4.1,w=1.0,h=1.3,depth=1.1)  # two north dormers (3rd side)
    for vv in (-5.2,-3.2): s.dormer(11.75,vv,'E',4.1,w=1.0,h=1.3,depth=1.0)  # two east dormers on main slope
    for t in (0.25,0.5,0.75): s.win(((5.4,-8.05),(8.6,-8.05)),t,0.75,0.95,2.65)  # front bay glazing
    s.win(((5.4,-7.1),(5.4,-8.05)),0.5,0.6,0.95,2.65); s.win(((8.6,-8.05),(8.6,-7.1)),0.5,0.6,0.95,2.65)

    s.chimney(4.2,-2.6,6.2,8.2,w=0.75,mat='accent'); s.chimney(9.2,-2.6,6.2,8.2,w=0.75,mat='accent')
    s.box(-14.1,-12.9,-1.3,-0.1,7.7,8.6,mat='trim'); s.pyramid(-13.5,-0.7,0.85,0.85,8.6,9.5)  # barn ventilator
    s.band(2.0,11.3,-7.1,1.8,3.35,3.65,mat='trim',off=0.1)  # dentil eave band
    s.band(-18.0,-9.0,-7.1,5.6,0,0.55,mat='trim',off=0.04)  # barn granite foundation
    # Stage-5 regression check: invented south stickwork porch removed; south
    # windows kept regular, front bay is the documented south feature.
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 3.6m/mansard total 7.6m, barn ridge 7.8m, from one-story mansard + 1.5-level barn form and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
