#!/usr/bin/env python3
"""Logan County Courthouse (1921/1924/1937), Napoleon. Evidence read/viewed:
nomination description + Photos PDF (from southwest, 1984): nearly symmetrical
west front in three bays (1921 block, copied front on 1924 addition, 1937
courtyard infill bay slightly projecting), hipped roof over whole building
(1978, parapet removed), Federal Revival porticoed entrances with sidelights,
keystones, corner quoins, limestone floor-division trim, 12-over-1 and 4-over-4
sash with transoms, small shed-roofed 8x14 ft jail entrance on south side near
southeast corner. Anchor = footprint ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002986"; NAME="Logan County Courthouse"; GERS="926d1fa9-3324-42a1-a5c1-2df80fb0ec12"
ANG=0; EAVE=9.2; TOTAL=10.55
WALL=[0.34, 0.19, 0.15, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.28, 0.2, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-99.7687881,46.503324649999996)
FOOTPRINTS=[
 {'gersId': '926d1fa9-3324-42a1-a5c1-2df80fb0ec12', 'version': 3, 'outline': [[-99.7686571, 46.503423], [-99.7689177, 46.5034238], [-99.7689191, 46.5032263], [-99.7686585, 46.5032255], [-99.7686571, 46.503423]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a5958cad31f158c0f086342a7040474032b495f235f158c09783ea307040474044f174f835f158c0597e2ab869404740b7d26bb331f158c0b28174b169404740a5958cad31f158c0f086342a70404740",-99.7687881,46.503324649999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1 massing: composite rectangle, hipped roof over whole (1978)
    s.walls(-10.0,10.0,-11.0,11.0,0,9.2)
    s.walls(-10.5,-10.0,-3.7,3.7,0,9.2)                     # 1937 centre infill bay
    s.roof_hip(-10.0,10.0,-11.0,11.0,9.2,10.55,inset=4.2,over=0.55)  # stage-5 shallow 1978 hip
    # identity: two porticoed west entrances flanking centre bay
    for cy in (-7.35,7.35):
        s.win(((-10.0,11.0),(-10.0,-11.0)),(11.0-cy)/22.0,1.35,1.0,3.9,"door")
        for dy in (-1.25,1.25):
            s.win(((-10.0,11.0),(-10.0,-11.0)),(11.0-(cy+dy))/22.0,0.5,1.3,3.9)
        s.roof_gable(-11.5,-9.9,cy-1.9,cy+1.9,4.55,5.6,axis="u",over=0.12,gable="trim")
        s.column(-11.25,cy-1.55,1.0,4.55,0.17); s.column(-11.25,cy+1.55,1.0,4.55,0.17)
        s.steps(((-10.0,11.0),(-10.0,-11.0)),(11.0-cy)/22.0,w=2.6,top=1.0,n=4)
        for dy in (-1.5,1.5):
            s.win(((-10.0,11.0),(-10.0,-11.0)),(11.0-(cy+dy))/22.0,1.15,5.9,8.4)
            s.win(((-10.0,11.0),(-10.0,-11.0)),(11.0-(cy+dy))/22.0,1.15,1.9,4.4)
    for dy in (-1.9,0,1.9):                                  # centre triple windows
        s.win(((-10.5,3.7),(-10.5,-3.7)),(3.7-dy)/7.4,1.15,5.9,8.4)
        s.win(((-10.5,3.7),(-10.5,-3.7)),(3.7-dy)/7.4,1.15,1.9,4.4)
    for xx in (-8.4,-6.0,-3.6,-1.2,1.2,3.6,6.0,8.4):
        for h0,h1 in ((1.9,4.4),(5.9,8.4)):
            s.win(((10.0,-11.0),(-10.0,-11.0)),(10.0-xx)/20.0,1.1,h0,h1)
            s.win(((-10.0,11.0),(10.0,11.0)),(xx+10.0)/20.0,1.1,h0,h1)
    for yy in (-9.2,-6.9,-4.6,-2.3,0,2.3,4.6,6.9,9.2):
        for h0,h1 in ((1.9,4.4),(5.9,8.4)):
            s.win(((10.0,-11.0),(10.0,11.0)),(yy+11.0)/22.0,1.1,h0,h1)
    s.walls(7.4,9.6,-12.3,-11.0,0,3.3)                      # jail entrance, SE south
    s.roof_shed_v(7.4,9.6,-12.3,-11.0,3.05,3.75,over=0.15)
    s.win(((9.6,-12.3),(7.4,-12.3)),0.5,1.0,0.2,2.5,"door")
    # materials/refinement: limestone floor band + cornice, quoins, basement
    s.band(-10.0,10.0,-11.0,11.0,0,1.15,mat="accent",off=0.09)
    s.band(-10.0,10.0,-11.0,11.0,5.25,5.55,mat="trim",off=0.11)
    s.band(-10.0,10.0,-11.0,11.0,8.65,9.2,mat="trim",off=0.15)
    for cx,cy in ((-10.0,-11.0),(-10.0,11.0),(10.0,-11.0),(10.0,11.0)):
        for k in range(6):
            s.box(cx-0.23,cx+0.23,cy-0.23,cy+0.23,1.4+k*1.3,1.92+k*1.3,mat="trim")
    for yy in (-8.5,-5.0,5.0,8.5):
        s.win(((-10.0,11.0),(-10.0,-11.0)),(11.0-yy)/22.0,0.95,0.25,0.95)
    s.chimney(6.5,6.0,9.9,11.5,w=0.95)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/ridge 10.55m (stage-5 shallow hip) from 1984 photo proportions (2 stories + basement); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
