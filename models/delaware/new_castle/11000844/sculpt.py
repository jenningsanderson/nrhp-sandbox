#!/usr/bin/env python3
"""Carswell, Stuart Randall & Pricilla Kellogg, House (102 Briar Ln., Newark).
Evidence: NPS Text Sec.7 + Photos 2,8 viewed (embedded in Text PDF; Photos PDF placeholder). 'two-story ... International Style ... white-painted stucco', 'ribbons of ... steel windows wrap around corners on both levels', 'one-story garage attached at northeast corner', 'one-story conservatory ... southern extremity', 'semi-octagonal prism ... projects from rear (west) facade', 'continuous parapet ... impression of a flat roof', 'brick chimney at center of roof', entry porches with low roof on lally columns, three-bay front (east).
MATCH: Top candidate chosen: score 38.3, dist 1.7 m, area 239.5 m2, plain ML rectangle 18.7x12.7 m merging main block, garage, conservatory and dining prism; internal split inferred from Sec.7/photo 2.
Frame u at 66.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000844"; NAME="Carswell, Stuart Randall & Pricilla Kellogg, House"; GERS="6da85b7d-12bc-4d8c-9d6e-aa2f160892e9"
ANG=66.7; EAVE=6.2; TOTAL=7.0
WALL=[0.93, 0.92, 0.89, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.13, 0.15, 0.17, 1]; TEXTURE="stucco"
ANCHOR=(-75.76930888, 39.68764154)
FOOTPRINTS=[
 {'gersId': '6da85b7d-12bc-4d8c-9d6e-aa2f160892e9', 'version': 4, 'outline': [[-75.7693294, 39.6877213], [-75.7694152, 39.687567], [-75.7692781, 39.6875219], [-75.7691923, 39.6876762], [-75.7693294, 39.6877213]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000007c3661b13cf152c09d21664007d84340e64240193ef152c08867093202d84340db4136da3bf152c053e4b5b700d84340713557723af152c0689e12c605d843407c3661b13cf152c09d21664007d84340",-75.76930888,39.68764154)
T,_th=uv_transform(ANG)
def _t(a,b,x): return (x-a)/(b-a)
def winE(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v1),(u,v0)),_t(v1,v0,v),w,h0,h1,k)
def winW(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v0),(u,v1)),_t(v0,v1,v),w,h0,h1,k)
def winN(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u0,v),(u1,v)),_t(u0,u1,u),w,h0,h1,k)
def winS(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u1,v),(u0,v)),_t(u1,u0,u),w,h0,h1,k)

def massing(s):
    # White stucco parapet caps (dark coping band in refine), not dark roof slabs.
    s.walls(-8.0,7.5,-4.8,3.8,0,6.2); s.box(-8.0,7.5,-4.8,3.8,6.2,6.45,mat='wall')
    s.walls(2.0,7.5,-7.6,-4.8,0,3.1); s.box(2.0,7.5,-7.6,-4.8,3.1,3.32,mat='wall')
    # Glass-dominated conservatory: white frame walls, glazing on all exposed
    # sides in openings() -- not a solid dark block.
    s.walls(-11.2,-8.0,-0.5,3.8,0,3.0,mat='wall'); s.box(-11.2,-8.0,-0.5,3.8,3.0,3.22,mat='wall')
    s.prism([(-7.5,3.8),(-3.5,3.8),(-4.2,5.1),(-6.8,5.1)],0,3.2,mat='wall',cap='wall')
def openings(s):
    for u in (-6.0,-3.2,3.2):
        winS(s,-4.8,-8.0,7.5,u,2.4,1.1,2.7); winS(s,-4.8,-8.0,7.5,u,2.4,3.9,5.5)
    winS(s,-4.8,-8.0,7.5,0.2,1.2,0.1,2.6,"door"); winS(s,-4.8,-8.0,7.5,0.2,2.2,4.0,5.5)
    winS(s,-7.6,2.0,7.5,4.75,2.6,0.1,2.5,"door")  # garage door, east
    for u in (-6.0,-1.0,3.5,6.2):
        winN(s,3.8,-8.0,7.5,u,2.6,1.1,2.7); winN(s,3.8,-8.0,7.5,u,2.2,3.9,5.5)
    for v in (-3.0,0.5,2.8):  # east ribbons both levels, wrapping to the corners
        winE(s,7.5,-4.8,3.8,v,1.8,1.1,2.7); winE(s,7.5,-4.8,3.8,v,1.8,3.9,5.5)
    for v in (-4.0,-2.5):     # west ribbons both levels (corner wrap; conservatory covers v>-0.5)
        winW(s,-8.0,-4.8,3.8,v,1.4,1.1,2.7); winW(s,-8.0,-4.8,3.8,v,1.4,3.9,5.5)
    # Conservatory glazing: full-height ribbons on south, north and end faces.
    winS(s,-0.5,-11.2,-8.0,-9.6,2.5,0.55,2.7)
    winN(s,3.8,-11.2,-8.0,-9.6,2.5,0.55,2.7)
    winW(s,-11.2,-0.5,3.8,1.65,3.3,0.55,2.7)
def refine(s):
    s.band(-8.0,7.5,-4.8,3.8,6.32,6.45,mat='accent',off=0.05)  # thin dark coping on white parapet
    s.band(2.0,7.5,-7.6,-4.8,3.2,3.32,mat='accent',off=0.05)
    s.band(-11.2,-8.0,-0.5,3.8,3.1,3.22,mat='accent',off=0.05)
    s.box(-1.4,1.8,-6.1,-4.8,2.72,2.92,mat='roof'); s.column(1.55,-5.9,0,2.72,0.07); s.column(-1.15,-5.9,0,2.72,0.07)
    s.chimney(0.0,-0.5,6.2,7.0,w=0.85)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Parapet 6.2 m (Overture height 6.22 m corroborates), chimney 7.0 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
