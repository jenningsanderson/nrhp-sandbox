#!/usr/bin/env python3
"""Blankinship Motor Company Building (01001190), 120 E. Cypress St., Warren.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. 1940 simplified Art Moderne auto sales/service building by H. Ray Burks, SW corner Cypress/Myrtle. North two-storey buff-brick showroom: double-leaf entry flanked by full-length stationary windows and single doors, second-storey groups of 4-beside-4 metal casements between concrete bands, full-length cantilevered pressed-tin canopy, concrete coping/parapet, flat roof. South red-brick repair shop with brick pilasters, barrel-vault roof behind stepped parapet, east five bays with three large multi-pane windows and two garage doors, south central drive flanked by windows with 6-beside-6 casements above; 1960s flat-roof west addition, light blonde brick, ten multi-pane windows on west alley elevation. Nomination photo of north showroom viewed in Text PDF.
MATCH: point-in-footprint, margin 74.5 over 2312.5 m2 neighbour east across Myrtle; 28.8x35.4 m rectangle = showroom north + repair shop south + west addition in one OSM footprint. Identity high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="01001190"; NAME="Blankinship Motor Company Building"; GERS="36c61c43-5685-46b6-b0be-6baa8a9217f8"
ANG=0; EAVE=7.5; TOTAL=7.9
WALL=[0.72, 0.6, 0.42, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-92.06450455,33.61414100)
FOOTPRINTS=[
 {'gersId': '36c61c43-5685-46b6-b0be-6baa8a9217f8', 'version': 2, 'outline': [[-92.064661, 33.6139823], [-92.0643508, 33.6139805], [-92.0643481, 33.6142997], [-92.0646583, 33.6143015], [-92.064661, 33.6139823]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e814e467230457c05469d5f896ce40402c5ed1521e0457c0dcf0bbe996ce4040d3437e471e0457c0a7b8605fa1ce40408ffa905c230457c01f317a6ea1ce4040e814e467230457c05469d5f896ce4040",-92.06450455,33.61414100)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - north showroom block + south repair shop
    s.walls(-14.4,14.4,5,17.6,0,7.5)
    s.box(-14.4,14.4,5,17.6,7.5,7.9,mat='roof')
    s.walls(-14.4,14.4,-17.6,5,0,4.4)
    s.roof_gable(-14.4,14.4,-17.6,5,4.4,5.9,axis='v',over=0.15)
    # Stage 2: openings
    N=seg(-14.4,17.6,14.4,17.6); E=seg(14.4,17.6,14.4,-17.6); S=seg(14.4,-17.6,-14.4,-17.6); W=seg(-14.4,-17.6,-14.4,17.6)
    s.win(N,0.5,1.8,0.2,3.0,'door')
    for t in (0.08,0.22,0.36,0.64,0.78,0.92): s.win(N,t,2.2,0.5,3.1)
    for t in (0.18,0.5,0.82): s.win(N,t,4.6,4.6,6.2)
    for t in (0.62,0.74,0.86): s.win(E,t,2.4,1.0,3.4)
    s.win(E,0.55,3.2,0.1,3.4,'door'); s.win(E,0.94,3.2,0.1,3.4,'door'); s.win(E,0.50,1.0,0.2,2.6,'door')
    s.win(S,0.5,3.6,0.1,3.4,'door')
    for t in (0.18,0.82): s.win(S,t,2.6,1.0,3.2)
    for t in (0.44,0.56): s.win(S,t,1.6,4.0,5.0)
    for i in range(10): s.win(W,0.06+i*0.055,1.5,1.2,3.2)
    # Stage 3: canopy, concrete bands, pilasters, parapet coping
    s.box(-14.2,14.2,17.6,18.9,3.35,3.55,mat='trim')
    s.band(-14.4,14.4,5,17.6,4.25,4.55,mat='trim',off=0.08)
    s.band(-14.4,14.4,5,17.6,6.45,6.8,mat='trim',off=0.08)
    s.band(-14.4,14.4,-17.6,5,4.25,4.55,mat='wall',off=0.1)
    for u in (-14.2,-7,0,7,14.2): s.box(u-0.35,u+0.35,-17.6,5,0,4.6,mat='wall')
    s.box(-14.6,14.6,17.4,17.85,7.75,7.95,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 7.9m inferred from nomination form, storeys and photo proportion; Overture height None not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
