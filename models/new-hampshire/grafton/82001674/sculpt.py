#!/usr/bin/env python3
"""Burt--Cheney Farm (82001674), US 302, Bethlehem.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
c.1817 1.5-story Cape 5x4 bays, gable roof simple molded cornice brief returns, massive central chimney 4x4ft at roof, 6/6 sash panelled front door, 1-story shed projections gable ends, rear dormer, large c.1845 gable wing NE corner; outbuildings dairy 12x20ft, building4, garage 15x40ft saltbox, soap house, stone wall along US302. Photo: white cape 5-bay front center door paired shuttered windows, big central chimney, stone wall, shed/wing right.
MATCH: Chosen top 8976cbcb score 34.8 polygon-overlap 1.00 dist 35.2m; elongated 25.7m outline = main cape + NE wing + end sheds. Rejected 330fdcc6 (114m2 NW) as outbuilding (dairy/garage scale). Outbuildings not modelled. identity_held: farm complex, no name/address convergence beyond polygon.
Frame: u at 0deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="82001674"; NAME='Burt--Cheney Farm'; GERS="8976cbcb-a149-4824-9c13-8466ce1bec72"
ANG=0; EAVE=2.9; TOTAL=6.9
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.17, 0.17, 0.17, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7568640,44.2924533)
FOOTPRINTS=[
 {'gersId': '8976cbcb-a149-4824-9c13-8466ce1bec72', 'version': 4, 'outline': [[-71.7570061, 44.292428], [-71.7570058, 44.2924021], [-71.7567177, 44.2924037], [-71.7566833, 44.2924548], [-71.756804, 44.2924963], [-71.7568514, 44.2924961], [-71.7568774, 44.2924573], [-71.756966, 44.2924878], [-71.7570061, 44.292428]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d797b6c972f051c0a437dc476e254640787874c872f051c00f64986e6d2546407a7313106ef051c05d5d047c6d2546407bbbca7f6df051c074c7ac286f254640d95e0b7a6ff051c0bb59cd8470254640a3bbda4070f051c091da1f83702546403705e8ad70f051c0fd7ca53d6f254640c68b852172f051c050bd7f3d70254640d797b6c972f051c0a437dc476e254640",-71.7568640,44.2924533)
T,_th=uv_transform(ANG)
F=((-8.0,-5.5),(4.0,-5.5)); Bk=((4.0,0.5),(-8.0,0.5))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.0,4.0,-5.5,0.5,0.0,2.9)
    s.roof_gable(-8.0,4.0,-5.5,0.5,2.9,5.7,axis='u',over=0.35)
    s.walls(4.0,11.5,-4.2,2.2,0.0,2.7)  # stage5: wing subordinate to Cape (was taller/larger)
    s.roof_gable(4.0,11.5,-4.2,2.2,2.7,5.0,axis='u',over=0.3)
    # Stage 5: stone wall along road front + dairy outbuilding (12x20 ft)
    # detached schematic; garage/soap house still unmodelled, noted in README
    for u0 in (-11.0,-6.0,-3.4,1.0,6.0):
        s.box(u0,u0+4.6,-7.7,-7.25,0.0,0.85,mat='accent')
        s.box(u0,u0+4.6,-7.78,-7.17,0.85,1.0,mat='trim')
    s.walls(-10.5,-4.4,5.0,8.7,0.0,2.6)
    s.roof_gable(-10.5,-4.4,5.0,8.7,2.6,4.6,axis='u',over=0.3)
    s.win(((-10.5,5.0),(-4.4,5.0)),0.5,1.0,0.05,2.1,'door')
    for tt in (0.18,0.82): s.win(((-10.5,5.0),(-4.4,5.0)),tt,0.8,1.0,2.1)
    s.walls(-11.2,-8.0,-5.2,-0.5,0.0,2.2)
    s.roof_shed_u(-11.2,-8.0,-5.2,-0.5,2.0,2.9,over=0.25)
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,0.92,0.85,2.45)
    s.win(F,0.5,1.05,0.05,2.35,'door')
    for t in (0.2,0.45,0.7,0.9): s.win(Bk,t,0.9,0.85,2.45)
    for u in (5.8,7.9,10.0):
        s.win(((4.0,-4.2),(11.5,-4.2)),(u-4.0)/7.5,0.9,0.85,2.35)
    s.win(((11.5,-4.2),(11.5,2.2)),0.5,0.9,0.85,2.35)
    s.win(((11.5,-4.2),(11.5,2.2)),0.5,0.8,3.1,4.2)  # wing gable window
    s.win(((-11.2,-5.2),(-8.0,-5.2)),0.5,0.85,0.8,2.0)
    s.chimney(-2.0,-2.5,4.6,6.7,w=1.15,mat='accent')
    s.chimney(8.5,-1.0,4.2,5.9,w=0.75,mat='accent')  # stage5: wing chimney below Cape chimney
    s.dormer(-4.5,-0.4,'N',3.5,w=1.25,h=1.25,depth=1.5)
    s.band(-8.0,4.0,-5.5,0.5,2.65,2.9,mat='trim',off=0.07)
    s.steps(F,0.5,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 6.9m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
