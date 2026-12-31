#!/usr/bin/env python3
"""Superintendent's Home at Columbia Training School (95000787), 1730 MS 44, Columbia.
Evidence: 1918 Craftsman superintendent's home (Xavier Kramer), large 2-story white stuccoed masonry, gable roof broad overhanging eaves boxed cornice, 2 brick chimneys (north gable end + ridge near south gable); full-length 3-bay arcaded shed-roofed front gallery west on large square piers, end piers project above roofline; facade symmetric group of four 6/6 windows each side of central half-glass door + sidelights, repeated 2nd floor with single window+sidelights over door; south 1-story flat-roof wing, north 1-story arcaded porte-cochere, east 1-story gable kitchen wing NE. Text+Photos PDF read/viewed.
MATCH: e1c0d523 score 90.0 point-in-footprint; outline 20.3x16.6 m includes gallery + east wing, modeled inside it.
Frame: u width 16.6m at 90deg, v depth 15.5m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95000787"; NAME="Superintendent's Home at Columbia Training School"; GERS="e1c0d523-bbb1-4782-8272-40fb82b6020e"
ANG=90; EAVE=7.0; TOTAL=10.0; W=16.6; D=13.0
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.44, 0.38, 0.34, 1]; ACCENT=[0.34, 0.3, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-89.8006709,31.265765)
FOOTPRINTS=[
 {'gersId': 'e1c0d523-bbb1-4782-8272-40fb82b6020e', 'version': 4, 'outline': [[-89.800594, 31.265792], [-89.80064, 31.265791], [-89.800641, 31.265838], [-89.800807, 31.265837], [-89.800805, 31.265688], [-89.800643, 31.265689], [-89.800643, 31.265742], [-89.800594, 31.265743], [-89.800594, 31.265792]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000edd79dee3c7356c0d789cbf10a443f40a5f78daf3d7356c0369204e10a443f408db5bfb33d7356c0b7088cf50d443f401bda006c407356c01711c5e40d443f404a5e9d63407356c08df0f62004443f405d3123bc3d7356c02de8bd3104443f405d3123bc3d7356c0732cefaa07443f40edd79dee3c7356c01424b6bb07443f40edd79dee3c7356c0d789cbf10a443f40",-89.8006709,31.265765)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (west gallery front at +v, u north)
    s.walls(-W2,W2,-5.0,5.0,0,EAVE)  # main block; total depth incl. gallery/wing ~16.5 m
    s.roof_gable(-W2,W2,-5.0,5.0,EAVE,TOTAL,axis='u',over=0.85)  # broad eaves
    s.walls(-W2-3.6,-W2,-2,4.5,0,3.6)  # south flat-roof wing
    s.box(-W2-3.6,-W2,-2,4.5,3.6,3.95,mat='roof')
    for u in (W2+0.4,W2+3.8):  # north arcaded porte-cochere
        for v in (-0.6,4.6): s.box(u-0.4,u+0.4,v-0.4,v+0.4,0,3.4,mat='wall')
    s.box(W2,W2+4.2,-1,5,3.4,3.75,mat='roof')
    s.win(((W2+4.2,-1),(W2+4.2,5)),0.5,4.2,0.4,3.2,'arch')
    s.walls(W2-4.5,W2,-8.6,-5.0,0,3.8)  # east kitchen wing NE
    s.roof_gable(W2-4.5,W2,-8.6,-5.0,3.8,5.8,axis='v',over=0.35)
    # Openings/features
    FW=((-W2,5.0),(W2,5.0))
    for t in (0.1,0.19,0.28,0.37,0.63,0.72,0.81,0.9):  # four 6/6 each side, both floors
        s.win(FW,t,0.95,1.1,3.3); s.win(FW,t,0.95,4.4,6.6)
    s.win(FW,0.5,1.7,0.1,3.3,'door'); s.win(FW,0.5,1.15,4.4,6.6)
    for t in (0.43,0.57): s.win(FW,t,0.55,1.1,3.3)  # sidelights
    for seg in (((-W2,-5.0),(-W2,5.0)),((W2,5.0),(W2,-5.0))):
        for t in (0.3,0.55,0.8):
            s.win(seg,t,1.0,1.2,3.3); s.win(seg,t,1.0,4.5,6.6)
    for t in (0.2,0.4,0.6,0.8): s.win(((W2,-5.0),(-W2,-5.0)),t,1.0,4.5,6.6)
    # Features/materials (stage-5)
    for u in (-W2,-W2/3,W2/3,W2):  # large square gallery piers
        s.box(u-0.55,u+0.55,6.45,7.55,0,4.35,mat='wall')
    s.box(-W2-0.6,-W2+0.6,6.4,7.6,4.35,5.35,mat='wall')  # end piers above roofline
    s.box(W2-0.6,W2+0.6,6.4,7.6,4.35,5.35,mat='wall')
    s.box(-W2,W2,6.9,7.6,3.55,4.35,mat='wall')  # arcade spandrel band
    s.roof_shed_v(-W2-0.4,W2+0.4,4.8,7.95,4.95,4.35)
    for u in (-W2/1.5,0,W2/1.5):  # 3-bay arcading
        s.win(((u-2.2,7.58),(u+2.2,7.58)),0.5,3.6,0.5,3.85,'arch')
    s.band(-W2,W2,-5.0,5.0,6.68,7.0,mat='trim')  # boxed cornice
    s.chimney(W2-0.4,0,8.6,11.0,0.95,mat='roof'); s.chimney(-W2+2.2,0,9.2,11.2,0.95,mat='roof')  # brick
    s.steps(((-W2,7.6),(W2,7.6)),0.5,w=2.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.0m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
