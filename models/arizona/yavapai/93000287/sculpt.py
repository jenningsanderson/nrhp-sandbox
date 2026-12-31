#!/usr/bin/env python3
"""Mulvenon Building (93000287), 230 W. Gurley St., Prescott.
Evidence: 1901 Mulvenon Building: 2-story brick two-part commercial block, 50x60 ft, flat roof with parapet, symmetrical street front around prominent central arch entrance, large storefronts, upper central single + paired double-hung windows each side, dentil brick banding, stepped parapet, striped canvas awnings. Photo p.1 viewed: dark brick, striped awnings, central arch.
MATCH: nearest 31.8, 8.2m, 836m2 merged L footprint; documented 50x60ft building modelled as west sub-block inside outline with front on north wall, not bbox. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000287"; NAME='Mulvenon Building'; GERS="36e729ff-da5b-4022-9aa4-43f73ab2fc75"
ANG=0; EAVE=7.5; TOTAL=8.4
WALL=[0.42, 0.22, 0.18, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-112.47185908333334,34.54222206666667)
FOOTPRINTS=[{'gersId': '36e729ff-da5b-4022-9aa4-43f73ab2fc75', 'version': 2, 'outline': [[-112.4718573, 34.5423193], [-112.4720413, 34.5423211], [-112.4720449, 34.5420741], [-112.471678, 34.5420705], [-112.4716751, 34.5422728], [-112.4718579, 34.5422746], [-112.4718573, 34.5423193]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003ff8f5e8321e5cc0acbe04b86a4541402077b6ec351e5cc023371ec76a45414097efcffb351e5cc01bc121af62454140880fecf82f1e5cc02dd0ee90624541409a35c2ec2f1e5cc053c1f23169454140fe367aeb321e5cc0ca390c41694541403ff8f5e8321e5cc0acbe04b86a454140",-112.47185908333334,34.54222206666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-16.8,-1.6,-7.5,10.8,0,EAVE); s.box(-16.8,-1.6,-7.5,10.8,EAVE,EAVE+0.16,mat='roof')
    s.walls(-16.8,-1.6,-7.5,10.8,EAVE,TOTAL,mat='wall')
    F=((-16.8,10.8),(-1.6,10.8)); W=((-16.8,10.8),(-16.8,-7.5)); Bk=((-1.6,-7.5),(-16.8,-7.5))
    s.win(F,0.5,1.9,0.1,3.6,'arch'); s.win(F,0.5,1.35,0.1,2.8,'door')
    for t in (0.16,0.84): s.win(F,t,4.6,0.55,3.25)
    for t in (0.14,0.24,0.76,0.86): s.win(F,t,0.95,4.55,6.75)
    s.win(F,0.5,0.95,4.55,6.75)
    for t in (0.25,0.5,0.75): s.win(W,t,0.9,4.55,6.75); s.win(Bk,t,0.9,1.1,3.0); s.win(Bk,t,0.9,4.55,6.75)
    for u0,u1 in ((-16.8,-11),(-11,-5),(-5,-1.6)): s.box(u0,u1,10.45,10.85,TOTAL,TOTAL+0.45,mat='wall')
    s.box(-16.8,-1.6,10.55,10.95,3.75,4.15,mat='trim'); s.box(-16.8,-1.6,10.55,10.95,7.0,7.5,mat='trim')
    # striped awnings (pale canvas slabs) over storefronts and upper windows, attached to front wall
    for u0,u1 in ((-16.2,-10.6),(-7.8,-2.2)): s.box(u0,u1,10.8,12.3,3.15,3.42,mat='accent')
    for u in (-14.7,-13.2,-9.2,-5.2,-3.7): s.box(u-0.75,u+0.75,10.8,11.75,6.7,6.92,mat='accent')
    s.box(-10.6,-7.8,10.7,11.0,3.6,4.5,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 8.4m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
