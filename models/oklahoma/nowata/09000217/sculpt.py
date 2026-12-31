#!/usr/bin/env python3
"""United States Post Office Nowata (09000217), 109 N. Pine St., Nowata.
Evidence read/viewed: 1938-43 Art Deco single-story buff-brick post office, raised basement, square footprint except north loading dock; symmetrical east facade, central double-door entrance up ten steps flanked by two large 3x3 double-hung windows each side, three recessed gray concrete transportation panels above entrance/adjacent windows, concrete band encircling building, UNITED STATES POST OFFICE / NOWATA OKLAHOMA lettering above, continuous concrete coping, flat roof; north elevation three 6x6 windows + flat-roof loading dock. Photos: interior mural + exterior east/north views viewed.
MATCH: score 90.0 point-in-footprint, margin 67.1; L footprint = 18x18m square main block (south) + NW loading-dock extension, exactly as nomination describes. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000217"; NAME='United States Post Office Nowata'; GERS="6f9023be-4c5e-4f5d-a040-5b7fb8e2d829"
ANG=0; EAVE=5.2; TOTAL=5.6
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-95.63955153,36.70075818)
FOOTPRINTS=[{'gersId': '6f9023be-4c5e-4f5d-a040-5b7fb8e2d829', 'version': 4, 'outline': [[-95.6396399, 36.7006281], [-95.6394443, 36.7006234], [-95.6394382, 36.7007877], [-95.639579, 36.700791], [-95.6395765, 36.7008588], [-95.6396313, 36.7008601], [-95.6396399, 36.7006281]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000dfed30dcefe857c04e147c2eae5942404507c9a7ece857c0fae70e07ae5942400a34338eece857c033784e69b3594240560dc2dceee857c0632afd84b359424092b245d2eee857c0918ebcbdb5594240dfbf1eb8efe857c02049a4c8b5594240dfed30dcefe857c04e147c2eae594240",-95.63955153,36.70075818)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.9,10.0,-14.6,3.4,0,5.2); s.box(-8.1,10.2,-14.8,3.6,5.2,5.6,mat='roof')  # square main block, flat roof/parapet coping
    s.walls(-7.4,-2.4,3.4,11.2,0,3.6); s.box(-7.6,-2.2,3.2,11.4,3.6,3.9,mat='roof')  # north loading dock, lower
    E=((10.0,-14.6),(10.0,3.4))  # east facade
    s.win(E,0.5,1.8,0.9,3.4,'door')
    for t in (0.16,0.34,0.66,0.84): s.win(E,t,1.5,1.5,3.7)
    N=((-7.9,3.4),(10.0,3.4)); s.win(N,0.72,1.3,1.6,3.6); s.win(N,0.88,1.3,1.6,3.6)  # north windows east of dock
    S=((10.0,-14.6),(-7.9,-14.6))
    for t in (0.25,0.5,0.75): s.win(S,t,1.3,1.6,3.6)
    W=((-7.9,3.4),(-7.9,-14.6))
    for t in (0.3,0.55,0.8): s.win(W,t,1.3,1.6,3.6)
    s.win(((-7.4,11.2),(-2.4,11.2)),0.5,2.6,0.4,3.0,'door')  # dock opening north
    for v in (-8.6,-5.6,0.2): s.box(10.0,10.14,v-1.15,v+1.15,3.85,4.75,mat='trim')  # three recessed concrete transportation panels (train/plane/boat, relief not modelled)
    s.band(-7.9,10.0,-14.6,3.4,4.78,4.95,mat='trim',off=0.08)  # encircling concrete band
    s.box(10.0,10.12,-9.5,-1.7,4.98,5.35,mat='trim')  # lettering band (lettering not modelled)
    s.steps(E,0.5,w=3.2,top=0.9,n=5)  # ten-step entrance stair, simplified
    s.box(9.2,10.05,-14.6,3.4,0,0.85,mat='trim')  # raised basement plinth east
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 5.6m from nomination storeys/dimensions + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF (see README for substitute/not-digitized cases)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
