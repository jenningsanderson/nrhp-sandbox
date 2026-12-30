#!/usr/bin/env python3
"""Renville County Courthouse (1936), Mohall. Evidence read/viewed: nomination
description + Photos PDF (from southwest, 1985): two-story L-shaped plan,
south-facing entrance, brick facing with Kettle River sandstone parapet, flat
concrete slab roof, Art Moderne rounded corners and low horizontal profile,
four pillars + vertical lines + covered-grille side openings at entry, frieze
carries MEMORIAL COURT HOUSE, dark brick string courses at lintel/sill/base.
Match is assumptive (score 31.5, nearest footprint 8.5 m, size/plan converge)
- identity flagged held-candidate. Anchor = footprint ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002989"; NAME="Renville County Courthouse"; GERS="8327d82f-8e2f-4a24-a80f-fc5e30ce1cb7"
ANG=0; EAVE=8.6; TOTAL=9.45
WALL=[0.5, 0.34, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.3, 0.22, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-101.50916285,48.763969949999996)
FOOTPRINTS=[
 {'gersId': '8327d82f-8e2f-4a24-a80f-fc5e30ce1cb7', 'version': 2, 'outline': [[-101.5089096, 48.763977], [-101.5090323, 48.763977], [-101.5090323, 48.7640164], [-101.5090773, 48.7640164], [-101.5090773, 48.7639991], [-101.5091074, 48.7639991], [-101.5091074, 48.763977], [-101.509385, 48.763977], [-101.509385, 48.7640084], [-101.5094655, 48.7640084], [-101.5094655, 48.7638418], [-101.5089096, 48.7638418], [-101.5089096, 48.763977]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b52792f9916059c0b6f292ffc9614840e44636fc936059c0b6f292ffc9614840e44636fc936059c0c8cd154acb614840b4a8f4b8946059c0c8cd154acb614840b4a8f4b8946059c03356f6b8ca614840b4493437956059c03356f6b8ca614840b4493437956059c0b6f292ffc9614840ab048bc3996059c0b6f292ffc9614840ab048bc3996059c045eff906cb6148402e3c2f159b6059c045eff906cb6148402e3c2f159b6059c0ad286f91c5614840b52792f9916059c0ad286f91c5614840b52792f9916059c0b6f292ffc9614840",-101.50916285,48.763969949999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1 massing: L-plan main block + north extensions, flat roof/parapet
    s.walls(-22.2,18.6,-14.2,0.8,0,8.6)
    s.walls(-22.2,-16.3,0.8,4.3,0,8.6)
    s.walls(4.1,9.6,0.8,3.2,0,8.6)
    s.walls(6.3,9.6,3.2,5.1,0,8.6)
    s.box(-22.2,18.6,-14.2,0.8,8.55,8.85,mat="roof")
    s.band(-22.2,18.6,-14.2,0.8,8.6,9.45,mat="trim",off=0.12)   # sandstone parapet
    for cx,cy in ((-21.8,-13.8),(18.2,-13.8)):              # rounded front corners
        s.cyl(cx,cy,0.85,0,8.6,mat="wall",seg=14)
    # identity: south entrance, four pillars, vertical fins, window rhythm
    s.box(-3.4,3.4,-14.55,-14.2,0,7.4,mat="accent")         # recessed entry shadow
    s.win(((18.6,-14.2),(-22.2,-14.2)),(18.6-0)/40.8,2.3,0.15,3.6,"door")
    for xx in (-3.0,-1.0,1.0,3.0):
        s.column(xx,-15.05,0,8.6,0.34)
    for xx in (-4.3,4.3):
        s.box(xx-0.22,xx+0.22,-14.75,-14.2,0,8.6,mat="trim")  # vertical fins
    for xx in (-19.5,-16.5,-13.5,-10.5,-7.5,7.5,10.5,13.5,16.5):
        for h0,h1 in ((1.5,3.9),(5.0,7.4)):
            s.win(((18.6,-14.2),(-22.2,-14.2)),(18.6-xx)/40.8,1.45,h0,h1)
    for yy in (-11.5,-8.5,-5.5,-2.5):
        for h0,h1 in ((1.5,3.9),(5.0,7.4)):
            s.win(((-22.2,0.8),(-22.2,-14.2)),(0.8-yy)/15.0,1.0,h0,h1)
            s.win(((18.6,-14.2),(18.6,0.8)),(yy+14.2)/15.0,1.0,h0,h1)
    for xx in (-19,-13,-7,-1,13,17):
        for h0,h1 in ((1.5,3.9),(5.0,7.4)):
            s.win(((-22.2,0.8),(18.6,0.8)),(xx+22.2)/40.8,1.3,h0,h1)
    # materials/refinement: dark string courses, frieze name board, base
    for z in (1.15,4.35,7.75):
        s.band(-22.2,18.6,-14.2,0.8,z,z+0.3,mat="accent",off=0.08)
    s.band(-22.2,18.6,-14.2,0.8,0,0.85,mat="accent",off=0.09)
    s.box(-4.6,4.6,-14.62,-14.2,7.7,8.55,mat="trim")        # MEMORIAL COURT HOUSE frieze
    s.steps(((18.6,-14.2),(-22.2,-14.2)),18.6/40.8,w=4.2,top=0.35,n=2)
    s.chimney(-17.5,-1.5,8.85,10.7,w=1.25)
    for xx in (-19.5,-13.5,-7.5,7.5,13.5):                  # checker/diamond accents
        s.box(xx-0.3,xx+0.3,-14.38,-14.2,4.45,5.05,mat="trim")

    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    for xx in (-18.0,-15.0,-12.0,-9.0,-6.0,6.0,9.0,12.0,15.0):  # intermediate south bays
        for h0,h1 in ((1.5,3.9),(5.0,7.4)):
            s.win(((18.6,-14.2),(-22.2,-14.2)),(18.6-xx)/40.8,1.15,h0,h1)
    # north L-wing: roof caps, parapets and regular openings (not blank boxes)
    s.box(-22.2,-16.3,0.8,4.3,8.55,8.85,mat="roof"); s.band(-22.2,-16.3,0.8,4.3,8.6,9.45,mat="trim",off=0.12)
    s.box(4.1,9.6,0.8,5.1,8.55,8.85,mat="roof"); s.band(4.1,9.6,0.8,5.1,8.6,9.45,mat="trim",off=0.12)
    for xx in (-20.8,-19.25,-17.7):
        for h0,h1 in ((1.5,3.9),(5.0,7.4)):
            s.win(((-22.2,4.3),(-16.3,4.3)),(xx+22.2)/5.9,1.05,h0,h1)
    for xx in (5.6,7.4,9.0):
        for h0,h1 in ((1.5,3.9),(5.0,7.4)):
            s.win(((4.1,5.1),(9.6,5.1)),(xx-4.1)/5.5,1.0,h0,h1)
    for yy in (1.8,3.4):
        for h0,h1 in ((1.5,3.9),(5.0,7.4)):
            s.win(((-22.2,4.3),(-22.2,0.8)),(4.3-yy)/3.5,0.95,h0,h1)
            s.win(((9.6,0.8),(9.6,5.1)),(yy-0.8)/4.3,0.95,h0,h1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/parapet 9.45m from 1985 photo proportions (2 stories); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
