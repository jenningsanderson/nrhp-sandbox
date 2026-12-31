#!/usr/bin/env python3
"""Francestown Meetinghouse (99000667), Route 136, Francestown.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (Photo 1, view SW).
1801/03 meetinghouse rebuilt 1837 Greek Revival, 3x4 bay, approx 48x78 ft plus
22x10 ft rear organ addition, two stories, granite foundation, white wood
clapboards, front-gable asphalt roof, brick chimney on east front slope,
temple facade: pediment, Ionic pilasters/entablature with dentils, three
entrances with 8-panel doors, transoms and Ionic pilasters, 6/6 sash above each
door, semi-elliptical fan in pediment. East/west elevations mirror: four large
multi-light windows each, blind mid-portion at balcony. 1855 tower/spire in
three parts: square clapboard base with 1912 clock, dentiled cornice, square
belfry with round-arch openings/pilasters/keystones/balustrade, octagonal
flushboard spire, sphere and weathervane.
MATCH confident: top candidate 168acdef score 55.2, dist 1.9 m, area 437.7 m2,
Overture name 'Old Meeting House', class church; stepped outline = main block
16.3x25.7 m (u -8.9..7.39, v -18.65..7.06 at 8.7 deg) plus north rear addition
7.6x3.3 m matching the documented 22x10 ft organ addition, so south v=-18.65
is the pedimented front and tower rises behind it. Footprint somewhat larger
than the 48x78 ft nomination dims; rooted in footprint per program rule.
Anchor = footprint ring vertex-mean, never NRHP point. No generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000667"; NAME="Francestown Meetinghouse"; GERS="168acdef-7681-4a0c-bd5c-156b625ce089"
ANG=8.7; EAVE=7.6; TOTAL=25.1
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.23, 0.23, 0.24, 1]; ACCENT=[0.13, 0.18, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-71.81224251111111, 42.98757324444445)
FOOTPRINTS=[
 {'gersId': '168acdef-7681-4a0c-bd5c-156b625ce089', 'version': 2, 'outline': [[-71.8123147, 42.9876285], [-71.8123636, 42.9876231], [-71.8123157, 42.9873943], [-71.8121181, 42.9874165], [-71.8121318, 42.9874821], [-71.8121663, 42.9876464], [-71.8122226, 42.9876401], [-71.8122287, 42.9876693], [-71.8123211, 42.9876589], [-71.8123147, 42.9876285]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000d8a3cbf6fcf351c07c0c569c6a7e45407e9de5c3fdf351c017a3096f6a7e4540c061fdfafcf351c0df60b9ef627e454057ff31bef9f351c0f183f3a9637e4540aa42a8f7f9f351c055713ed0657e4540745a5c88faf351c08e017e326b7e45409d048074fbf351c0eddba4fd6a7e4540d9d7158efbf351c0b16197f26b7e45407396a311fdf351c03a8d599b6b7e4540d8a3cbf6fcf351c07c0c569c6a7e4540",-71.81224251111111,42.98757324444445)
T,_th=uv_transform(ANG)

# Main block u -8.9..7.39 (centre -0.75), front (south) v=-18.65, rear v=7.06;
# rear organ addition u -4.89..2.71, v 7.06..10.33. Tower centre u=-0.75, v=-15.5.
F=((7.39,-18.65),(-8.9,-18.65)); Bk=((-8.9,7.06),(7.39,7.06))
Lf=((-8.9,-18.65),(-8.9,7.06)); Rt=((7.39,7.06),(7.39,-18.65))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing: two-story main block, front-gable roof, rear addition, tower/spire
    for a,b in ((-8.9,-6.18),(-6.18,-3.45),(-3.45,-0.75),(-0.75,1.95),(1.95,4.68),(4.68,7.39)):  # panelled front/rear
        s.seg((b,-18.65),(a,-18.65),0,7.6); s.seg((a,7.06),(b,7.06),0,7.6)
    for a,b in ((-18.65,-15.4),(-15.4,-12.15),(-12.15,-8.9),(-8.9,-5.65),(-5.65,-2.4),(-2.4,0.85),(0.85,4.1),(4.1,7.06)):  # side panels
        s.seg((7.39,b),(7.39,a),0,7.6); s.seg((-8.9,a),(-8.9,b),0,7.6)
    s.roof_gable(-8.9,7.39,-18.65,7.06,7.6,11.4,axis="v",over=0.35)
    s.walls(-4.89,2.71,7.06,10.33,0,4.2)
    s.roof_shed_v(-4.89,2.71,7.06,10.33,4.8,4.05,over=0.25)
    for a,b in ((-3.05,-0.75),(-0.75,1.55)):           # tower base / clock stage panels
        s.seg((b,-17.8),(a,-17.8),6.8,13.2); s.seg((a,-13.2),(b,-13.2),6.8,13.2)
    for a,b in ((-17.8,-15.5),(-15.5,-13.2)):
        s.seg((1.55,b),(1.55,a),6.8,13.2); s.seg((-3.05,a),(-3.05,b),6.8,13.2)
    s.walls(-2.75,1.25,-17.5,-13.5,13.55,16.6)        # belfry stage
    s.cone(-0.75,-15.5,2.45,16.9,24.2,seg=8)          # octagonal spire
    # Openings: three front doors, sash above, pediment fan
    for u in (-6.18,-0.75,4.68):
        t=(7.39-u)/16.29
        s.win(F,t,1.15,0.25,3.0,'door')
        s.win(F,t,1.15,3.08,3.5)
        s.win(F,t,1.1,4.6,6.6)
    s.win(F,0.5,2.3,8.5,9.65,'disc')                  # semi-elliptical pediment fan
    # Four large windows on each mirrored side elevation
    for v in (-14.5,-8.0,-1.5,4.5):
        s.win(Lf,(v+18.65)/25.71,1.35,1.6,6.4)
        s.win(Rt,(7.06-v)/25.71,1.35,1.6,6.4)
    # Rear: two addition windows, attic window in rear gable
    s.win(((-4.89,10.33),(2.71,10.33)),0.3,1.0,1.5,3.4)
    s.win(((-4.89,10.33),(2.71,10.33)),0.7,1.0,1.5,3.4)
    s.win(Bk,0.5,1.0,8.4,10.0)
    # Clock faces (south, west, east) and belfry round arches on all faces
    s.win(((1.55,-17.8),(-3.05,-17.8)),0.5,1.35,11.1,12.45,'disc')
    s.win(((-3.05,-17.8),(-3.05,-13.2)),0.5,1.35,11.1,12.45,'disc')
    s.win(((1.55,-13.2),(1.55,-17.8)),0.5,1.35,11.1,12.45,'disc')
    s.win(((1.25,-17.5),(-2.75,-17.5)),0.5,1.45,14.0,16.25,'arch')
    s.win(((-2.75,-13.5),(1.25,-13.5)),0.5,1.45,14.0,16.25,'arch')
    s.win(((-2.75,-17.5),(-2.75,-13.5)),0.5,1.45,14.0,16.25,'arch')
    s.win(((1.25,-13.5),(1.25,-17.5)),0.5,1.45,14.0,16.25,'arch')
    # Refinement: granite foundation, entablature, Ionic pilasters, shutters
    s.band(-8.9,7.39,-18.65,7.06,0,0.7,mat='accent',off=0.07)
    s.box(-9.0,7.49,-18.85,-18.55,7.0,7.65,mat='trim')   # facade entablature
    for u in (-8.5,-3.45,1.95,7.0):
        s.box(u-0.28,u+0.28,-18.82,-18.58,0.3,7.05,mat='trim')
        s.box(u-0.42,u+0.42,-18.86,-18.56,6.55,7.05,mat='trim')  # Ionic capital block
    for u in (-6.18,-0.75,4.68):                          # door surrounds + steps
        s.box(u-0.85,u-0.62,-18.8,-18.6,0.25,3.55,mat='trim')
        s.box(u+0.62,u+0.85,-18.8,-18.6,0.25,3.55,mat='trim')
        s.box(u-0.9,u+0.9,-18.8,-18.6,3.5,3.72,mat='trim')
        s.steps(F,(7.39-u)/16.29,w=1.9,top=0.3,n=2)
        for du in (-0.85,0.85):                            # dark shutters, upper sash
            s.box(u+du-0.24,u+du+0.24,-18.76,-18.62,4.6,6.6,mat='accent')
    for v in (-14.5,-8.0,-1.5,4.5):                       # blind balcony band + shutters
        s.box(-9.02,-8.86,v-0.75,v+0.75,3.75,4.25,mat='trim')
        s.box(7.35,7.51,v-0.75,v+0.75,3.75,4.25,mat='trim')
        for dv in (-1.0,1.0):
            s.box(-9.0,-8.88,v+dv-0.24,v+dv+0.24,1.6,6.4,mat='accent')
            s.box(7.37,7.49,v+dv-0.24,v+dv+0.24,1.6,6.4,mat='accent')
    # Tower cornices, cornerboards, belfry balustrade, sphere + weathervane
    s.box(-3.3,1.8,-18.05,-12.95,13.2,13.55,mat='trim')
    s.box(-3.05,1.55,-17.8,-13.2,16.6,16.92,mat='trim')
    s.rail(((-2.35,-17.56),(0.85,-17.56)),14.0,14.75,n=9)
    s.cyl(-0.75,-15.5,0.3,24.15,24.65,mat='accent',seg=10)
    s.box(-0.82,-0.68,-15.57,-15.43,24.6,25.1,mat='accent')
    s.box(-1.45,-0.05,-15.54,-15.46,24.92,25.06,mat='accent')
    s.chimney(3.8,-12.5,9.2,12.3,w=0.85,mat='accent')     # brick, east front slope
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m, ridge 11.4m, spire/vane total 25.1m from two-story form and Photo 1 proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
