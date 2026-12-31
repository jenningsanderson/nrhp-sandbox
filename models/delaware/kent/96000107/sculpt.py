#!/usr/bin/env python3
"""Woodside Methodist Episcopal Church (Main St., North Murderkill Hundred, Woodside).
Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed. 1889 Late Gothic Revival frame church 50'4 long x 30'6 wide (15.3x9.3m), gable-front (south), steep asphalt gable with cross gable each side / slight cruciform plan, octagonal apse on north gable end, square bell tower on southeast corner with gabled entrance/narthex through tower, steepled square belfry with lancet openings/trefoil tracery, four-sided steeple with gold cross finial, novelty/German siding with octagonal-butt shingles on upper front/tower, brick foundation, all windows lancet-arched with intersecting tracery (large front + cross-gable), rose window with quatrefoil above apse, pseudo-buttresses at corners/entrance. MATCH REASSIGNED: top candidate 887765b5 is a 26.6m2 shed at NRHP point and f2176220 is the neighbouring house east (Photo p.1); chosen 51a16e24 (score 31.8, dist 8.2m, 528m2) is the church merged with the later hall north/west - historic church is its southern lobe (u-7..2.8,v-18.4..0.5), exact church location 39.072032,-75.567446 at its south front; hall NOT modelled. Anchor unverified, footprintProblem merged-complex.
Frame u at 11 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000107"; NAME='Woodside Methodist Episcopal Church'; GERS="51a16e24-81a1-4375-8280-94f8b199e529"
ANG=11; EAVE=5.2; TOTAL=18.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.26, 0.25, 0.26, 1]; ACCENT=[0.3, 0.38, 0.55, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.5674939923077, 39.07220795384615)
FOOTPRINTS=[
 {'gersId': '51a16e24-81a1-4375-8280-94f8b199e529', 'version': 4, 'outline': [[-75.5676107, 39.0721846], [-75.567572, 39.0721904], [-75.5675328, 39.072033], [-75.5674216, 39.0720496], [-75.5674633, 39.0722171], [-75.5674503, 39.0722191], [-75.5674361, 39.072162], [-75.5673301, 39.0721779], [-75.5673731, 39.0723505], [-75.5674946, 39.0723323], [-75.5674896, 39.0723122], [-75.567637, 39.0722901], [-75.5676107, 39.0721846]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000000557d4bb53e452c02e2350583d8943400588821953e452c0e68af7883d89434011da177552e452c0cb9d996038894340d1c2afa250e452c04ed8d9eb3889434089cb965151e452c0225bf1683e894340bf26101b51e452c0c252b8793e894340770481df50e452c0c901bb9a3c8943405562e8224fe452c03aff1b203d894340544843d74fe452c0b4acfbc74289434006eaded451e452c0e4784f2f428943407d34e6bf51e452c0080db38641894340f9bf232a54e452c08ba94fcd408943400557d4bb53e452c02e2350583d894340",-75.5674939923077,39.07220795384615)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.5,1.5,-18.5,-2.7,0,0.35,mat='trim'); s.box(-0.5,2.9,-19.4,-14.9,0,0.35,mat='trim')  # church only; hall north/west not modelled
    s.walls(-6.8,0.8,-18.2,-2.8,0,5.2)  # nave
    s.roof_gable(-6.8,0.8,-18.2,-2.8,5.2,9.2,axis="v",over=0.4)
    s.walls(-7.4,1.4,-8.2,-4.2,0,5.2)  # cross-gable transept bumps
    s.roof_gable(-7.4,1.4,-8.2,-4.2,5.2,7.9,axis="u",over=0.35)
    s.prism([(-5.2,-2.8),(-0.8,-2.8),(-1.4,-0.4),(-3.0,0.5),(-4.6,-0.4)],0,4.6,mat='wall',cap='roof')  # octagonal apse, north
    s.walls(-0.4,2.8,-18.2,-15.0,0,9.6)  # southeast bell tower
    s.box(-0.43,2.83,-18.23,-14.97,6.65,9.6,mat='trim')  # octagonal-butt shingle zone, upper tower
    s.box(-0.65,3.05,-18.45,-14.75,9.6,10.0,mat='roof')  # belfry flare/cornice
    s.walls(-0.1,2.5,-17.9,-15.3,10.0,12.3)  # narrower, taller square belfry
    # gabled belfry dormers (gablets) on each face, Photos pp.1,3
    s.walls(0.3,2.1,-18.18,-17.85,10.0,11.85,sides="EWS"); s.roof_gable(0.3,2.1,-18.18,-17.85,11.85,13.0,axis="v",over=0.14)
    s.walls(0.3,2.1,-15.35,-15.02,10.0,11.85,sides="EWN"); s.roof_gable(0.3,2.1,-15.35,-15.02,11.85,13.0,axis="v",over=0.14)
    s.walls(2.45,2.78,-17.5,-15.7,10.0,11.85,sides="NSE"); s.roof_gable(2.45,2.78,-17.5,-15.7,11.85,13.0,axis="u",over=0.14)
    s.walls(-0.38,-0.05,-17.5,-15.7,10.0,11.85,sides="NSW"); s.roof_gable(-0.38,-0.05,-17.5,-15.7,11.85,13.0,axis="u",over=0.14)
    s.pyramid(1.2,-16.6,1.2,1.2,12.2,17.4)  # tall narrow four-sided spire, inset from belfry
    s.walls(0.0,2.4,-19.3,-18.2,0,2.8)  # gabled entrance through tower
    s.roof_gable(0.0,2.4,-19.3,-18.2,2.8,4.2,axis="v",over=0.2)
def openings(s):
    s.win(((-4.1,-18.2),(-1.9,-18.2)),0.5,2.0,1.0,4.7,"gothic")  # large front lancet, intersecting tracery
    s.win(((0.5,-19.3),(1.9,-19.3)),0.5,1.3,0.35,2.7,"gothic")  # tower entrance lancet/door
    for v in (-15.5,-11.5,-6.2):
        s.win(((-6.8 if v!=-6.2 else -7.4,v+0.5),(-6.8 if v!=-6.2 else -7.4,v-0.5)),0.5,0.95,1.2,4.4,"gothic")
        s.win(((0.8 if v!=-6.2 else 1.4,v-0.5),(0.8 if v!=-6.2 else 1.4,v+0.5)),0.5,0.95,1.2,4.4,"gothic")
    s.win(((-3.5,-2.8),(-2.5,-2.8)),0.5,0.95,5.6,6.6,"disc")  # rose window above apse
    s.win(((-4.9,-1.6),(-4.3,-0.9)),0.5,0.6,1.3,3.4,"gothic"); s.win(((-1.7,-0.9),(-1.1,-1.6)),0.5,0.6,1.3,3.4,"gothic")
    for seg in (((0.3,-18.18),(2.1,-18.18))),(((2.1,-15.02),(0.3,-15.02))),(((2.78,-17.5),(2.78,-15.7))),(((-0.38,-15.7),(-0.38,-17.5))):
        s.win(seg,0.3,0.5,10.3,11.7,"gothic"); s.win(seg,0.7,0.5,10.3,11.7,"gothic")  # paired trefoil lancets in each gablet
    s.win(((0.7,-18.2),(1.7,-18.2)),0.5,0.5,7.6,8.4,"gothic")  # tower slit window
    s.steps(((0.3,-19.3),(2.1,-19.3)),0.5,w=1.9,top=0.35,n=3)
def refine(s):
    s.box(1.14,1.26,-16.66,-16.54,17.4,18.2,mat='trim'); s.box(0.95,1.45,-16.66,-16.54,17.82,17.94,mat='trim')  # cross finial (gold in text; trim is nearest palette material)
    for u,v in ((-6.8,-18.2),(-6.8,-2.8),(0.8,-2.8)):  # pseudo-buttresses, canted tops
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,2.6,mat='wall'); s.box(u-0.24,u+0.24,v-0.24,v+0.24,2.6,3.6,mat='wall')
    s.band(-6.8,0.8,-18.2,-2.8,4.95,5.22,mat='trim',off=0.09)  # frieze/eave trim
    s.band(-0.4,2.8,-18.2,-15.0,6.4,6.65,mat='trim',off=0.07)  # shingle/siding transition
    s.chimney(-6.2,-4.0,4.5,8.6,w=0.7)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 5.2/ridge 9.2m steep gable, tower to belfry cornice 10.0m, gabled belfry dormers to 13.0m, narrow spire 17.4m, cross finial 18.2m (stage-5, Photos pp.1,3 proportions) (Photos pp.1,3 proportions); Overture height 4.05m is hall/eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
