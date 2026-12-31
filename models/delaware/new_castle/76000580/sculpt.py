#!/usr/bin/env python3
"""St. Mary of the Immaculate Conception Church (6th and Pine Sts., Wilmington).
Evidence: Section 7: 'brick building fronting on Pine Street... pressed brick, sparingly trimmed with limestone. Window openings have semi-circular arches; between are plain brick pilasters. Surmounting each bay between pilasters are brick dentils. There are three brick towers on the Pine Street facade. The two corner ones are set diagonally, with onion-shaped domes topped with crosses. The center square tower, now used as a belfry, has arched louvred openings, and a flat roof' (wooden belfry/third dome lost in 1966 fire - modelled as documented at listing); 'clerestory... skylights set flush in the gabled roof'; rectory attached rear, school south (school candidate 4109a019, NOT modelled); 'about 100 feet long and 60 feet wide with an arched ceiling 36 feet high'. Photo p.1 (facade from northwest) viewed: three towers, pale onion domes with crosses, large arched front window, side arched windows.
MATCH: Top candidate chosen: Overture name 'Saint Mary of the Immaculate Conception Church', point-in-footprint, score 114.2, dist 0.0 m, area 624.1 m2. Identity confident. Footprint nave 18.8x29.3 m matches 60x100 ft; west strip at rear is rectory/sacristy annex, modelled lower; school flagged, not modelled.
Frame u at 62.4 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000580"; NAME="St. Mary of the Immaculate Conception Church"; GERS="309ade27-a3d2-4b22-9b05-8c61115be69f"
ANG=62.4; EAVE=9.5; TOTAL=17.9
WALL=[0.52, 0.29, 0.23, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.15, 0.19, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-75.54408032352941, 39.73913811764706)
FOOTPRINTS=[
 {'gersId': '309ade27-a3d2-4b22-9b05-8c61115be69f', 'version': 2, 'outline': [[-75.5442009, 39.7391177], [-75.5441902, 39.7390858], [-75.5441553, 39.739092], [-75.5439568, 39.7390105], [-75.5439823, 39.7389796], [-75.5438978, 39.7389445], [-75.5437735, 39.7391289], [-75.544048, 39.7392405], [-75.5440561, 39.7392693], [-75.5441044, 39.7392621], [-75.5440896, 39.7392353], [-75.5441071, 39.7392054], [-75.5441312, 39.7392116], [-75.5441634, 39.7391652], [-75.5441433, 39.7391569], [-75.5441647, 39.739125], [-75.5442009, 39.7391177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000000bfd0230d4e252c087b2a6689bde434070f32103d4e252c010f80d5d9ade43407c5cc070d3e252c01c5e10919ade4340f59b2e30d0e252c0477364e597de43409506239bd0e252c0a1342fe296de434072d7b738cfe252c09087bebb95de43409dbb5d2fcde252c0a4839ac69bde434012ddb3aed1e252c079b0c56e9fde43401e2cadd0d1e252c0e9375d60a0de434005e7429bd2e252c00d56f723a0de434000862f5dd2e252c03dc626439fde43405f0196a6d2e252c0680355489ede4340ed2eab0bd3e252c07369577c9ede434088abb992d3e252c0b02b1cf79cde43409a756b3ed3e252c06e0e7cb19cde4340cf882d98d3e252c0f853e3a59bde43400bfd0230d4e252c087b2a6689bde4340",-75.54408032352941,39.73913811764706)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-11.9,11.5,-24.0,8.4,0,0.35,mat='trim')
    s.walls(-7.5,11.3,-23.8,5.5,0,9.5); s.roof_gable(-7.5,11.3,-23.8,5.5,9.5,14.0,axis="v",over=0.4)
    s.walls(-11.7,-7.5,-23.8,-15.6,0,6.2); s.roof_hip(-11.7,-7.5,-23.8,-15.6,6.2,7.8,inset=1.6,over=0.3)
    s.walls(-9.3,-5.7,4.6,8.2,0,12.6); s.walls(9.5,13.1,4.6,8.2,0,12.6)
    s.walls(-0.1,3.9,5.0,8.6,0,16.55); s.box(-0.35,4.15,4.8,8.8,16.55,16.85,mat='trim')
    s.cone(-7.5,6.4,2.55,12.6,15.9,mat='trim',seg=10); s.cone(11.3,6.4,2.55,12.6,15.9,mat='trim',seg=10)
    s.cyl(-7.5,6.4,1.15,15.55,16.55,mat='trim',seg=10); s.cyl(11.3,6.4,1.15,15.55,16.55,mat='trim',seg=10)

def openings(s):
    s.win(((0.4,5.5),(3.4,5.5)),0.5,1.9,5.2,9.2,"arch")
    s.win(((0.7,8.6),(3.1,8.6)),0.5,1.7,0.15,3.9,"door")
    for u in (-3.6,7.4): s.win(((u-0.95,5.5),(u+0.95,5.5)),0.5,1.25,1.2,4.2,"arch")
    for uc in (-7.5,11.3):
        s.win(((uc-0.7,8.2),(uc+0.7,8.2)),0.5,0.95,7.6,10.6,"arch"); s.win(((uc-0.7,8.2),(uc+0.7,8.2)),0.5,0.95,3.4,6.2,"arch")
    for du in (-0.95,0.95): s.win(((1.9+du-0.55,8.62),(1.9+du+0.55,8.62)),0.5,0.8,12.7,15.6,"arch")
    for v in (-20.5,-15.5,-10.5,-5.5,-0.5,3.5):
        s.win(((11.3,v-1.0),(11.3,v+1.0)),0.5,1.35,2.2,7.6,"arch")
        if v>-14: s.win(((-7.5,v+1.0),(-7.5,v-1.0)),0.5,1.35,2.2,7.6,"arch")
    for u in (-3.5,1.9,7.3): s.win(((u+0.9,-23.8),(u-0.9,-23.8)),0.5,1.25,2.4,7.2,"arch")
    for v in (-21.5,-18.0): s.win(((-11.7,v+0.8),(-11.7,v-0.8)),0.5,1.1,1.2,3.6,"arch")

def refine(s):
    s.band(-7.5,11.3,-23.8,5.5,9.05,9.5,mat='wall',off=0.14)
    s.band(-9.3,-5.7,4.6,8.2,12.25,12.6,mat='trim',off=0.1); s.band(9.5,13.1,4.6,8.2,12.25,12.6,mat='trim',off=0.1)
    # crosses on onion domes
    for uc in (-7.5,11.3):
        s.box(uc-0.09,uc+0.09,6.31,6.49,16.4,17.9,mat='trim'); s.box(uc-0.55,uc+0.55,6.33,6.47,17.15,17.33,mat='trim')
    # pilasters between side bays + flush roof skylights (clerestory)
    for v in (-18,-13,-8,-3,1.5):
        s.box(11.3,11.62,v-0.3,v+0.3,0,9.05,mat='wall'); s.box(-7.82,-7.5,v-0.3,v+0.3,0,9.05,mat='wall')
    for v in (-17,-10,-3):
        s.box(-3.4,-0.6,v-1.1,v+1.1,11.55,11.75,mat='accent'); s.box(4.4,7.2,v-1.1,v+1.1,11.55,11.75,mat='accent')
    s.steps(((0.7,8.6),(3.1,8.6)),0.5,w=2.6,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 9.5 m ridge 14.0 m (100x60 ft, 36 ft ceiling per text), centre tower flat roof 16.8 m, corner onion domes+crosses to 17.9 m from Photo p.1; Overture height 7.15 m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
