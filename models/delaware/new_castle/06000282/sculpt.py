#!/usr/bin/env python3
"""Wilmington Club / John Merrick House (1103 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos viewed. Italianate, 1864: 'three-story
building is brownstone with rusticated quoins. The five-bay facade is
symmetrical, consisting of a central, first floor entry bay'; 'flat roof
with overhanging eaves and an elaborate bracketed and denticulated
cornice'; 'Four large, interior brick chimneys'; elongated round-arched
1F/2F facade windows, shallow balconies, belt course, raised central
entry with granite stair; large subordinate rear brick additions
(1966 red-brick common-bond, stone coping, tall arched stair-tower window).
MATCH: top candidate, name 'The Wilmington Club', score 56, dist 6.0 m,
area 786.3 m2. Frame ANG=-27: u ESE (depth, facade at max u facing
Market St), v NNE along facade. Main block u9.3..23.3 x v-7.8..8.4;
rear additions fill the remaining footprint blocks at lower heights.
Anchor = footprint ring vertex-mean (incl. closing vertex), unverified."""
import math, sys
from pathlib import Path
REF="06000282"; NAME="Wilmington Club"; GERS="42b991f8-c1bf-45ef-9d53-8c246ec037ac"
ANG=-27; EAVE=12.0; TOTAL=13.4
WALL=[0.48, 0.36, 0.28, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.14, 0.16, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-75.54740808, 39.74705415333334)
FOOTPRINTS=[
 {'gersId': '42b991f8-c1bf-45ef-9d53-8c246ec037ac', 'version': 2, 'outline': [[-75.547547, 39.747106], [-75.5475712, 39.7470683], [-75.5475175, 39.7470436], [-75.5475672, 39.7469792], [-75.5473016, 39.7468765], [-75.5472735, 39.7469209], [-75.5472091, 39.7468961], [-75.5471206, 39.747026], [-75.5472681, 39.7470827], [-75.5472453, 39.7471168], [-75.5474237, 39.7471848], [-75.5474572, 39.7471343], [-75.5475189, 39.7471621], [-75.5475533, 39.747109], [-75.547547, 39.747106]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000778192020be352c09c525e2ba1df4340d00e13680be352c06d301eef9fdf4340361fd7860ae352c0d257eb1f9fdf434030174c570be352c06865b1039ddf43401a434afd06e352c052d32ea699df4340eb1d6e8706e352c07519a31a9bdf4340b624517905e352c04681994a9adf4340f2fd1e0604e352c07fa1478c9edf434038e9c77006e352c025f4e967a0df4340f198261106e352c06625f785a1df43408a236afd08e352c0be0864c0a3df43406c7dec8909e352c0241cc418a2df4340485cb68c0ae352c0c427f801a3df43404814ff1c0be352c00dc68844a1df4340778192020be352c09c525e2ba1df4340",-75.54740808,39.74705415333334)
T,_th=uv_transform(ANG)
def W(s,p,q,ts,w,h0,h1,k="rect"):
    for t in ts: s.win((p,q),t,w,h0,h1,k)

def massing(s):
    s.box(9.1,23.5,-8.0,8.6,0,0.5,mat='trim')
    s.walls(9.3,23.34,-7.84,8.4,0,11.6)                      # 3-story brownstone main block
    s.box(9.0,23.65,-8.15,8.7,11.6,12.0,mat='roof')          # flat roof, overhanging eaves
    s.walls(-7.77,9.3,-5.29,12.26,0,8.8)                     # rear addition block (N/central)
    s.box(-8.0,9.5,-5.5,12.45,8.8,9.1,mat='roof')
    s.walls(-13.87,-7.77,-4.95,6.33,0,7.6)                   # far rear (1966) block
    s.box(-14.05,-7.6,-5.15,6.5,7.6,7.9,mat='roof')
    s.walls(-8.37,17.04,-13.57,-7.84,0,4.2)                  # one-story south addition
    s.box(-8.55,17.2,-13.75,-7.7,4.2,4.45,mat='roof')
def openings(s):
    F=((23.34,-7.84),(23.34,8.4)); bays=[0.1,0.3,0.5,0.7,0.9]
    W(s,*F,[0.5],1.9,1.1,4.5,"arch")                         # central double-leaf door, half-round transom
    W(s,*F,[0.1,0.3,0.7,0.9],1.35,1.3,4.7,"arch")           # elongated round-arched 1F windows
    W(s,*F,bays,1.3,5.7,8.7,"arch")                          # 2F similar, shorter
    W(s,*F,bays,1.15,9.4,11.2,"arch")                        # 3F, central pair round-arched
    for v,sgn in ((8.4,1),(-7.84,-1)):                       # simplified side elevations
        p,q=((9.3,v),(23.34,v)) if sgn>0 else ((23.34,v),(9.3,v))
        W(s,p,q,[0.25,0.55,0.85],1.1,5.7,8.6,"arch"); W(s,p,q,[0.25,0.55,0.85],1.0,9.4,11.1)
        if sgn>0: W(s,p,q,[0.3,0.65],1.1,1.4,4.5,"arch")
    W(s,(-13.87,6.33),(-13.87,-4.95),[0.5],1.4,2.0,6.8,"arch")  # tall arched stair-tower window, rear
    W(s,(-7.77,12.26),(9.3,12.26),[0.2,0.45,0.7,0.9],1.2,1.5,4.2); W(s,(-7.77,12.26),(9.3,12.26),[0.2,0.45,0.7],1.2,5.4,7.9)
    W(s,(17.04,-13.57),(-8.37,-13.57),[0.15,0.4,0.65,0.88],1.4,1.2,3.6)  # south addition
def refine(s):
    s.band(9.3,23.34,-7.84,8.4,11.15,11.65,mat='trim',off=0.34)  # bracketed/denticulated cornice
    s.brackets(((23.34,-7.84),(23.34,8.4)),11.15,n=14)
    s.band(9.3,23.34,-7.84,8.4,5.0,5.35,mat='trim',off=0.14)    # belt course 1F/2F
    for v in (-7.84,8.4): s.box(23.05,23.55,v-0.32,v+0.32,0.5,11.15,mat='trim')  # rusticated quoins (facade corners)
    for t in (0.1,0.3,0.7,0.9):                                 # shallow balconies on carved brackets
        v=-7.84+16.24*t; s.box(23.34,24.15,v-0.95,v+0.95,1.05,1.3,mat='trim')
        s.rail(((24.1,v-0.9),(24.1,v+0.9)),1.3,2.15,n=7)
    s.steps(((23.34,-7.84),(23.34,8.4)),0.5,w=2.6,top=1.1,n=5)   # central granite stair
    for u,v in ((12.5,-4.5),(12.5,5.0),(20.0,-4.5),(20.0,5.0)): s.chimney(u,v,11.6,13.4,w=1.0)  # four interior brick chimneys
    s.band(-7.77,9.3,-5.29,12.26,8.45,8.8,mat='trim',off=0.12)   # stone coping, rear additions
    s.band(-13.87,-7.77,-4.95,6.33,7.25,7.6,mat='trim',off=0.12)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main brownstone block eave/cornice 12.0 m, chimneys to 13.4 m (three tall stories, Photos); Overture height 10.66 m is below cornice, not used as total. Rear additions 4.2-8.8 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
