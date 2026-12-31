#!/usr/bin/env python3
"""Lisbon Inn (80000287), Main St., Lisbon.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
1901 Queen Anne white clapboard L-plan symmetrical facade, 2 rectangular front corner towers 3 stories pyramidal caps with kicks above flat roof, tower 2/2 sash + plate glass 1st, between towers 5 bays 1st central double door, 8 bays 2nd (door to porch), 7 bays 3rd 4 attic vents, louvered blinds, brick basement story rear (ground descends to river), E elevation 8 bays, Colonial Revival porch system: 1st porch full facade 10 columns pedimented over tower windows, 2nd porch 4 columns flat roof, turned balustrades, oval sign. Photo confirms steep tower caps, 2-tier porch.
MATCH: REJECTED top 711269cc (9.3m, 110m2, 2-story scale - too small for 3-story inn). Chosen 755c33f6 14.6m 543m2 h12.66 L-outline 24m facade; published coords 44.213194,-71.911917 sit on this footprint (40 S Main St).
Frame: u at 32deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="80000287"; NAME='Lisbon Inn'; GERS="755c33f6-8904-4e42-b20e-1293434522f4"
ANG=32; EAVE=10.5; TOTAL=15.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.16, 0.16, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-71.9120064,44.2133335)
FOOTPRINTS=[
 {'gersId': '755c33f6-8904-4e42-b20e-1293434522f4', 'version': 2, 'outline': [[-71.9120475, 44.2133427], [-71.9121387, 44.2133007], [-71.9120229, 44.2131714], [-71.9117695, 44.2132879], [-71.9119503, 44.2134797], [-71.9121095, 44.2134184], [-71.9120475, 44.2133427]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000082397afc5efa51c090ab47d04e1b46409f7aff7a60fa51c0615bf56f4d1b4640ff2c4c955efa51c0a5b84f33491b464061ff756e5afa51c0f69095044d1b4640f484ca645dfa51c011ee844d531b4640bd37860060fa51c0ad2e4c4b511b464082397afc5efa51c090ab47d04e1b4640",-71.9120064,44.2133335)
T,_th=uv_transform(ANG)
F=((-10.6,-14.3),(13.4,-14.3)); Bk=((12.4,1.0),(-10.6,1.0)); Lf=((-10.6,1.0),(-10.6,-14.3)); Rt=((13.4,-14.3),(13.4,1.0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.6,13.4,-14.3,1.0,0.0,10.5)
    s.box(-10.9,13.7,-14.6,1.3,10.5,11.0,mat='roof')
    s.walls(-2.0,12.4,1.0,12.3,0.0,10.5)
    s.box(-2.3,12.7,0.8,12.6,10.5,11.0,mat='roof')
    s.walls(-10.6,-6.4,-14.3,-10.1,0.0,11.2)
    s.walls(9.2,13.4,-14.3,-10.1,0.0,11.2)
    s.pyramid(-8.5,-12.2,2.45,2.45,11.2,15.2,mat='roof')
    s.pyramid(11.3,-12.2,2.45,2.45,11.2,15.2,mat='roof')
    for i in range(5):
        t=0.22+i*0.14
        s.win(F,t,1.15,0.9,3.0)
    s.win(F,0.5,1.7,0.05,3.0,'door')
    for i in range(8): s.win(F,0.18+i*0.09,0.9,4.3,6.6)
    for i in range(7): s.win(F,0.22+i*0.093,0.9,7.8,9.9)
    for u in (-8.5,11.3):
        for h0,h1 in ((0.9,3.0),(4.3,6.6),(7.8,9.9)):
            s.win(( (u-2.1,-14.3),(u+2.1,-14.3)),0.5,1.05,h0,h1)
    for t in (0.18,0.36,0.54,0.72,0.9):
        s.win(Lf,t,0.9,4.3,6.6); s.win(Lf,t,0.9,7.8,9.9)
        s.win(Rt,t,0.9,4.3,6.6); s.win(Rt,t,0.9,7.8,9.9)
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(Bk,t,0.9,4.3,6.6); s.win(Bk,t,0.9,7.8,9.9)
    s.box(-10.8,13.6,-16.6,-14.2,3.45,3.75,mat='roof')
    for i in range(10): s.column(-9.8+i*2.45,-16.35,0.0,3.45,0.11)
    s.rail(((-10.6,-16.35),(13.4,-16.35)),0.3,1.15,n=24)
    s.box(-1.2,4.0,-16.4,-14.2,7.15,7.4,mat='roof')
    for u in (-0.8,0.8,2.4,3.8): s.column(u,-16.15,3.75,7.15,0.1)
    s.rail(((-1.0,-16.15),(3.9,-16.15)),3.9,4.75,n=10)
    s.chimney(-4.6,-8.0,10.6,12.6,w=0.9,mat='accent')
    s.band(-10.6,13.4,-14.3,1.0,10.15,10.5,mat='trim',off=0.1)
    s.box(4.6,6.4,-16.75,-16.55,2.5,3.3,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 15.2m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
