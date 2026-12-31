#!/usr/bin/env python3
"""Bartley--Tweed Farm (Foxden Rd. E of Polly Drummond Rd., Newark).
Evidence: Text Sec.7 + Photos 1 (house front),3 (barn/silo across road, not modelled) viewed. Farm: house + barn + carriage house/granary; matched building is house. 'original section 18x18 ft two story one-room-plan stone... attached east circa 1825 two story brick... stone facade brick veneer, gable roof so shallow it appears flat, two-bay facade, two-over-two first / six-over-six second... brick wing nearly twice as wide and significantly taller, symmetrical three-bay center door facade, two-over-two sash, eight-panel door three-light transom, interior end chimney at either end of ridgeline.' Photo 1: pedimented portico, shed porch across stone wing.
MATCH: Top candidate chosen: score 55.9, dist 9.1 m, area 299.1 m2, Overture name 'Bartley-Tweed Farm', class house. Second same-name candidate (87.4 m2, 34.6 m) read as carriage house/granary, rejected by size/class. Identity confident for house; footprint merged with rear/west additions.
Frame u at 4.6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Stage 5: rear/west invented volumes removed, stone wing at documented 18x18 ft; merged footprint extent beyond the documented house is not modelled."""
import math, sys
from pathlib import Path
REF="86003084"; NAME="Bartley--Tweed Farm"; GERS="189da21b-462f-4d6b-ba07-3d989e94af41"
ANG=4.6; EAVE=7.2; TOTAL=10.8
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.15, 0.17, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-75.7159864, 39.7204694875)
FOOTPRINTS=[
 {'gersId': '189da21b-462f-4d6b-ba07-3d989e94af41', 'version': 1, 'outline': [[-75.7158159, 39.7204127], [-75.7158317, 39.7205631], [-75.7159627, 39.720555], [-75.7159555, 39.7204872], [-75.7161283, 39.7204765], [-75.7161233, 39.7204285], [-75.7160387, 39.7204338], [-75.7160351, 39.7203991], [-75.7158159, 39.7204127]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000003c1d7eedcfed52c0c00fbd7b36dc43402a3cc32fd0ed52c0299a62693bdc4340fa693755d2ed52c011fc6f253bdc43400c790437d2ed52c0e397b0ec38dc43405d0fcb0bd5ed52c0ad84ee9238dc4340d559d2f6d4ed52c09c4d470037dc4340e7cafb93d3ed52c06df7bc2c37dc43407052e284d3ed52c0af48a70936dc43403c1d7eedcfed52c0c00fbd7b36dc4340",-75.7159864,39.7204694875)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(2.8,14.0,-7.4,1.7,0,7.2,sides="NEW")
    for a,b in ((2.8,5.0),(5.0,8.4),(8.4,11.8),(11.8,14.0)):
        s.seg((b,-7.4),(a,-7.4),0,7.2)  # brick front in bays
    s.roof_gable(2.8,14.0,-7.4,1.7,7.2,10.0,axis="u",over=0.35)  # brick wing
    # Stage 5: invented rear-north and west-arm volumes removed; stone wing
    # cut to its documented 18x18 ft (5.49x5.49 m), pale trim vs brick wing.
    s.walls(-2.69,2.8,-7.4,-1.91,0,6.0,mat='trim',sides="NEW")
    for a,b in ((-2.69,0.05),(0.05,2.8)):
        s.seg((b,-7.4),(a,-7.4),0,6.0,mat='trim')  # stone front in bays
    s.roof_gable(-2.69,2.8,-7.4,-1.91,6.0,7.4,axis="u",over=0.3)  # stone wing, shallow roof
def openings(s):
    for u in (5.0,11.8):  # brick front outer bays
        s.win(((u-0.5,-7.4),(u+0.5,-7.4)),0.5,0.95,1.0,3.3); s.win(((u-0.5,-7.4),(u+0.5,-7.4)),0.5,0.95,4.4,6.5)
    s.win(((7.9,-7.4),(8.9,-7.4)),0.5,0.95,4.4,6.5)
    s.win(((7.75,-7.4),(9.05,-7.4)),0.5,1.2,0.15,3.2,"door")  # center door + transom
    for u in (-1.3,1.4):  # stone wing regular 2-bay front (18 ft wide)
        s.win(((u-0.5,-7.4),(u+0.5,-7.4)),0.5,0.95,3.9,5.6)
    s.win(((-1.8,-7.4),(-0.8,-7.4)),0.5,0.95,1.0,3.1)
    s.win(((0.85,-7.4),(1.95,-7.4)),0.5,1.05,0.15,2.9,"door")
    s.win(((14.0,-2.2),(14.0,-3.4)),0.5,1.1,4.4,6.4); s.win(((-2.69,-4.1),(-2.69,-5.2)),0.5,1.1,3.9,5.6)  # end windows
def refine(s):
    s.band(2.8,14.0,-7.4,1.7,6.9,7.2,mat='trim',off=0.08)
    # pedimented portico over brick center door
    for u in (6.9,9.9): s.column(u,-9.0,0.3,3.5,0.13)
    s.box(6.5,10.3,-9.4,-7.3,3.5,3.8,mat='trim')
    s.B.g.triangle('trim',P(s.T(6.5,-9.3),3.8),P(s.T(10.3,-9.3),3.8),P(s.T(8.4,-9.3),4.9))
    s.roof_gable(6.5,10.3,-9.4,-7.3,3.8,4.9,axis="v",over=0.15)
    # shed porch across stone wing
    for u in (-2.3,-0.7,0.9,2.4): s.column(u,-9.1,0.25,2.9,0.10)
    s.roof_shed_v(-2.9,2.9,-9.4,-7.3,2.9,3.6,over=0.2)
    s.chimney(3.5,-2.85,8.2,10.8,w=0.95); s.chimney(13.3,-2.85,8.2,10.8,w=0.95)  # end chimneys

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Brick wing eave 7.2/ridge 10.0 m, stone wing eave 6.0/shallow ridge 7.4 m, chimneys to 10.8 from Photo 1; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
