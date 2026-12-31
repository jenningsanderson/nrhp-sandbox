#!/usr/bin/env python3
"""Kimball Brothers Shoe Factory (85002776), 335 Cypress St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Four-story red brick shoe factory, U-plan three identical wings (1885 north 110x40ft 13x4 bays perpendicular Cypress, 1890 Cypress extension +16 bays with three-bay stair tower, 1900 SE wing 80x50ft 10x6 bays), regularly spaced 10/10 sash in arched masonry openings granite sills, flush brick, corbelled cornice, slightly pitched/flat tar-gravel roof, tower now same height (belfry removed), boiler room east end 1885 wing, elevator tower. Photo 1 (Cypress elevation, arched bays) viewed.
MATCH: Chosen 2614e814 v2 score17.8 dist22.2 area1686.4 U-outline matching three wings/courtyard. Rejected 2afec2d2 42.5m2 shed 38m. Assumptive flagged (score<34). Identity: assumptive identity_held: nearest footprint 22.2m (<=25m), score17.8 below 34, but U-plan 1686m2 four-story factory form at Cypress/Massabesic corner converges with nomination wings/bays; no name convergence. Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002776"; NAME='Kimball Brothers Shoe Factory'; GERS="2614e814-b66c-4115-adfc-dc5bc37b6d3c"
ANG=0.0; EAVE=14.2; TOTAL=14.8; W=43.1; D=58.7
WALL=[0.56, 0.31, 0.26, 1]; ROOF=[0.34, 0.33, 0.33, 1]; ACCENT=[0.78, 0.75, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-71.439332090,42.982223020)
FOOTPRINTS=[
 {'gersId': '2614e814-b66c-4115-adfc-dc5bc37b6d3c', 'version': 2, 'outline': [[-71.4392502, 42.9824357], [-71.439664, 42.9824358], [-71.439664, 42.9819051], [-71.4391497, 42.9819051], [-71.4391497, 42.9820538], [-71.4394623, 42.9820538], [-71.4394622, 42.9823152], [-71.4391343, 42.9823151], [-71.4391343, 42.9824053], [-71.4392502, 42.9824053], [-71.4392502, 42.9824357]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000bcf0deac1cdc51c021f6f873c07d4540a04e797423dc51c0b5b5cf74c07d4540a04e797423dc51c04723fa10af7d454016e357071bdc51c04723fa10af7d454016e357071bdc51c0cef45cf0b37d4540cc947b2620dc51c0cef45cf0b37d45400135102620dc51c08e2e2581bc7d45405243c0c61adc51c0f96e4e80bc7d45405243c0c61adc51c06375f574bf7d4540bcf0deac1cdc51c06375f574bf7d4540bcf0deac1cdc51c021f6f873c07d4540",-71.439332090,42.982223020)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-27.6,-11.2,-37.3,21.4,0,14.2)  # west/Cypress wing (1885+1890)
    s.walls(-27.6,15.5,8.0,21.4,0,14.2)  # north wing
    s.walls(-11.2,14.2,-37.3,-20.8,0,14.2)  # 1900 south-east wing; courtyard notch NE of it
    s.box(-27.9,-10.9,-37.6,21.7,14.2,14.55,mat='roof'); s.box(-27.9,15.8,7.7,21.7,14.2,14.55,mat='roof'); s.box(-11.5,14.5,-37.6,-20.5,14.2,14.55,mat='roof')  # flat roof caps per wing, courtyard open
    s.walls(14.2,15.5,8.0,18.0,0,7.0)  # boiler room east end north wing
    # Openings/features
    Wseg=((-27.6,21.4),(-27.6,-37.3)); Nseg=((-27.6,21.4),(15.5,21.4)); Sseg=((14.2,-37.3),(-27.6,-37.3)); Eseg=((14.2,-20.8),(14.2,-37.3)); Cseg=((-11.2,-20.8),(14.2,-20.8))
    for seg,n in ((Wseg,18),(Nseg,14),(Sseg,13),(Eseg,5),(Cseg,8)):
        for i in range(n):
            t=(i+0.5)/n
            for h0,h1 in ((1.2,4.0),(4.7,7.5),(8.2,11.0),(11.6,13.9)):
                s.win(seg,t,1.25,h0,h1,'arch')
    # Refinement
    s.band(-27.6,-11.2,-37.3,21.4,13.7,14.2,mat='trim',off=0.14)  # corbelled cornice
    s.band(-27.6,15.5,8.0,21.4,13.7,14.2,mat='trim',off=0.14)
    s.band(-11.2,14.2,-37.3,-20.8,13.7,14.2,mat='trim',off=0.14)
    s.box(-28.05,-27.45,-4.5,4.5,0,14.6,mat='wall')  # three-bay stair tower projection, Cypress
    for v in (-3.0,0.0,3.0):
        for h0,h1 in ((1.2,4.4),(5.0,8.2),(8.8,12.0)):
            s.win(((-28.05,-4.5),(-28.05,4.5)),(v+4.5)/9.0,1.1,h0,h1,'arch')
    s.chimney(8.0,14.5,14.2,17.0,w=1.2,mat='wall')
    s.box(11.5,14.2,-24.5,-20.8,14.2,17.2,mat='wall')  # elevator tower/penthouse SE
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.2m/total 14.8m from nomination stories/dimensions + photo proportion; Overture height 10.72456169128418 checked, not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
