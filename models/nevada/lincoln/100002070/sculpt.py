#!/usr/bin/env python3
"""Pioche Firehouse (100002070), Pioche, Nevada.
Evidence: 1928 one-part commercial block firehouse, wood dropboard facade (west, Lacour St), corrugated steel secondary elevations (dark, red-trim 6/6 window north), flat rolled-asphalt roof, bell tower NW corner pyramidal flared roof ~5 ft above facade with large red bell, pair of swinging carriage doors with 2x3 glazing + small panel door NW, sign board + beaded cornice over doors, board-formed concrete daylight basement east/south, brick chimney south. Text PDF embedded Photos 1-3 viewed.
Match: cand0 score 90 point-in-footprint, 54.4 m2, 12.2x4.6 m; u=13deg toward rear east, front -u, north +v. Narrow single-truck garage matches footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 13 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): white dropboard facade vs dark corrugated-steel secondary elevations, legible paired carriage doors with dark glazing + red-framed panel door, sign board with lettering ticks + red beaded cornice, open bell tower with red bell, daylight basement E/S."""
import math, sys
from pathlib import Path
REF="100002070"; NAME='Pioche Firehouse'; GERS="d9c033df-c78b-48f4-9a80-2c3fbc127bab"
ANG=13; EAVE=4.2; TOTAL=7.0
WALL=[0.95,0.93,0.89,1]; ROOF=[0.2,0.2,0.21,1]; ACCENT=[0.62,0.16,0.13,1]; TEXTURE="clapboard"
ANCHOR=(-114.45159215,37.93018845)
FOOTPRINTS=[
 {'gersId': 'd9c033df-c78b-48f4-9a80-2c3fbc127bab', 'version': 1, 'outline': [[-114.4515306, 37.9302202], [-114.4516651, 37.9301961], [-114.4516537, 37.9301567], [-114.4515192, 37.9301808], [-114.4515306, 37.9302202]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002b099ae0e59c5cc00f8a9c7411f74240a74fbc14e89c5cc0f22e72aa10f7424083a7ebe4e79c5cc0e053ef5f0ff742400861c9b0e59c5cc0feae192a10f742402b099ae0e59c5cc00f8a9c7411f74240",-114.45159215,37.93018845)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-6.1,6.1,-2.3,2.3,0,4.2)
    s.walls(-6.14,6.14,-2.34,2.34,0,4.2,mat='roof',sides='NES')  # dark corrugated steel
    s.box(-6.3,6.3,-2.5,2.5,4.2,4.45,mat='roof')
    s.walls(-6.1,6.1,-2.3,2.3,-1.9,0,mat='trim',sides='ES')      # daylight basement
    s.box(0,6.1,-2.34,2.34,-1.95,-1.8,mat='trim')
def openings(s):
    # Paired carriage doors (white panels, dark 2x3 glazing) + panel door NW
    for v in (-1.55,-0.15):
     s.win(((-6.1,2.3),(-6.1,-2.3)),(2.3-v)/4.6,1.3,0.1,3.3,'rect',mat='trim')
     s.win(((-6.1,2.3),(-6.1,-2.3)),(2.3-v)/4.6,1.0,2.35,3.1,'rect',mat='roof')
    s.win(((-6.1,2.3),(-6.1,-2.3)),(2.3-1.65)/4.6,0.95,0.1,2.5,'rect',mat='trim')
    s.box(-6.28,-6.12,1.05,2.25,0.05,2.6,mat='accent')
    s.win(((6.1,2.3),(-6.1,2.3)),0.45,1.0,1.6,3.0,mat='roof')
    s.box(-1.25,0.15,2.3,2.44,1.45,3.15,mat='accent')
    s.win(((6.1,-2.3),(6.1,2.3)),0.5,1.3,1.5,3.0,mat='trim')
    s.win(((6.1,-2.3),(6.1,2.3)),0.82,0.9,-1.7,-0.2,'rect',mat='trim')
    s.win(((6.1,2.3),(-6.1,2.3)),0.85,0.9,-1.7,-0.2,'rect',mat='accent')
    s.win(((-6.1,-2.3),(6.1,-2.3)),0.85,0.9,-1.7,-0.2,'rect',mat='trim')
def refine(s):
    s.box(-6.5,-6.28,-2.3,2.3,3.45,4.05,mat='trim')
    for i in range(7): s.box(-6.62,-6.5,-1.9+i*0.58,-1.58+i*0.58,3.62,3.9,mat='accent')
    s.band(-6.1,6.1,-2.3,2.3,4.02,4.22,mat='accent',off=0.08)
    # Open bell tower NW: corner posts, flared pyramid roof, red bell
    for u in (-6.0,-4.4):
     for v in (0.8,2.2): s.column(u,v,4.2,5.8,0.11,mat='trim')
    s.pyramid(-5.2,1.5,1.35,1.35,5.8,6.9,mat='roof')
    s.cyl(-5.2,1.5,0.34,4.95,5.5,mat='accent',seg=10); s.cone(-5.2,1.5,0.5,4.55,5.05,mat='accent',seg=10)
    s.chimney(2.5,-2.35,3.2,5.3,w=0.55,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2/tower 6.7 m: garage door + tower 5 ft above facade per nomination.',photo_credit='NRHP nomination Text PDF embedded photos; Photos PDF not digitized')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
