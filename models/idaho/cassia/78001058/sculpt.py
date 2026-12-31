#!/usr/bin/env python3
"""Swanger Hall (78001058), Albion State Normal School campus, Albion, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1893-94 Swanger Hall, modest vernacular two-story local basaltic lava rock, hipped roof with overhanging eaves, three bays wide and four bays deep, centered inset doorway with three-light transom, all other bays 2x2 double-hung sash wood frame, lava rock segmental arches over all openings, cupola lost, second-story door added above main door. Photo caption: front and side from southwest; photo viewed (south front door left, four-bay side right, ivy).
MATCH: Point-in-footprint, corrected score 90.0, dist 0.0 m, area 374.2 m2, 17.3x23.9 m incl. south entry protrusion; margin over next candidate (8.0).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above.
STAGE-5 (2026-12-30): Stage-5 fix: hall rebuilt at modest historic scale (10.5x14.0 m, 3x4 bays at ~3.5 m) inset in the 374 m2 outline instead of a 17.3x21.4 m block; invented projecting south entry block removed -- centered inset doorway with transom and flush second-storey door above; strongly arched windows replaced with rectangular 2/2 sash under shallow segmental lava-rock heads; invented eave brackets removed; north remainder of the outline demoted to a low plain block. Dark basaltic stone and hipped roof retained; lost cupola not modelled.STAGE-6 (2026-12-30): north remainder demoted from a second-building block
to a low foundation plinth; hipped roof lowered and lengthened (ridge
9.6->9.0 m, longer ridge, wider eave overhang) so it no longer reads
steep/tall; windows narrowed to narrow 2/2 sash with a meeting rail.
"""
import math, sys
from pathlib import Path
REF="78001058"; NAME="Swanger Hall"; GERS="7eec59f3-8f9a-4b54-bc89-8bba300b6ad2"
ANG=0.0; EAVE=7.2; TOTAL=9.8
WALL=[0.38, 0.34, 0.32, 1]; ROOF=[0.42, 0.39, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="stone"
ANCHOR=(-113.583621275, 42.413195862)
FOOTPRINTS=[
 {'gersId': "7eec59f3-8f9a-4b54-bc89-8bba300b6ad2", 'version': 4, 'outline': [[-113.5835145, 42.4133436], [-113.5837198, 42.413347], [-113.5837256, 42.413155], [-113.5836624, 42.413154], [-113.583663, 42.4131322], [-113.5835826, 42.4131309], [-113.583582, 42.4131526], [-113.5835203, 42.4131516], [-113.5835145, 42.4133436]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007a8f334d58655cc065016e71e8344540c5c14aaa5b655cc02a73f38de8344540a1759ec25b655cc0e6965643e2344540e9f989b95a655cc0151bf33ae2344540a8380ebc5a655cc057f61384e1344540f060d56a59655cc0c83b2c79e13445403222516859655cc0f1a0342fe23445405643876558655cc02125d126e23445407a8f334d58655cc065016e71e8344540",-113.583621275,42.413195862)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-8.57,8.78,-7.18,16.71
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
    hm=(h0+h1)/2                                             # 2/2 meeting rail
    s.B.poly(a,b,t,w,[(-.5,hm-0.035),(.5,hm-0.035),(.5,hm+0.035),(-.5,hm+0.035)],"trim",0.09)
def flatwin(s,seg,t,w,h0,h1):
    # Square/flat-headed window with a plain soldier-course lintel strip.
    s.win(seg,t,w,h0,h1)
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w+0.3,[(-.5,h1+0.02),(.5,h1+0.02),(.5,h1+0.2),(-.5,h1+0.2)],"trim",0.09)
def build():
    s=UVSculptor(PTS,T,_th)
    # Modest 3x4-bay hall at historic scale inset in the 374 m2 outline;
    # remainder demoted to a low plain north block. No projecting entry.
    x0,x1,v0,v1=-5.25,5.25,-4.85,9.15
    s.walls(x0,x1,v0,v1,0,EAVE)
    s.roof_hip(x0,x1,v0,v1,EAVE,9.0,3.4,over=0.65)          # lower, longer ridge
    s.box(-6.5,6.5,9.6,16.3,0,0.85,mat="accent")            # remainder: low plinth
    s.box(-6.7,6.7,9.45,16.45,0.85,1.02,mat="trim")
    # Centered inset doorway + added second-storey door above (flush, no block)
    s.win(((x0,v0),(x1,v0)),0.5,1.5,0.3,3.3,"door")
    s.win(((x0,v0),(x1,v0)),0.5,1.2,4.2,6.5,"door")
    s.box(-0.95,0.95,v0-0.18,v0+0.02,3.35,3.7,mat="trim")   # three-light transom strip
    for t in (0.18,0.82):                                    # front flanking bays
        segwin(s,((x0,v0),(x1,v0)),t,0.85,1.35,3.55)
        segwin(s,((x0,v0),(x1,v0)),t,0.85,4.45,6.55)
    for seg in (((x1,v0),(x1,v1)),((x0,v1),(x0,v0))):        # four-bay sides
        for t in (0.16,0.39,0.62,0.85):
            segwin(s,seg,t,0.85,1.35,3.55); segwin(s,seg,t,0.85,4.45,6.55)
    for t in (0.25,0.75):                                    # rear upper only (addition below)
        segwin(s,((x1,v1),(x0,v1)),t,0.85,4.45,6.55)
    s.band(x0,x1,v0,v1,0,0.65,mat="accent",off=0.07)
    s.band(x0,x1,v0,v1,EAVE-0.3,EAVE,mat="trim",off=0.09)   # plain eave course, no brackets
    s.steps(((x0,v0),(x1,v0)),0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.8m from nomination form, story count and photo proportion; Overture height used as cross-check only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
