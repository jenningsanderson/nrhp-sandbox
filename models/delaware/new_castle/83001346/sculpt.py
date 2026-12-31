#!/usr/bin/env python3
"""Blue Hen Farm (505 Stamford Dr., Newark).
Evidence: Text: "stuccoed three-story, six-bay building...original two-story three-bay stone section on southern end, facade doubled by three-bay frame wing, third story added to entire building...1950s two-story concrete block rear wing, entire building stuccoed...continuous six-bay facade, six-panel off-center door with transom and sidelights, elongated four-over-four first floor, six-over-nine second, three-over-three third, shallowly-pitched gable, molded box cornice with partial returns, three chimneys on ridgeline, full length flat-roofed porch on Tuscan columns". Photos pp.1,5 viewed (NW facade with porch; SE rear with wing/porch).
MATCH: Top candidate chosen: exact name "Blue Hen Farm", score 62.1, dist 2.9 m, area 233.6 m2. Identity confident.
Frame u at 65 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001346"; NAME="Blue Hen Farm"; GERS="0c47d9a4-2a02-42ea-ae68-b79ca3fb3eb5"
ANG=65; EAVE=9.6; TOTAL=12.0
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.13, 0.15, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-75.76649425, 39.69579546666667)
FOOTPRINTS=[
 {'gersId': '0c47d9a4-2a02-42ea-ae68-b79ca3fb3eb5', 'version': 2, 'outline': [[-75.7663566, 39.6958329], [-75.76653, 39.695896], [-75.7665762, 39.695821], [-75.7665103, 39.695797], [-75.7665499, 39.6957325], [-75.7664425, 39.6956934], [-75.7663566, 39.6958329]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000b8848dfc0bf152c08c7d6e0d11d94340c959d8d30ef152c067b5c01e13d9434016399f950ff152c05d6f9ba910d9434004a337810ef152c0d4d347e00fd9434022d04f270ff152c0d52137c30dd94340edf0d7640df152c08385387b0cd94340b8848dfc0bf152c08c7d6e0d11d94340",-75.76649425,39.69579546666667)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-8.6,9.0,-9.0,1.6,0,0.35,mat='trim')
    s.walls(-8.4,8.8,-6.5,1.4,0,9.6)  # six-bay three-story main block, facade v=1.4 (NW)
    s.roof_gable(-8.4,8.8,-6.5,1.4,9.6,11.3,axis="u",over=0.5)
    s.walls(-2.0,6.0,-8.8,-6.5,0,6.2)  # rear concrete-block wing
    s.box(-2.2,6.2,-9.0,-6.3,6.2,6.5,mat='roof')
    s.box(-8.2,8.8,1.4,4.3,0,0.4,mat='trim')  # full-length porch deck
    s.box(-8.4,9.0,1.3,4.5,3.7,4.0,mat='roof')  # flat porch roof
def openings(s):
    ts=[0.09,0.26,0.43,0.60,0.77,0.93]
    W(s,((-8.4,1.4),(8.8,1.4)),ts,1.0,4.7,7.1)  # six-over-nine second floor
    W(s,((-8.4,1.4),(8.8,1.4)),ts,0.9,7.9,9.25)  # three-over-three third floor
    W(s,((-8.4,1.4),(8.8,1.4)),[0.09,0.26,0.60,0.77,0.93],1.05,1.0,3.5)  # elongated four-over-four
    W(s,((-8.4,1.4),(8.8,1.4)),[0.43],1.35,0.4,3.4,"door")  # off-centre door, transom+sidelights
    for seg in (((8.8,-6.5),(8.8,1.4)),((-8.4,1.4),(-8.4,-6.5))):
        W(s,seg,[0.3,0.7],0.95,1.1,3.4)
        W(s,seg,[0.3,0.7],0.95,4.7,7.0)
        W(s,seg,[0.5],0.85,7.9,9.2)
    W(s,((8.8,-6.5),(-8.4,-6.5)),[0.12,0.3,0.82],0.95,1.1,3.4)
    W(s,((8.8,-6.5),(-8.4,-6.5)),[0.12,0.3,0.5,0.7,0.88],0.95,4.7,7.0)
    W(s,((8.8,-6.5),(-8.4,-6.5)),[0.12,0.3,0.5,0.7,0.88],0.85,7.9,9.2)
    W(s,((6.0,-8.8),(-2.0,-8.8)),[0.25,0.75],0.95,1.1,3.3)
    W(s,((6.0,-8.8),(-2.0,-8.8)),[0.25,0.75],0.95,4.2,5.9)
def refine(s):
    for u in (-7.9,-5.0,-2.1,0.8,3.7,6.6,8.5):
        s.column(u,4.05,0.4,3.7,0.13)  # Tuscan porch columns
    s.band(-8.4,8.8,-6.5,1.4,9.2,9.6,mat='trim',off=0.14)  # molded box cornice
    for u in (-6.85,-3.93,-1.0,1.92,4.84,7.6):  # dark shutters, upper facade
        for h0,h1 in ((4.7,7.1),(7.9,9.25)):
            s.box(u-0.82,u-0.54,1.4,1.54,h0,h1,mat='accent')
            s.box(u+0.54,u+0.82,1.4,1.54,h0,h1,mat='accent')
    s.roof_shed_v(-1.0,5.0,-10.3,-8.7,2.9,3.6,over=0.15)  # rear shed porch, Photo p.5
    for u in (-0.7,2.0,4.7):
        s.column(u,-10.05,0,2.9,0.09)
    s.chimney(-7.6,-2.55,10.2,12.0,w=0.9)
    s.chimney(-0.6,-2.55,10.4,12.0,w=0.9)
    s.chimney(7.9,-2.55,10.2,12.0,w=0.9)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6/ridge 11.3 m (three stories, shallow gable, Photos pp.1,5); Overture height 3.77 m is plainly not the building height and was not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
