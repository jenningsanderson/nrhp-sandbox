#!/usr/bin/env python3
"""Townsend, Henry, Building (709 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos p.1 viewed (709 sign visible). 1913 four-story five-bay bearing-wall masonry; Market facade flat concrete panels + smoked-glass display/doors at 1st (1982 reface), limestone Beaux-Arts floors 2-4, ornate panels between floors, 1/1 recessed windows with three central grouped + one each side, 4th-floor segmental-arch lintels, flat roof, ornate denticulated cornice on four large brackets. Shipley (rear) red brick: tall doors with transoms flanking large central wood window, octagonal copper bay floors 2-4 on four copper beams (3 grouped centre + side windows), pressed-copper cornice with finials.
MATCH DECISION (shared-footprint trap): top candidate 405e012d Braunstein's (652.5 m2, score 42.1, 13.8 m) REJECTED - east-side 704-706 across Market. Chosen a21afbb9 named 'Henry Townsend Building' (score 41.8, dist 16.6 m, 256.4 m2): west-side, 6.8 m frontage x 36 m depth vs lot 20.3 ft x 117.6 ft beginning 92.5 ft north of NW corner Market/W.7th, filling entire lot Market-to-Shipley; rear notch in outline is the copper bay zone. Frame u S->N (62 deg), v west into building; Market facade v=-21.2, Shipley v=+15.0 (bay to 16.2). Anchor = footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="85000157"; NAME="Townsend, Henry, Building"; GERS="a21afbb9-d204-4a46-96c9-caca45141a9e"
ANG=62; EAVE=15.2; TOTAL=15.8
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-75.54989897142856, 39.74309297142857)
FOOTPRINTS=[
 {'gersId': 'a21afbb9-d204-4a46-96c9-caca45141a9e', 'version': 1, 'outline': [[-75.5500742, 39.7431255], [-75.5497011, 39.742972], [-75.5496637, 39.7430259], [-75.5496773, 39.7430315], [-75.5500382, 39.7431799], [-75.5500504, 39.7431849], [-75.5500879, 39.7431311], [-75.5500742, 39.7431255]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000e5d76a6a34e352c06da983bc1edf4340d0c4854d2ee352c0ffebdcb419df434018d3a7b02de352c05d4a02791bdf4340a1b6b2e92de352c0ec32fca71bdf43403f236cd333e352c0b4c5da8420df4340b6c9970634e352c0c630ccae20df4340381be1a334e352c0fc917deb1edf4340e5d76a6a34e352c06da983bc1edf4340",-75.54989897142856,39.74309297142857)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.85,2.9,-21.2,15.0,0,0.3,mat='trim')
    s.walls(-3.85,2.9,-21.2,15.0,0,15.2)
    s.box(-3.75,2.8,-21.1,14.9,15.2,15.45,mat='roof')  # flat roof
    s.prism([(-2.6,15.0),(1.7,15.0),(2.3,16.1),(-3.2,16.1)],3.6,15.0,mat='wall',cap='roof')  # octagonal copper bay, rear
def openings(s):
    F=((-3.85,-21.2),(2.9,-21.2))
    s.win(F,0.3,3.4,0.3,3.5); s.win(F,0.78,1.6,0.1,3.4,"door")  # smoked-glass storefront
    for h0,h1 in ((4.6,7.4),(8.2,11.0),(11.8,14.4)):  # floors 2-4: 1 + grouped 3 + 1
        for t,w in ((0.12,0.85),(0.36,0.8),(0.5,0.8),(0.64,0.8),(0.88,0.85)):
            s.win(F,t,w,h0,h1,"arch" if h0>11 else "rect")
    R=((2.9,15.0),(-3.85,15.0))
    s.win(R,0.12,1.1,0.1,3.3,"door"); s.win(R,0.88,1.1,0.1,3.3,"door")  # tall rear doors
    s.win(R,0.5,2.6,0.5,3.4)  # large central wood window
    B=((1.7,16.1),(-2.6,16.1))
    for h0,h1 in ((4.6,7.4),(8.2,11.0),(11.8,14.4)):
        for t in (0.3,0.5,0.7): s.win(B,t,0.8,h0,h1)  # bay grouped windows
def refine(s):
    s.box(-3.85,2.9,-21.32,-21.14,3.6,4.35,mat='trim')  # concrete-panel storefront band
    for h in (7.55,11.15): s.box(-2.35,1.45,-21.3,-21.14,h,h+0.75,mat='trim')  # ornate spandrel panels
    s.band(-3.85,2.9,-21.2,-20.4,14.75,15.25,mat='trim',off=0.2)  # denticulated cornice, front
    s.brackets(((-3.85,-21.2),(2.9,-21.2)),14.75,n=16)
    for u in (-3.3,-1.2,0.9,2.4): s.box(u-0.22,u+0.22,-21.5,-21.15,13.9,14.8,mat='trim')  # four brackets
    for u in (-2.4,-0.45,1.5): s.column(u,15.55,0,3.6,0.14,mat='accent')  # copper bay beams/posts
    s.box(-3.3,2.4,14.95,16.25,15.0,15.35,mat='accent')  # pressed-copper bay cornice
    for u in (-3.1,-0.45,2.2): s.cone(u,15.9,0.16,15.35,15.85,mat='accent')  # finials

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"4-story 1913 limestone Beaux-Arts; eave 15.2/cornice 15.8 m from Photo p.1 proportions; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
