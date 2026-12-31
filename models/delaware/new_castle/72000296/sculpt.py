#!/usr/bin/env python3
"""Walker's Mill and Walker's Bank (N of Wilmington on E bank of Brandywine Creek at Rising Sun Lane Bridge, Wilmington).
Evidence: NPS Text Sec.7 + Photos viewed (mill south/west and north/west elevations; Walker's Bank separate, NOT modelled). Walker's Mill: large rectangular whitewash-stone building, two-and-a-half stories, T-shape, main masonry approx. 100 by 225 feet, handsome tower on south end (lower stone with pent eave, upper brick with bullseye windows in each side, cupola with curved arched head, railing, hipped roof and weathervane), half-lunettes flanking tower in south gable, wide lunette in north gable (originally three windows per floor), west/river elevation long series of equally spaced rectangular windows, large brick archway for race, numerous sheds on east side, stuccoed white c.1859. Walker's Bank (44x75 ft stone workers' housing) is a separate footprint east, flagged not modelled. MATCH: Top candidate chosen: name 'Walker's Mill', score 104.8, point-in-footprint, dist 0.0 m, area 1118.7 m2. Main mill u-16.9..-2.1, v-19.8..34.9 (14.8 x 54.7 m); east block u-2..14.3, v-18..8.8 is the east sheds (T-shape, total width 31.2 m approx. text 100 ft), modelled lower. Walker's Bank candidate e7d1628d (110.7 m, 277 m2) not modelled. Anchor unverified.
Frame u at 32.8 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="72000296"; NAME="Walker's Mill and Walker's Bank"; GERS="8cb16613-3f9b-4410-b22c-bdcf8c583633"
ANG=32.8; EAVE=8.6; TOTAL=17.5
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.36, 0.23, 0.18, 1]; TEXTURE="stone"  # accent = dark brick of upper tower
ANCHOR=(-75.5783761, 39.770684010000004)
FOOTPRINTS=[
 {'gersId': '8cb16613-3f9b-4410-b22c-bdcf8c583633', 'version': 2, 'outline': [[-75.5786125, 39.7709331], [-75.5787627, 39.7708671], [-75.5784167, 39.7704507], [-75.5782796, 39.770533], [-75.5783603, 39.7706321], [-75.5782718, 39.7706774], [-75.578194, 39.7705785], [-75.5781213, 39.7706175], [-75.5782879, 39.7708114], [-75.5784542, 39.7707393], [-75.5786125, 39.7709331]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000a323b9fc07e552c0b3f391efade243404229b5720ae552c0fb07ecc5abe24340757d7ac704e552c014d7e7209ee243406a7c708802e552c090be49d3a0e243408173ebda03e552c0b85f9912a4e24340bd4cb96702e552c016629a8ea5e24340942f682101e552c01840f850a2e24340bf277bf0ffe452c0d61c2098a3e243400b8b40ab02e552c02631adf2a9e24340f7cec36405e552c0f89edb95a7e24340a323b9fc07e552c0b3f391efade24340",-75.5783761,39.770684010000004)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-17.1,-1.9,-20.0,35.1,0,0.4,mat='trim'); s.box(-2.3,14.5,-18.2,9.0,0,0.4,mat='trim')
    s.walls(-16.9,-2.1,-19.8,34.9,0,8.6)  # main whitewashed stone mill, river face u=-16.9
    s.roof_gable(-16.9,-2.1,-19.8,34.9,8.6,12.6,axis="v",over=0.4)
    s.walls(-2.1,14.3,-18.0,8.8,0,4.8)  # east sheds (T-shape), whitewashed walls, lower
    s.roof_shed_u(-2.1,14.3,-18.0,8.8,6.2,4.8,over=0.3)
    # Stage-5: slender tower (was 5.4x5.8 m full-height block) rising from
    # the south roof/gable: stone lower, narrower dark-brick upper stage.
    s.walls(-11.6,-7.4,-20.2,-16.0,0,10.6)  # south tower, stone lower
    s.walls(-11.2,-7.8,-19.8,-16.4,10.6,14.4,mat='accent')  # brick upper tower
    s.box(-11.55,-7.45,-20.15,-16.05,14.4,14.68,mat='trim')  # cupola platform
    s.box(-10.55,-8.45,-19.15,-17.05,14.68,16.0,mat='accent')  # recessed bell core
    for u,v in ((-11.3,-19.9),(-7.7,-19.9),(-11.3,-16.3),(-7.7,-16.3),(-9.5,-19.9),(-9.5,-16.3)):
        s.column(u,v,14.68,16.0,0.11)  # open cupola posts
    s.box(-11.6,-7.4,-20.2,-16.0,16.0,16.28,mat='trim')  # cupola entablature
    s.pyramid(-9.5,-18.1,2.35,2.35,16.28,17.35)  # hipped cupola roof, overhanging
    s.cyl(-9.5,-18.1,0.06,17.35,17.5,mat='trim',seg=8)  # weathervane post
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    ts=[0.06+0.08*i for i in range(12)]
    W(((-16.9,-19.8),(-16.9,34.9)),ts,1.15,1.2,3.6)  # west river elevation, long series
    W(((-16.9,-19.8),(-16.9,34.9)),ts,1.15,5.0,7.6)
    W(((-2.1,34.9),(-2.1,8.8)),[0.25,0.55,0.85],1.1,1.2,3.6)
    W(((-2.1,34.9),(-2.1,8.8)),[0.25,0.55,0.85],1.1,5.0,7.6)
    W(((-16.9,34.9),(-2.1,34.9)),[0.22,0.5,0.78],1.2,1.2,3.6)  # north gable, three per floor
    W(((-16.9,34.9),(-2.1,34.9)),[0.22,0.5,0.78],1.2,5.0,7.6)
    W(((-16.9,34.9),(-2.1,34.9)),[0.5],2.6,8.9,10.9,"arch")  # wide north lunette
    W(((-2.1,-19.8),(-16.9,-19.8)),[0.18,0.82],1.5,8.9,10.4,"arch")  # half-lunettes flanking tower
    for seg in (((-11.2,-19.8),(-7.8,-19.8)),((-7.8,-19.8),(-7.8,-16.4)),
                ((-7.8,-16.4),(-11.2,-16.4)),((-11.2,-16.4),(-11.2,-19.8))):
        s.win(seg,0.5,1.25,11.7,13.7,"disc",mat='trim')  # bullseye each side, brick tower
    for seg in (((-10.55,-19.15),(-8.45,-19.15)),((-8.45,-19.15),(-8.45,-17.05)),
                ((-8.45,-17.05),(-10.55,-17.05)),((-10.55,-17.05),(-10.55,-19.15))):
        s.win(seg,0.5,1.05,14.85,15.9,"arch",mat='trim')  # curved arched cupola heads
    W(((-16.9,-19.8),(-16.9,34.9)),[0.022],2.2,0.1,3.4,"arch")  # race archway, clear of first river bay
    W(((14.3,-18.0),(14.3,8.8)),[0.2,0.5,0.8],1.6,0.4,3.2)
    W(((14.3,8.8),(-2.1,8.8)),[0.3,0.7],1.4,0.4,3.0)
def refine(s):
    s.band(-11.6,-7.4,-20.2,-16.0,10.25,10.6,mat='roof',off=0.3)  # tower pent eave
    s.band(-16.9,-2.1,-19.8,34.9,8.3,8.6,mat='trim',off=0.1)
    s.rail(((-11.45,-20.05),(-7.55,-20.05)),14.68,15.3,n=9)  # cupola railing
    s.rail(((-7.55,-16.15),(-11.45,-16.15)),14.68,15.3,n=9)
    s.rail(((-7.55,-20.05),(-7.55,-16.15)),14.68,15.3,n=9)
    s.rail(((-11.45,-16.15),(-11.45,-20.05)),14.68,15.3,n=9)
    s.chimney(-9.5,30.0,10.0,13.6,w=0.9)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Mill eave 8.6 m, ridge 12.6 m, tower to 15.2 m, cupola top 17.5 m (2.5 stories + tower, Photos; Overture height 5.60 m too low, not used). East sheds 4.8-6.2 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
