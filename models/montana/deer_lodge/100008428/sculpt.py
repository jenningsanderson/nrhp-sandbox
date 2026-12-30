#!/usr/bin/env python3
"""MANUAL bespoke: Driver's Saloon and Cafe / Starr Block (100008428),
104-106 E Commercial Ave Anaconda, listed 2023-02-07. NPS PDFs Unknown
Asset; FULL nomination (author-hosted PDF, Delia Hagen) read: S7 + photos
001 front SW, 002 SE side, 003 rear NE, 004 iron mark, 005 ghost sign.
Evidence: 1889, rectangular 50x25ft (15.24x7.62m) 2-story brick, flat roof,
stone foundation, 3-bay front: 2 storefronts w/ recessed entries divided by
narrow central bay, cast-iron pilasters/columns (Montana Iron Works 1888),
belt course, upper square brick pilasters, 3+1+3 round-arch windows
(1/1 sash, stucco-filled arch tympana, tile sills), corbelled brick cornice.
SE side: 2 small upper arch windows, ghost sign. Rear: half-story lean-to +
16x22.5ft 1-story storage addition at east end w/ stepped parapet, arched
boarded windows (green), wood stair to 2nd-floor landing. Current boarded
storefront (cream diagonal boards, dark belt) modeled as photographed 2022.
FOOTPRINT FLAG MAJOR: Overture polygon is 39.3x6.7m merged commercial row
(named Celtic House Inn); model is east 15.24m only, depth 6.7m within row
(text 7.62m), rear additions protrude NE beyond polygon. Height parapet
8.3m by photo (manifest area-default total 7.92 close).
Local: u NW along front from SE corner, v NE inward."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'ad4d1ef3-2020-4ea5-9a7d-ea8a54084170','version':1,
  'outline':[[-112.9519555,46.1302893],[-112.9519356,46.1303481],[-112.9524312,46.130429],[-112.9524512,46.1303701],[-112.9519555,46.1302893]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100008428", "ad4d1ef3-2020-4ea5-9a7d-ea8a54084170"
EU=(-0.974,0.228); EV=(0.228,0.974); ORIGIN=(17.6,-7.55)
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
PARAPET=8.3; W=15.24; D=6.7
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g; B.c=tuple(T(W/2,D/2))
    faces={"front":S(0,0,W,0),"nw":S(W,0,W,D),"rear":S(W,D,0,D),"se":S(0,D,0,0)}
    for name,seg in faces.items():
        B.wall(seg[0],seg[1],PARAPET if name=="front" else 7.9)
        B.strip(seg[0],seg[1],0,0.5,"trim",0.06)
    a,bb,c,d=T(0,0),T(W,0),T(W,D),T(0,D)
    g.quad("roof",P(a,7.85),P(bb,7.85),P(c,7.85),P(d,7.85),u=5,v=3,normal=[0,1,0])
    f=faces["front"]; at=lambda u: u/W
    # corbelled cornice + dentil-ish row
    for h0,h1,off in [(7.55,7.85,0.14),(7.85,8.08,0.26),(8.08,PARAPET,0.18)]:
        B.strip(f[0],f[1],h0,h1,"wall",off)
    for i in range(30):
        B.poly(f[0],f[1],(i+0.5)/30,0.22,[(-.5,7.85),(.5,7.85),(.5,8.08),(-.5,8.08)],"wall",0.3)
    # belt course (dark, as photographed) + upper brick pilasters
    B.strip(f[0],f[1],3.9,4.3,"accent",0.1)
    for u in (0.35,5.55,7.62,9.7,14.9):
        B.poly(f[0],f[1],at(u),0.55,[(-.5,4.35),(.5,4.35),(.5,7.55),(-.5,7.55)],"wall",0.08)
    # upper 3+1+3 round-arch windows, stucco tympanum approximated by trim arch
    for u in (1.6,3.15,4.7,7.62,10.55,12.1,13.65):
        B.arch(f[0],f[1],at(u),1.05,4.95,7.15)
        B.poly(f[0],f[1],at(u),0.95,[(-.5,6.45),(.5,6.45),(.5,6.85),(0,7.12),(-.5,6.85)],"trim",0.085)  # stucco tympanum
    # ground: cast-iron pilasters, boarded storefront panels, recessed entries
    for u in (0.3,5.55,9.7,14.95):
        B.poly(f[0],f[1],at(u),0.42,[(-.5,0.1),(.5,0.1),(.5,3.85),(-.5,3.85)],"accent",0.1)
    for u in (2.9,12.35):  # storefront boarded glass (cream) + window
        B.poly(f[0],f[1],at(u),4.6,[(-.5,0.35),(.5,0.35),(.5,3.7),(-.5,3.7)],"trim",0.05)
        B.rect(f[0],f[1],at(u-1.2),1.5,1.5,3.1,mullions=1)
        B.door(f[0],f[1],at(u+1.55),w=1.05,h0=0.12,h1=2.6,transom=False)
        for du in (0.75,2.35):  # round iron columns flanking entry
            p=T(u+du,-0.12); B.column(p[0],p[1],0.1,3.85,r=0.09,mat="accent")
    B.poly(f[0],f[1],at(7.62),3.4,[(-.5,0.35),(.5,0.35),(.5,3.7),(-.5,3.7)],"trim",0.05)  # central bay boards
    # SE side: 2 small upper arch windows + ghost sign panel
    se=faces["se"]
    for v in (2.0,4.6):
        B.arch(se[0],se[1],1-v/D,0.85,5.2,7.0)
    B.poly(se[0],se[1],0.82,1.6,[(-.5,3.2),(.5,3.2),(.5,4.4),(-.5,4.4)],"trim",0.04)
    # NW party wall: plain (against Copinus/Ida block)
    # rear storage addition (east end, u 0..4.9, v D..D+4.2) 1-story stepped parapet
    add={"se":S(0,D,0,D+4.2),"rear":S(0,D+4.2,4.9,D+4.2),"nw":S(4.9,D+4.2,4.9,D)}
    for seg in add.values():
        B.wall(seg[0],seg[1],4.3); B.strip(seg[0],seg[1],4.05,4.3,"wall",0.14)
    a,bb,c,d=T(0,D),T(4.9,D),T(4.9,D+4.2),T(0,D+4.2)
    g.quad("roof",P(a,4.25),P(bb,4.25),P(c,4.25),P(d,4.25),u=3,v=3,normal=[0,1,0])
    # storage SE wall: door + 2 green boarded arch windows (photo 002)
    B.door(add["se"][0],add["se"][1],0.18,w=0.95,h0=0.1,h1=2.5,transom=True)
    for t in (0.52,0.85):
        B.arch(add["se"][0],add["se"][1],t,1.15,0.75,3.55,mat="accent")
    # half-story lean-to rear (u 5.2..10.5) + rear windows/door/stair
    lean={"rear":S(5.2,D+2.6,10.5,D+2.6),"se":S(5.2,D,5.2,D+2.6),"nw":S(10.5,D+2.6,10.5,D)}
    for seg in lean.values(): B.wall(seg[0],seg[1],3.1)
    a,bb,c,d=T(5.2,D),T(10.5,D),T(10.5,D+2.6),T(5.2,D+2.6)
    g.quad("roof",P(a,4.0),P(bb,4.0),P(c,3.1),P(d,3.1),u=4,v=2)
    for t in (0.3,0.7):
        B.arch(lean["rear"][0],lean["rear"][1],t,0.9,1.2,2.7,mat="accent")
    r=faces["rear"]
    B.arch(r[0],r[1],(W-12.6)/W,0.95,5.0,6.9)
    B.door(r[0],r[1],(W-8.2)/W,w=1.0,h0=4.35,h1=6.55,transom=True)  # 2nd-fl rear door
    # external wood stair + landing (photo 003), accent timber
    yaw=math.atan2(-EU[1],EU[0])
    def out_box(u,v,w,dd,h0,h1):
        cc=T(u,v); g.box("accent",[cc[0],(h0+h1)/2,-cc[1]],[w,h1-h0,dd],yaw=yaw)
    out_box(8.2,D+1.1,3.4,2.2,4.2,4.35)              # landing
    for i in range(10):
        out_box(10.3+i*0.42,D+1.1,0.44,1.1,3.95-i*0.4,4.1-i*0.4)
    out_box(8.2,D+2.15,3.4,0.08,5.15,5.25)           # landing rail
    out_box(12.2,D+1.6,4.4,0.08,2.6,2.7)             # stair rail approx
    # chimney stub rear roof
    cc=T(13.5,5.6); g.box("wall",[cc[0],8.35,-cc[1]],[0.7,1.1,0.7],yaw=yaw)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Driver’s Saloon and Café",GERS,B,
      [0.56,0.30,0.22,1],[0.32,0.30,0.28,1],[0.16,0.22,0.19,1],7.9,PARAPET,
      "Manual bespoke from full nomination S7+photos 001-005 (author-hosted; NPS PDFs Unknown Asset). Red brick 2-story Starr Block 15.24m front, 3 bays, cast-iron storefront, 3+1+3 round-arch upper windows, corbelled cornice parapet 8.3m, SE ghost sign, rear storage+lean-to+stair. Footprint is 39m merged row - east 15.24m modeled, additions beyond polygon, flagged. No generator, no photo textures.",
      texture="brick")
