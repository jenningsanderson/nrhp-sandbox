#!/usr/bin/env python3
"""Hersey--Duncan House. Evidence: NPS Text Sec.7 + Photos ph01,03,05,17,19 viewed (facade ph01 camera NW, door ph03, rear ph05 camera east; smokehouse ph17/garage ph19 NOT modelled). c.1804 two-story five-bay center-passage stone (uncoursed, quoining; stucco removed facade/south/rear) Federal dwelling, side-gable asphalt roof, molded box cornice partial returns, two interior brick gable chimneys, 9/9 sash, panelled shutters 1st/louvered 2nd facade, no endwall windows except two garret windows each, center door four-light transom, 3/5-length facade porch slate floor four chamfered posts shed roof (1968). Two-story stone rear kitchen wing (stucco over stone) creates ell, interior brick chimney at its west gable; c.1950 one-story stuccoed frame gable kitchen at north endwall continuing facade; 1930s two-story frame wing south side of rear wing. MATCH: top candidate exact name Hersey-Duncan House score 37.4 dist 27.6m area 301.8; footprint merged/stepped (see README) - main east strip + additions modelled, stepped NW excess unmodelled. Anchor unverified.
Frame u at 3 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001714"; NAME="Hersey--Duncan House"; GERS="3cc332bb-8946-4871-a307-fd00543774a4"
ANG=3; EAVE=6.4; TOTAL=9.2
WALL=[0.44, 0.40, 0.35, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.15, 0.16, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-75.64075168888888, 39.73500736111111)
FOOTPRINTS=[
 {'gersId': '3cc332bb-8946-4871-a307-fd00543774a4', 'version': 2, 'outline': [[-75.6408398, 39.7351144], [-75.6408357, 39.7350525], [-75.6408047, 39.7350546], [-75.6407982, 39.7349525], [-75.6407767, 39.7349514], [-75.6407727, 39.7348762], [-75.6407217, 39.7348792], [-75.6407191, 39.734838], [-75.6406346, 39.734839], [-75.640648, 39.7350226], [-75.6406896, 39.7350205], [-75.6406896, 39.7350391], [-75.6407338, 39.7350381], [-75.6407352, 39.735069], [-75.6407633, 39.735069], [-75.6407633, 39.7351], [-75.6408022, 39.7350989], [-75.6408022, 39.7351175], [-75.6408398, 39.7351144]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001300000069beef8403e952c0ca68893a18de4340fe66bd7303e952c0e92b483316de4340e167b7f102e952c01ee3e54416de43407c1574d602e952c085ce6bec12de43407ca2467c02e952c0209331e312de4340dbaa7f6b02e952c0eccd5e6c10de43409ad5969501e952c05d41898510de43400b1baf8a01e952c0d5edec2b0fde4340e8eb432800e952c0a56950340fde4340dc0f786000e952c01369763815de4340cab8f30e01e952c0ddb1d82615de4340cab8f30e01e952c001e4dfc215de4340471c57c801e952c030687cba15de4340585936ce01e952c0d7a6b1bd16de4340887e124402e952c0d7a6b1bd16de4340887e124402e952c012a5bdc117de43401c0d3be702e952c0ac6983b817de43401c0d3be702e952c0d09b8a5418de434069beef8403e952c0ca68893a18de4340",-75.64075168888888,39.73500736111111)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(1.8,9.2,-19.1,1.4,0,0.35,mat='trim'); s.box(-4.5,2.0,-14.5,3.5,0,0.35,mat='trim'); s.box(1.6,5.5,1.0,3.5,0,0.3,mat='trim')  # stage5 slabs to footprint steps
    s.walls(2.0,9.0,-18.8,-3.8,0,6.4)  # main block, facade east u=9, five bays along v
    s.roof_gable(2.0,9.0,-18.8,-3.8,6.4,8.7,axis="v",over=0.4)
    s.walls(2.8,9.0,-3.8,1.2,0,3.2,mat='trim')  # c.1950 one-story north addition, stucco frame
    s.roof_gable(2.8,9.0,-3.8,1.2,3.2,4.9,axis="v",over=0.35)
    s.walls(-4.3,2.0,-5.5,3.3,0,5.9,mat='trim')  # stage5: rear kitchen wing extended north to footprint step v=3.3 (inferred extent, stucco over stone)
    s.roof_gable(-4.3,2.0,-5.5,3.3,5.9,8.1,axis="u",over=0.35)
    s.walls(-2.5,2.0,-14.3,-5.5,0,5.6,mat='trim')  # stage5: 1930s frame wing extended south to footprint step v=-14.3
    s.roof_gable(-2.5,2.0,-14.3,-5.5,5.6,7.2,axis="u",over=0.3)
    s.box(1.8,5.4,1.2,3.3,0,0.25,mat='trim')  # stage5: documented rear entry porch to 1950 addition, concrete floor, fills footprint step NW of addition
    s.box(9.0,10.7,-16.2,-6.8,0,0.3,mat='trim')  # facade porch deck (outside footprint)
def openings(s):
    for v in (-17.3,-14.3,-8.3,-5.3):  # facade 9/9, four 1st + five 2nd with center
        s.win(((9.0,v-0.6),(9.0,v+0.6)),0.5,0.95,1.1,3.0); s.win(((9.0,v-0.6),(9.0,v+0.6)),0.5,0.95,4.0,5.8)
    s.win(((9.0,-12.0),(9.0,-10.6)),0.5,1.15,0.3,2.7,"door"); s.win(((9.0,-11.9),(9.0,-10.7)),0.5,0.95,4.0,5.8)
    for v0 in (-18.8,-3.8):  # endwalls: garret pair only
        for u in (4.2,6.8): s.win(((u-0.45,v0),(u+0.45,v0)),0.5,0.65,5.3,6.2)
    for v in (-16.5,-11.3,-6.5):  # rear wall main (ph05), inferred rhythm
        s.win(((2.0,v-0.6),(2.0,v+0.6)),0.5,0.9,1.1,2.9); s.win(((2.0,v-0.6),(2.0,v+0.6)),0.5,0.9,4.0,5.7)
    for v in (-3.4,1.2):  # rear wing west endwall flanking hearth chimney (stage5 recentred)
        s.win(((-4.3,v-0.5),(-4.3,v+0.5)),0.5,0.75,1.1,2.7); s.win(((-4.3,v-0.5),(-4.3,v+0.5)),0.5,0.75,3.8,5.3)
    s.win(((-1.5,3.3),(-0.3,3.3)),0.5,0.8,1.2,2.8)  # kitchen north small window (stage5 north wall)
    for v in (-12.8,-10.0,-7.4):  # stage5 regular bays on extended 1930s wing
        s.win(((-2.5,v-0.55),(-2.5,v+0.55)),0.5,0.85,1.1,2.8); s.win(((-2.5,v-0.55),(-2.5,v+0.55)),0.5,0.85,3.7,5.2)
    s.win(((9.0,-1.9),(9.0,-0.7)),0.5,0.95,1.0,2.6)  # 1950 addition facade window
def refine(s):
    s.B.roof_quad('roof',(s.T(8.85,-16.4),3.6),(s.T(8.85,-6.6),3.6),(s.T(10.9,-6.6),3.05),(s.T(10.9,-16.4),3.05))  # stage5 single-quad porch shed roof (was split/panelled)
    s.roof_shed_v(1.8,5.4,1.2,3.3,2.6,3.05,over=0.15)  # rear entry porch shed roof
    for u in (2.2,5.0): s.column(u,1.45,0.25,2.65,0.07)  # two thin wood posts (text)
    for v in (-17.3,-14.3,-8.3,-5.3):  # stage5 facade shutters: panelled 1st / louvered 2nd (text+ph01)
        for dv in (-0.85,0.55): s.box(9.0,9.09,v+dv,v+dv+0.42,1.1,3.0,mat='accent'); s.box(9.0,9.09,v+dv,v+dv+0.42,4.0,5.8,mat='accent')
    for v0 in (-18.8,-4.25):  # stage5 structural quoining, alternating corner blocks
        for i in range(8): s.box(8.92,9.1,v0,v0+0.45,i*0.8,i*0.8+0.45,mat='trim')
    for v in (-15.6,-12.8,-10.0,-7.4): s.column(10.45,v,0.3,3.1,0.1)  # four chamfered posts
    s.band(2.0,9.0,-18.8,-3.8,6.1,6.45,mat='trim',off=0.1)  # molded box cornice
    s.chimney(5.5,-18.2,6.4,9.2,0.9,mat='wall'); s.chimney(5.5,-4.4,6.4,9.2,0.9,mat='wall')
    s.chimney(-3.9,-1.1,5.9,8.8,0.85,mat='wall')  # stage5 recentred on extended wing gable  # rear wing west gable chimney
    s.steps(((9.0,-12.0),(10.7,-12.0)),0.9,w=1.8,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.4/ridge 8.7m from ph01 two-story stone proportions, chimneys 9.2; additions lower. Overture height 4.20m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
