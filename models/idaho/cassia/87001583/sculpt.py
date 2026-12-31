#!/usr/bin/env python3
"""Cassia County Courthouse (87001583), Fifteenth St. and Overland Ave., Burley, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1939 WPA Art Deco Cassia County Courthouse, detached rectangular, inset central entry bay three stories tall (tower-like) flanked by three-bay two-story wings, raised basement, concrete veneered red brick common bond, flat roof, cream terra cotta foliate/geometric decoration at outset pilaster tops, perimeter capping course, entry surround and two inset panels above entrance (upper 'Cassia County' pale aqua glaze, lower geometric bas relief; lettering not modelled), wingspread eagle/date 1939 terra cotta at doorway, basketweave bond around entry panels, outset soldier-row lintels, alternating outset stretcher pattern between floors in several bays, Art Deco lamps either side of entry, round windows in second and sixth bays of seven-bay front. Photo 1 viewed (front tower left, wing side right, round window, terra cotta panels).
MATCH: Point-in-footprint + exact name 'Cassia County Courthouse', corrected score 115.0, dist 0.0 m, area 683.0 m2, 24.9x32.1 m with east entry protrusions; front taken as east face. Margin over next candidate (0.0).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above.
STAGE-5 (2026-12-30): Stage-5 fix: plain low block over the east entry protrusions removed -- SE protrusion demoted to a low terrace plinth so the south-east wing and its bays read again; blank entry-tower slab articulated with pilasters and caps, entry surround, two terra-cotta panels (lettering not modelled), basketweave bond strips, eagle slab, round window and Art Deco lamps; front/side windows given flat soldier-row lintels; invented full side/rear grids replaced with sparse irregular openings. Seven-bay front and round windows in bays 2 and 6 retained.STAGE-6 (2026-12-30): seven-bay front rotated 180 degrees to face WEST per the
views-from-SW/W photo captions, inside the same footprint: wing front plane
inset east so the 3-storey entry tower, steps and lamps sit inside the west
outline, east entry protrusions demoted to low rear terrace plinths, rear
(east) face sparse. Blank cream entry-surround slab replaced with a frame
surround so doors and eagle read proud of it.
"""
import math, sys
from pathlib import Path
REF="87001583"; NAME="Cassia County Courthouse"; GERS="7316db1b-dd34-4bf8-b1d5-f2d6e81db1a0"
ANG=0.0; EAVE=9.0; TOTAL=12.6
WALL=[0.55, 0.32, 0.27, 1]; ROOF=[0.48, 0.45, 0.42, 1]; ACCENT=[0.88, 0.82, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-113.792700442, 42.534531208)
FOOTPRINTS=[
 {'gersId': "7316db1b-dd34-4bf8-b1d5-f2d6e81db1a0", 'version': 3, 'outline': [[-113.7926745, 42.5347069], [-113.7929154, 42.5347087], [-113.7929195, 42.5344201], [-113.7926743, 42.5344182], [-113.7926739, 42.5344419], [-113.792617, 42.5344415], [-113.7926164, 42.5344908], [-113.7926724, 42.5344912], [-113.792672, 42.5345214], [-113.7926476, 42.5345212], [-113.7926464, 42.5346093], [-113.7926759, 42.5346033], [-113.7926745, 42.5347069]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000e277d32dbb725cc00839944671444540aadf3b20bf725cc07fb1ad557144454015376e31bf725cc09be9b9e0674445404db8fc2cbb725cc08fb1c9d06744454023394f2bbb725cc0590e9997684445403c50a73cba725cc006103e94684445407d11233aba725cc0a601cd316a444540479c0425bb725cc0f9ff27356a4445401d1d5723bb725cc08e017e326b4445402fd0ffbcba725cc06482d0306b444540b252f7b7ba725cc098d1d9136e444540f4b4b233bb725cc0b6ea84e16d444540e277d32dbb725cc00839944671444540",-113.792700442,42.534531208)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-17.97,6.89,-12.49,19.62
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def segwin(s,seg,t,w,h0,h1):
    # Rectangular sash with a shallow segmental (not pointed/round) head.
    a,b=s.T(*seg[0]),s.T(*seg[1])
    def out(hh0,hh1,rise):
        o=[(-.5,hh0),(.5,hh0),(.5,hh1-rise)]
        for i in range(1,6):
            ang=math.pi*i/6; o.append((0.5*math.cos(ang),hh1-rise+rise*math.sin(ang)))
        o.append((-.5,hh1-rise)); return o
    s.B.poly(a,b,t,w+0.26,out(h0-0.04,h1+0.13,0.16),"trim",0.055)
    s.B.poly(a,b,t,w,out(h0,h1,0.13),"accent",0.075)
    s.B.poly(a,b,t,0.06,[(-.5,h0),(.5,h0),(.5,h1-0.1),(-.5,h1-0.1)],"trim",0.09)
    s.B.poly(a,b,t,w+0.24,[(-.5,h0-0.14),(.5,h0-0.14),(.5,h0-0.02),(-.5,h0-0.02)],"trim",0.09)
def flatwin(s,seg,t,w,h0,h1):
    # Square/flat-headed window with a plain soldier-course lintel strip.
    s.win(seg,t,w,h0,h1)
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w+0.3,[(-.5,h1+0.02),(.5,h1+0.02),(.5,h1+0.2),(-.5,h1+0.2)],"trim",0.09)
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE-6: seven-bay front faces WEST (views from SW/W). Wing front plane
    # at u=-14.9, entry tower outset to u=-17.0, steps/lamps inside the west
    # outline (U0=-17.97); east protrusions demoted to low rear terraces.
    FX=-14.9                                                 # west front plane
    s.walls(FX,2.15,V0,V1,0,EAVE)
    s.box(FX,2.15,V0,V1,EAVE-0.15,EAVE+0.15,mat="roof")      # flat roof
    s.walls(-17.0,-14.65,-1.1,8.65,0,12.15)                  # inset 3-storey entry tower
    s.box(-17.15,-14.5,-1.1,8.65,11.9,12.35,mat="trim")      # capping course
    for v0,v1 in ((-9.7,-4.6),(1.9,8.4)):                    # demoted east protrusions
        s.box(2.15,6.7,v0,v1,0,0.85,mat="accent")
        s.box(2.15,6.7,v0,v1,0.85,1.0,mat="trim")
    # Tower articulation: pilasters, framed entry, terra-cotta panels, eagle
    for v in (-0.85,8.4):
        s.box(-17.35,-16.95,v-0.32,v+0.32,1.35,11.9,mat="wall")
        s.box(-17.4,-16.9,v-0.42,v+0.42,11.0,11.75,mat="trim")
    # Entry surround as a FRAME (jambs + head), doors proud of it -- no slab
    for v in (1.35,6.2):
        s.box(-17.28,-17.02,v-0.28,v+0.28,1.2,5.35,mat="trim")
    s.box(-17.28,-17.02,1.07,6.48,5.05,5.35,mat="trim")
    s.win(((-17.0,-1.1),(-17.0,8.65)),0.5,2.3,1.35,5.0,"door")
    s.box(-17.28,-17.02,1.9,5.65,9.5,11.6,mat="trim")        # upper panel frame
    s.box(-17.38,-17.1,2.2,5.35,9.8,11.3,mat="accent")       # panel (lettering not modelled)
    s.box(-17.28,-17.02,2.0,5.55,6.9,9.15,mat="trim")        # lower bas-relief panel
    for i in range(6):                                       # basketweave bond around panel
        v=2.05+i*0.58
        s.box(-17.42,-17.3,v,v+0.42,6.95,7.35,mat="accent")
        s.box(-17.42,-17.3,v,v+0.42,8.7,9.1,mat="accent")
    s.box(-17.45,-17.25,2.6,4.95,5.45,5.8,mat="trim")        # wingspread eagle, proud of frame
    s.box(-17.45,-17.25,3.45,4.1,5.8,6.35,mat="trim")
    s.win(((-17.0,-1.1),(-17.0,8.65)),0.5,1.6,5.9,6.75,"disc")
    for v in (0.7,6.85):                                     # Art Deco lamps
        s.column(-17.55,v,1.0,4.1,0.09)
        s.cyl(-17.55,v,0.24,4.1,4.65,mat="accent",seg=10)
    # Seven-bay WEST front: flat soldier-row lintels, round windows bays 2 and 6
    for i,v in enumerate((-10.6,-6.2,-1.9,9.9,14.3,17.9)):
        seg=((FX,v-2.0),(FX,v+2.0))
        if i in (1,4): s.win(seg,0.5,1.05,6.35,7.85,"disc")
        else: flatwin(s,seg,0.5,1.5,6.1,8.85)
        flatwin(s,seg,0.5,1.5,2.35,5.25)
    for v in (-12.2,-8.4,-4.2,9.6,13.4,17.2,19.4):          # pilasters + terra-cotta caps
        s.box(FX-0.32,FX+0.1,v-0.32,v+0.32,1.35,9.0,mat="wall")
        s.box(FX-0.42,FX+0.15,v-0.42,v+0.42,8.15,8.95,mat="trim")
    # Side/rear (east): sparse irregular, no invented full grid
    for seg,ts in ((((2.15,V1),(FX,V1)),(0.25,0.55,0.85)),
                   (((FX,V0),(2.15,V0)),(0.3,0.65))):
        for t in ts:
            flatwin(s,seg,t,1.4,6.1,8.85); flatwin(s,seg,t,1.4,2.35,5.25)
    for t in (0.3,0.58,0.84):
        flatwin(s,((2.15,V0),(2.15,V1)),t,1.4,6.1,8.85)
    s.win(((2.15,V0),(2.15,V1)),0.45,1.4,2.35,5.25)
    s.band(FX,2.15,V0,V1,0,1.35,mat="accent",off=0.09)       # raised basement
    s.band(FX,2.15,V0,V1,8.55,9.0,mat="trim",off=0.1)        # perimeter capping course
    s.steps(((-17.0,-1.1),(-17.0,8.65)),0.5,w=3.8,top=1.35,n=2)
    s.chimney(-6.0,13.5,8.6,11.2,0.95)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 12.6m from nomination form, story count and photo proportion; Overture height used as cross-check only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
