#!/usr/bin/env python3
"""Walker, R., Barn (Near corner of Skyline and Foxcroft Drs., Newark).
Evidence: Text Sec.7 + Photo 1 (from south) viewed. 'circa 1835 tri-level, or double decker, frame structure on a stuccoed stone foundation with original straw shed and bridge house... gable roof with late nineteenth century louvered cupola... sided with wood shingles over vertical board... stable side faces northeast... two level shed-roofed addition on southeast gable end, gable-roofed two level wing on northwest side of northeast elevation... three equal bays, center bay entrance, raised driveway through hay shed... curved fieldstone retaining walls contain entrance ramp to bridge house.' Photo 1: dark shingle siding/roof, pyramidal cupola, arched bridge opening, SE shed addition.
MATCH: Top candidate chosen: score 60.1, dist 1.1 m, area 613.9 m2, Overture name 'R. Walker Barn', class barn. Identity confident; footprint is large/merged with additions and straw shed.
Frame u at 15.9 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Uncertainties: Exact split of merged footprint into main/straw shed/additions inferred from text+Photo 1; NE stable elevation unseen, openings inferred."""
import math, sys
from pathlib import Path
REF="86003082"; NAME="Walker, R., Barn"; GERS="92beef45-b6c6-46e7-a377-28d4c5b0b2ef"
ANG=15.9; EAVE=8.0; TOTAL=16.5
WALL=[0.4, 0.31, 0.24, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.15, 0.13, 0.11, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.69633321428572, 39.737702399999996)
FOOTPRINTS=[
 {'gersId': '92beef45-b6c6-46e7-a377-28d4c5b0b2ef', 'version': 2, 'outline': [[-75.6961549, 39.7378534], [-75.6965009, 39.7377771], [-75.6964866, 39.7377229], [-75.6965465, 39.7377091], [-75.6965251, 39.7376451], [-75.6964661, 39.7376534], [-75.6964249, 39.7375599], [-75.6962783, 39.7375874], [-75.6962971, 39.7376451], [-75.6962184, 39.7376631], [-75.6962461, 39.7377214], [-75.6961871, 39.7377359], [-75.6962032, 39.737773], [-75.6961298, 39.7377868], [-75.6961549, 39.7378534]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000cf1c48cd8dec52c0071feffa71de43409dc8827893ec52c06e1ee27a6fde43408b46883c93ec52c0518138b46dde43402b69c53794ec52c0153b75406dde4340f65503de93ec52c0ff4696276bde434073918ce692ec52c04064366d6bde4340af67be3992ec52c0a7abe05c68de434087dadbd28fec52c08978904369de43402d33b62190ec52c0ff4696276bde4340e7b79ed78eec52c0a5fb94be6bde4340ec5dcd4b8fec52c09847a3a76dde43406a9956548eec52c0e5ca45216ede4340b7d7dd978eec52c0976f7d586fde4340583101648dec52c0d3b540cc6fde4340cf1c48cd8dec52c0071feffa71de4340",-75.69633321428572,39.737702399999996)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-12,13,0.15,12.1,0,1.6,mat='trim')  # foundation, inset so bridge arch stays proud
    s.walls(-11.5,13.0,0.0,11.9,0,8.0,sides="NEW")  # main tri-level barn
    for a,b in ((-11.5,-9.5),(-9.5,-5.5),(-5.5,-1.0),(-1.0,3.5),(3.5,8.3),(8.3,13.0)):
        s.seg((b,0.0),(a,0.0),0,8.0)  # south wall in bays, arch bay legible
    s.roof_gable(-11.5,13.0,0.0,11.9,8.0,12.0,axis="u",over=0.4)
    s.walls(13.0,19.3,4.2,11.9,0,5.0)  # SE addition, footprint depth (was over-deep)
    s.roof_shed_u(13.0,19.3,4.2,11.9,7.2,5.0,over=0.3)
    s.walls(-17.5,-11.5,-2.0,5.8,0,6.2)  # NW gable wing
    s.roof_gable(-17.5,-11.5,-2.0,5.8,6.2,8.6,axis="u",over=0.35)
    # Stage 5: straw shed shrunk to the footprint's stepped east part and
    # lowered, so it no longer hides the bridge arch or dwarfs the main barn;
    # the tri-level main volume now reads as one unified barn.
    s.walls(-1.0,8.3,-6.9,0.0,0,3.6)  # shrunk south straw shed
    s.roof_shed_v(-1.0,8.3,-6.9,0.0,3.0,4.8,over=0.3)
def openings(s):
    s.win(((-1.8,11.9),(1.8,11.9)),0.5,3.4,3.2,6.8,"door")  # NE center-bay double doors
    for u in (-8,8):
        s.win(((u-0.55,11.9),(u+0.55,11.9)),0.5,1.0,0.2,2.5,"door")
        s.win(((u-0.45,11.9),(u+0.45,11.9)),0.5,0.85,4.2,6.0)
    s.win(((-9.5,0.0),(-5.5,0.0)),0.5,3.6,0.15,3.8,"arch")  # bridge arch, Photo 1
    for u in (-8,-3,2,7):  # regular upper-level windows, south main wall
        s.win(((u+0.45,0.0),(u-0.45,0.0)),0.5,0.85,5.8,7.4)
    s.win(((-3.55,0.0),(-2.45,0.0)),0.5,1.0,0.2,2.5,"door")  # stable door beside arch
    for u in (1,4,7):  # regular windows in the shrunk straw shed front
        s.win(((u+0.5,-6.9),(u-0.5,-6.9)),0.5,0.95,0.9,2.7)
    s.win(((15.5,4.2),(16.5,4.2)),0.5,0.95,1.0,2.8)  # SE addition, tied to main levels
    s.win(((-15.0,-2.0),(-14.0,-2.0)),0.5,0.95,1.0,2.8)  # NW wing window
    s.win(((19.3,4.5),(19.3,7.5)),0.5,2.6,0.2,3.4,"door")
    s.win(((-17.5,2.6),(-17.5,0.8)),0.5,1.6,6.6,8.0)  # wing loft
    s.win(((13.0,5.0),(13.0,6.8)),0.5,1.6,8.6,10.6)  # gable loft vent
def refine(s):
    s.box(-1.3,1.3,4.6,7.2,11.2,13.8,mat='wall')  # louvered cupola
    for v in (4.55,7.25): s.win(((-0.8,v),(0.8,v)),0.5,1.4,12.0,13.4)
    s.cone(0,5.9,2.15,13.8,16.5,mat='roof',seg=4)  # pyramidal cupola roof
    # Retaining walls FLANK the ramp/arch opening instead of crossing it.
    s.box(-12.5,-9.8,-2.4,-0.1,0,1.7,mat='trim')
    s.box(-5.2,-3.4,-2.4,-0.1,0,1.7,mat='trim')
    # Level bands unify the tri-level main barn and its additions.
    s.band(-11.5,13.0,0.0,11.9,5.35,5.57,mat='accent',off=0.07)
    s.seg((-5.2,0.0),(13.0,0.0),2.65,2.87,mat='accent',off=0.07)  # lower level line, clear of arch
    s.seg((-11.5,0.0),(-9.8,0.0),2.65,2.87,mat='accent',off=0.07)
    s.band(-11.5,13.0,0.0,11.9,7.7,8.05,mat='accent',off=0.08)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 8.0/ridge 12.0 m, cupola to 16.5 m from Photo 1 proportions (tri-level); Overture height 6.38 m below ridge, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
