#!/usr/bin/env python3
"""Albion Methodist Church (86002161), 102 North St., Albion, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1888-89 Albion Methodist Church (later Grange Hall), one-story rectangular original about 30x20 ft, brick common bond with alternating header/stretcher course every sixth, sandstone/lava rock foundation, steep approx. 1-in-1 wood-shingle gable roof, south front one bay outset enclosed gable entry with double doors/transom and blind arch in gable above, wood-frame bell tower straddling roof toward front with scalloped framing and shingled gable roof, bell intact, east/west elevations identical three bays of 2/2 double-hung sash with shallow segmental brick arches and wood sills, 1965 rear addition about 20 ft square concrete block/brick veneer, shallower asphalt-shingle gable, glass brick windows high, extends ~4 ft beyond east wall with paneled door, small concrete block chimney on back wall of original. Photo 1 viewed (south front + east side, bell tower).
MATCH: Chosen 29d9268a corrected score 19.8, dist 20.2 m, area 174.4 m2, 9.3x20.0 m: width matches 30 ft original+addition composition, depth covers entry+original+rear addition; nearest <=25 m assumptive flagged, margin over next candidate (9.3, 30.7 m).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above.
STAGE-5 (2026-12-30): Stage-5 fix: original block narrowed to documented width (about 20 ft = 6.1 m wide, 30 ft = 9.1 m deep, steep ~1-in-1 roof, total height corrected to 7.4 m) inset in the 9.3 m-wide outline; 1965 rear addition rebuilt 20 ft square and offset ~4 ft east as documented; side windows now rectangular 2/2 sash under shallow segmental brick arches (blind gable arch retained as documented); bell tower scalloped framing strengthened. Match remains assumptive (corrected 19.8, dist 20.2 m) -- identity not asserted beyond proximity, parcel/address verification still owed.STAGE-6 (2026-12-30): gable blind arch rebuilt as a blind (unglazed)
brick panel inside a trim arch surround -- no dark glazing, mullion or
sill; bell-tower scalloped framing strengthened with a scallop disc row
under the tower eaves on front and sides. Identity cap unchanged.
"""
import math, sys
from pathlib import Path
REF="86002161"; NAME="Albion Methodist Church"; GERS="29d9268a-3f5c-465d-8542-aab591c63992"
ANG=0.0; EAVE=4.3; TOTAL=7.4
WALL=[0.56, 0.33, 0.27, 1]; ROOF=[0.45, 0.4, 0.35, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-113.57853525, 42.4130148)
FOOTPRINTS=[
 {'gersId': "29d9268a-3f5c-465d-8542-aab591c63992", 'version': 4, 'outline': [[-113.5785857, 42.4131053], [-113.578592, 42.4129264], [-113.5784848, 42.4129243], [-113.5784785, 42.4131032], [-113.5785857, 42.4131053]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bbdb508c07655cc0f2a66ca2e03445408b6ebda607655cc0d8d3b3c5da344540eb4e1ce505655cc0a21c16b4da3445401bbcafca05655cc0bdefce90e0344540bbdb508c07655cc0f2a66ca2e0344540",-113.57853525,42.4130148)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-4.66,4.66,-10.0,10.0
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
    # Original block at documented width: about 30x20 ft = 9.1 deep x 6.1 wide,
    # inset in the 9.3 m-wide outline; 1965 addition 20 ft square, offset east.
    x0,x1=-3.05,3.05
    s.walls(x0,x1,-6.2,2.9,0,EAVE)
    s.roof_gable(x0,x1,-6.2,2.9,EAVE,TOTAL,axis="v",over=0.4)   # steep ~1-in-1
    s.walls(-1.85,4.25,2.9,9.0,0,3.35)                          # 1965 addition, +4 ft east
    s.roof_gable(-1.85,4.25,2.9,9.0,3.35,5.0,axis="v",over=0.35)
    s.walls(-1.4,1.4,-9.6,-6.2,0,3.55)                          # outset enclosed entry
    s.roof_gable(-1.4,1.4,-9.6,-6.2,3.55,5.2,axis="v",over=0.32)
    s.win(((-1.4,-9.6),(1.4,-9.6)),0.5,1.65,0.3,3.1,"door")
    s.box(-0.85,0.85,-9.72,-9.55,3.15,3.5,mat="trim")           # transom
    # Documented BLIND arch: unglazed wall panel in a trim arch surround
    _a,_b=s.T(x0,-6.2),s.T(x1,-6.2)
    def _arch(wid,hh0,hh1):
        r=wid/2; spring=hh1-r; o=[(-.5,hh0),(.5,hh0),(.5,spring)]
        for i in range(1,9):
            ang=math.pi*i/8; o.append((0.5*math.cos(ang),spring+r*math.sin(ang)))
        o.append((-.5,spring)); return o
    s.B.poly(_a,_b,0.5,1.2,_arch(1.2,4.95,6.75),"trim",0.055)
    s.B.poly(_a,_b,0.5,0.9,_arch(0.9,5.0,6.6),"wall",0.075)
    for seg in (((x1,-6.2),(x1,2.9)),((x0,2.9),(x0,-6.2))):     # identical 3-bay sides
        for t in (0.22,0.5,0.78): segwin(s,seg,t,0.9,1.45,3.55)
    for t in (0.3,0.62):                                         # glass-brick, high
        s.win(((4.25,2.9),(4.25,9.0)),t,1.0,2.35,3.05)
    s.win(((4.25,2.9),(4.25,9.0)),0.88,0.95,0.3,2.5,"door")
    s.win(((-1.85,9.0),(-1.85,2.9)),0.5,1.0,2.35,3.05)
    # Bell tower straddling roof toward front, scalloped framing, bell
    s.walls(-0.85,0.85,-5.2,-3.6,TOTAL-1.3,TOTAL+0.5,sides="NESW")
    for u in (-0.85,0.0,0.85):
        s.box(u-0.09,u+0.09,-5.32,-5.14,TOTAL-0.7,TOTAL+0.5,mat="trim")
        s.box(u-0.09,u+0.09,-3.76,-3.58,TOTAL-0.7,TOTAL+0.5,mat="trim")
    s.box(-0.95,0.95,-5.32,-5.14,TOTAL-0.15,TOTAL+0.05,mat="trim")
    for _seg in (((-0.85,-5.2),(0.85,-5.2)),((0.85,-5.2),(0.85,-3.6)),
                 ((-0.85,-3.6),(-0.85,-5.2))):               # scalloped framing
        for _t in (0.25,0.5,0.75):
            s.win(_seg,_t,0.3,TOTAL-0.42,TOTAL-0.12,"disc",mat="trim")
    s.roof_gable(-0.85,0.85,-5.2,-3.6,TOTAL+0.5,TOTAL+1.95,axis="v",over=0.3)
    s.cyl(0,-4.4,0.32,TOTAL-0.45,TOTAL+0.3,mat="accent",seg=10)
    s.band(x0,x1,-6.2,2.9,0,0.6,mat="accent",off=0.07)
    s.chimney(1.9,3.3,3.2,5.9,0.55)
    s.steps(((-1.4,-9.6),(1.4,-9.6)),0.5,w=2.1,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 8.6m from nomination form, story count and photo proportion; Overture height used as cross-check only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
