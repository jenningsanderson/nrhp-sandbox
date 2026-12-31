#!/usr/bin/env python3
"""Towner County Courthouse (85002996), Cando, Towner County, ND.
Evidence: 1898 Queen Anne courthouse, four floors incl. raised basement+attic, cut-stone flared foundation, wheat-coloured brick, asymmetrical facade, irregular plan/complex roofline.
Evidence: Three bays: narrow central entryway, massive west block, smaller east block; one-story vaults flank east/west bays; major hipped roof with converging gables; varied 1/1, 1/1-with-transom, multi-pane windows.
Evidence: Bell tower above entry lost, replaced by simple gable roof complementing large-bay gable and hipped dormer of smaller bay; chimneys reduced. Photo from south: west gabled block with five upper windows, arched entry, stone basement.
Match: Chosen ffa2e16c score90 point-in-footprint; complex outline incl. rear wing and side vaults, modelled as documented blocks.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="85002996"; NAME="Towner County Courthouse"; GERS="ffa2e16c-be0d-46e1-9b7e-2adb22bdce0f"
ANG=0; EAVE=10.0; TOTAL=13.2
WALL=[0.68, 0.52, 0.36]; ROOF=[0.42, 0.4, 0.38]; ACCENT=[0.16, 0.15, 0.14]; TEXTURE="brick"
ANCHOR=(-99.2057420952381, 48.493388599999996)
FOOTPRINTS=[
 {'gersId': 'ffa2e16c-be0d-46e1-9b7e-2adb22bdce0f', 'version': 2, 'outline': [[-99.2056029, 48.4933042], [-99.2056029, 48.493346], [-99.2054915, 48.493346], [-99.2054915, 48.4934162], [-99.2056029, 48.4934162], [-99.2056029, 48.4934571], [-99.2056585, 48.4934571], [-99.2056585, 48.4935873], [-99.2057799, 48.4935873], [-99.2057799, 48.4934571], [-99.2059274, 48.4934571], [-99.2059274, 48.493426], [-99.2059616, 48.493426], [-99.2059616, 48.4933433], [-99.2059274, 48.4933433], [-99.2059274, 48.4933042], [-99.2057651, 48.4933042], [-99.2057651, 48.4932926], [-99.205736, 48.4932926], [-99.2057068, 48.4932926], [-99.2057068, 48.4933042], [-99.2056029, 48.4933042]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000160000009edd109928cd58c05efd8e97243f48409edd109928cd58c064ce33f6253f4840c806d2c526cd58c064ce33f6253f4840c806d2c526cd58c086281543283f48409edd109928cd58c086281543283f48409edd109928cd58c0503d2d9a293f48403ee9448229cd58c0503d2d9a293f48403ee9448229cd58c0489c5fde2d3f4840252b757f2bcd58c0489c5fde2d3f4840252b757f2bcd58c0503d2d9a293f48406b161eea2dcd58c0503d2d9a293f48406b161eea2dcd58c0807f4a95283f4840d60e90792ecd58c0807f4a95283f4840d60e90792ecd58c0b1998ddf253f48406b161eea2dcd58c0b1998ddf253f48406b161eea2dcd58c05efd8e97243f48401fca61412bcd58c05efd8e97243f48401fca61412bcd58c0ed2d4036243f484008e753c72acd58c0ed2d4036243f484026a4da4c2acd58c0ed2d4036243f484026a4da4c2acd58c05efd8e97243f48409edd109928cd58c05efd8e97243f4840",-99.2057420952381,48.493388599999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing / stage-2 identity / stage-3 materials (folded final)

    s.walls(-13.7,-2.0,-9.3,7.6,0,10.0); s.roof_gable(-13.7,-2.0,-9.3,7.6,10.0,13.2,axis="v",over=0.5)
    s.walls(2.0,10.3,-9.3,7.6,0,9.0); s.roof_hip(2.0,10.3,-9.3,7.6,9.0,11.6,3.4,over=0.5)
    s.walls(-2.0,2.0,-10.6,7.6,0,9.4); s.roof_gable(-2.0,2.0,-10.6,-6.0,9.4,11.4,axis="v",over=0.45)
    s.walls(-2.8,6.2,7.6,18.0,0,8.2); s.roof_hip(-2.8,6.2,7.6,18.0,8.2,10.6,3.6,over=0.45)
    s.walls(10.3,18.5,-4.7,3.0,0,4.0); s.box(10.1,18.7,-4.9,3.2,4.0,4.35,mat="roof")
    s.walls(-16.2,-13.7,-5.0,4.1,0,4.0); s.box(-16.4,-13.5,-5.2,4.3,4.0,4.35,mat="roof")
    s.band(-13.7,10.3,-9.3,7.6,0,2.1,mat="accent",off=0.07)

    for u in (-12.0,-9.9,-7.85,-5.8,-3.7):
        s.win(((-13.7,-9.3),(-2.0,-9.3)),(u+13.7)/11.7,1.3,6.9,9.4)
        s.win(((-13.7,-9.3),(-2.0,-9.3)),(u+13.7)/11.7,1.15,3.4,5.9)
        s.win(((-13.7,-9.3),(-2.0,-9.3)),(u+13.7)/11.7,0.95,0.55,1.75)
    s.win(((-2.0,-10.6),(2.0,-10.6)),0.5,2.1,0.2,4.1,"arch")
    for u in (4.2,6.4,8.6):
        s.win(((2.0,-9.3),(10.3,-9.3)),(u-2.0)/8.3,1.2,3.6,6.1); s.win(((2.0,-9.3),(10.3,-9.3)),(u-2.0)/8.3,1.2,6.9,8.5)
    for x in (-13.7,10.3):
        for v in (-6,-2,2,6):
            for h0,h1 in ((3.5,6.0),(6.9,9.3)): s.win(((x,-9.3),(x,7.6)),(v+9.3)/16.9,1.2,h0,h1)
    for u in (-10,-6,4,8): s.win(((10.3,7.6),(-13.7,7.6)),(10.3-u)/24.0,1.2,4.0,7.5)

    s.band(-13.7,-2.0,-9.3,7.6,9.55,10.0,mat="trim",off=0.12); s.band(2.0,10.3,-9.3,7.6,8.55,9.0,mat="trim",off=0.12)
    s.box(-10.1,-5.6,-9.6,-9.25,11.05,11.95,mat="trim"); s.box(-9.7,-6.0,-9.68,-9.55,11.3,11.7,mat="accent")  # gable lettering band
    s.dormer(6.4,-7.6,"S",9.05,w=1.5,h=1.6,depth=1.9)
    s.chimney(-11.5,5.5,11.2,13.6,w=0.95,mat="wall"); s.chimney(8.8,5.5,10.2,12.2,w=0.9,mat="wall")
    s.steps(((-2.0,-10.6),(2.0,-10.6)),0.5,w=2.8,top=0.5,n=4)
    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    for u in (12.2,14.4,16.6):                              # east vault openings + cornice
        s.win(((10.3,-4.7),(18.5,-4.7)),(u-10.3)/8.2,1.1,1.2,3.3)
    s.win(((18.5,-4.7),(18.5,3.0)),0.5,1.2,0.2,3.2,"door")
    s.band(10.3,18.5,-4.7,3.0,3.65,4.0,mat="trim",off=0.1)
    for u in (-15.4,-14.4):                                 # west vault openings
        s.win(((-16.2,-5.0),(-13.7,-5.0)),(u+16.2)/2.5,0.8,1.2,3.3)
    s.win(((-16.2,-5.0),(-16.2,4.1)),0.5,1.1,1.2,3.3)
    s.band(-16.2,-13.7,-5.0,4.1,3.65,4.0,mat="trim",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'West eave 10m/gable 13.2m, east eave 9m from 4 floors+photo; Overture height 7.25m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
