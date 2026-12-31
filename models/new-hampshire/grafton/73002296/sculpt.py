#!/usr/bin/env python3
"""Felsengarten (73002296), SE of Bethlehem on Lewis Hill Rd., Bethlehem.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
1896-1900 eight-room house, Dutch-Colonial-reminiscent, entirely cedar-shingled, full native-rock basement, open porch (roof later snow-collapsed), 3 floors (2 small 3rd-floor bedrooms), picture window parlor. Photo: front+left sides facing north from south; steep shingled gambrel-like roof, shed dormer, two pale chimneys, 1-story hipped porch roof across front, round window in gable end, exposed basement windows.
MATCH: Chosen top candidate: exact name 'Felsengarten', polygon-overlap 1.00, score 55 despite 71.6m NRHP-point distance (polygon record). Outline 22x10m long block with NE notch.
Frame: u at 64deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="73002296"; NAME='Felsengarten'; GERS="4a1030e8-a5cb-41e8-b4ec-2ffadffb76be"
ANG=64; EAVE=6.2; TOTAL=10.6
WALL=[0.55, 0.47, 0.38, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="shingle"
ANCHOR=(-71.7057595,44.2552751)
FOOTPRINTS=[
 {'gersId': '4a1030e8-a5cb-41e8-b4ec-2ffadffb76be', 'version': 2, 'outline': [[-71.7057299, 44.2553219], [-71.7057829, 44.2553405], [-71.7058915, 44.2551819], [-71.7057795, 44.2551426], [-71.705657, 44.2553214], [-71.705716, 44.2553421], [-71.7057299, 44.2553219]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cc13bead2aed51c0ee395563ae204640de640a8c2bed51c0126c5cffae20464090c18a532ded51c0fc83edcca9204640fcabc77d2bed51c080684183a8204640624cfa7b29ed51c0067c235fae204640e41071732aed51c05f65c80caf204640cc13bead2aed51c0ee395563ae204640",-71.7057595,44.2552751)
T,_th=uv_transform(ANG)
F=((-13.0,-2.0),(7.0,-2.0)); Bk=((7.0,4.8),(-13.0,4.8)); Lf=((-13.0,4.8),(-13.0,-2.0)); Rt=((7.0,-2.0),(7.0,4.8))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-13.0,7.0,-2.0,4.8,0.0,6.2)
    s.roof_gable(-13.0,7.0,-2.0,4.8,6.2,9.8,axis='u',over=0.45)
    s.walls(-10.5,0.5,-5.0,-2.0,0.0,3.1)
    s.roof_hip(-10.5,0.5,-5.0,-2.0,3.1,4.6,2.2,over=0.35)
    s.band(-13.0,7.0,-2.0,4.8,0.0,0.9,mat='accent',off=0.08)
    for u in (-11.5,-8.5,-5.5,-2.5,1.5,4.5):
        s.win(F,(u+13.0)/20.0,0.95,1.15,2.75)
        s.win(F,(u+13.0)/20.0,0.95,3.9,5.6)
    s.win(((-10.5,-5.0),(0.5,-5.0)),0.5,2.6,1.1,2.7)
    s.win(Lf,0.5,0.7,4.6,5.3,'disc')
    for t in (0.3,0.65):
        s.win(Lf,t,0.9,1.2,2.8); s.win(Rt,t,0.9,1.2,2.8); s.win(Rt,t,0.9,3.9,5.6)
    for t in (0.2,0.45,0.7,0.9): s.win(Bk,t,0.9,1.2,2.8); s.win(Bk,t,0.9,3.9,5.6)
    s.win(F,0.82,1.05,0.1,2.5,'door')
    s.chimney(-6.0,1.4,7.5,10.6,w=0.85,mat='trim')
    s.chimney(2.5,1.4,7.5,10.3,w=0.8,mat='trim')
    s.dormer(-1.0,-1.1,'S',6.6,w=2.4,h=1.7,depth=1.8)
    s.dormer(-9.0,3.9,'N',6.6,w=1.6,h=1.5,depth=1.6)
    for u in (-9.0,-5.0,-1.0): s.column(u,-4.85,0.0,3.1,0.09)
    s.band(-13.0,7.0,-2.0,4.8,5.85,6.2,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 10.6m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
