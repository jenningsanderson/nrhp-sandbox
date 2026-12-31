#!/usr/bin/env python3
"""Sullivan, Gen. John, House (72000089), 23 New Market Rd., Durham.
Evidence read/viewed: NPS nomination Section 7 + photos. Adams-Sullivan House 1729-41, wood two-story L-shaped frame, central chimney, gable roof, graduated clapboarding, front portion 38x28 ft, rear ell 26x13 ft at SW corner, center door with restored porch, two-story sun porch added at rear NW corner. 1968 NPS photo viewed: white clapboard, 5-bay front, center door with sidelights/transom and balcony porch above with balustrade + urn finials, dark shutters, steep roof. Text+Photos PDFs both digitized.
MATCH: Top candidate score 85.5, dist 1.2 m, name-sim 0.67 'John Sullivan House', area 279.3 m2, OSM+ML; L-shaped footprint (NW block 13.1x11.3 + SE block 10x13.7) larger than nomination plan - modelled rooted in footprint, main block taken as NW 5-bay block, SE block as ell; size/orientation flagged identity_held for judge. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -10.4 deg from east (footprint axes, see build dimensions).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000089"; NAME="Sullivan, Gen. John, House"; GERS="a87d8973-2e72-46ba-b288-6bb89bbee396"
ANG=-10.4; EAVE=6.2; TOTAL=10.2
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-70.91689615,43.1306094125)
FOOTPRINTS=[
 {'gersId': 'a87d8973-2e72-46ba-b288-6bb89bbee396', 'version': 2, 'outline': [[-70.9168662, 43.1307054], [-70.9170201, 43.1307261], [-70.9170454, 43.1306256], [-70.9168863, 43.1306042], [-70.9169125, 43.1305004], [-70.9167913, 43.1304841], [-70.9167605, 43.1306062], [-70.9168869, 43.1306233], [-70.9168662, 43.1307054]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b3f391efadba51c08e345df4ba90454094d11275b0ba51c0e71d02a2bb904540a07c30dfb0ba51c09c02f456b8904540a129e043aeba51c031dc6fa3b7904540ca32c4b1aeba51c0b60eb33cb490454078b06ab5acba51c0f112f7b3b3904540ef703b34acba51c0d2d336b4b79045405f686446aeba51c03dcca843b8904540b3f391efadba51c08e345df4ba904540",-70.91689615,43.1306094125)
T,_th=uv_transform(ANG)

def build():
    # Stage 5 (judge HELD): main block shrunk to nomination 38x28 ft
    # (11.6x8.5 m) and rear ell to documented 26x13 ft (7.9x4.0 m) inside
    # the oversize L footprint; shutters offset to flank (not cover) the
    # sash; documented two-storey rear sun porch added.
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.0,0.6,-0.4,8.1,0,6.2)  # main block, 5-bay front at v=-0.4
    s.roof_gable(-11.0,0.6,-0.4,8.1,6.2,9.0,axis='u',over=0.35)
    s.walls(0.6,4.6,-8.3,-0.4,0,5.2)  # ell block, 4.0 wide x 7.9 long
    s.roof_gable(0.6,4.6,-8.3,-0.4,5.2,7.4,axis='v',over=0.3)
    s.chimney(-5.2,3.85,5.0,10.2,1.4)  # central chimney
    # two-storey sun porch at rear (v=8.1) west end: glazed both floors
    s.walls(-11.0,-7.4,8.1,10.0,0,5.4)
    s.roof_shed_v(-11.0,-7.4,8.1,10.0,5.9,5.3,over=0.25)
    for t in (0.2,0.5,0.8):
        s.win(((-11.0,10.0),(-7.4,10.0)),t,0.95,0.9,2.7); s.win(((-11.0,10.0),(-7.4,10.0)),t,0.95,3.5,5.1)
    F=((0.6,-0.4),(-11.0,-0.4))
    for i in range(5):
        t=(i+0.5)/5
        if i==2: s.win(F,t,1.3,0.3,2.9,'door')
        else: s.win(F,t,1.0,1.2,3.2)
        s.win(F,t,1.0,4.0,5.8)
    W=((-11.0,8.1),(-11.0,-0.4))
    for i in range(3):
        for y in (1.2,4.0): s.win(W,(i+0.5)/3,1.0,y,y+1.8)
    # ell openings: regular 3 bays on long side, 2 on end, one door
    EE=((4.6,-0.4),(4.6,-8.3)); ES=((4.6,-8.3),(0.6,-8.3))
    for i in range(3):
        for y in (1.0,3.4): s.win(EE,(i+0.5)/3,0.9,y,y+1.6)
    for i in range(2):
        for y in (1.0,3.4): s.win(ES,(i+0.5)/2,0.9,y,y+1.6)
    s.win(EE,0.5,1.1,0.2,2.6,'door')
    s.box(-7.0,-3.4,-1.6,-0.4,3.3,3.6,mat='trim')  # balcony porch over center door
    s.column(-6.7,-1.4,0,3.3,0.11); s.column(-3.7,-1.4,0,3.3,0.11)
    s.rail(((-7.0,-1.6),(-3.4,-1.6)),3.6,4.4,n=9)  # balcony balustrade
    s.steps(F,0.5,w=2.0,top=0.5,n=3)
    # dark shutters flanking each front window (centres u=-0.56,-2.88,
    # -5.2,-7.52,-9.84; window w=1.0, shutter 0.45 wide at u+/-0.75)
    for u in (-0.56,-2.88,-7.52,-9.84):
        for du in (-0.75,0.75):
            s.box(u+du-0.22,u+du+0.22,-0.55,-0.4,1.2,3.2,mat='accent')
            s.box(u+du-0.22,u+du+0.22,-0.55,-0.4,4.0,5.8,mat='accent')
    for du in (-0.75,0.75):  # upper centre window shutters only (door below)
        s.box(-5.2+du-0.22,-5.2+du+0.22,-0.55,-0.4,4.0,5.8,mat='accent')
    s.band(-11.0,0.6,-0.4,8.1,0,0.5,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Stage 5: nomination-size main 11.6x8.5 m eave 6.2/ridge 9.0, ell 7.9x4.0 m eave 5.2/ridge 7.4; total 10.2 central chimney.",photo_credit="NRHP nomination photos (Text PDF embedded / Photos PDF)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
