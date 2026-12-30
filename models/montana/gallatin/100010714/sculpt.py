#!/usr/bin/env python3
"""MANUAL bespoke: Westgate Village Shopping Center (100010714), Bozeman,
1957, Hugo Eck. NPS PDFs 'Unknown Asset'; nomination Section 7 read via
City of Bozeman WebLink (Westgate National Register Form 2024) + historic
photo (historicmt.org Karl Marks Pizza view, viewed).
Evidence: five-unit one-story rectangular plan 108ft1.5in E-W x 61ft N-S,
flat built-up roof in two levels (east units 1003/1005 ~20in higher),
full-length projecting walkway roof on south facade (7ft6in, nine 6x6
wood posts, tongue-and-groove ceiling), CMU stacked-bond walls (light
red matrix) W/N/E, south facade five asymmetrical bays (widths E->W
23'2,16'10,19'1,17'6,31'2), low rustic brick base under full-height
glass, wood-frame glass doors with transoms (1011 double door centre;
1007/1009 doors at west end; 1003/1005 central, 1005 now infilled
plywood), projecting CMU common-wall ends between bays, roof-top sign
frames (4x8ft over 1011/1007, 9'4x7'9 over 1003/1005; 1009 removed),
free-standing pole sign SE parking lot (contributing object, blank
panel - lettering omitted), rear doors N (3), small windows E/W.
FOOTPRINT FLAG (MAJOR): Overture polygon 6.8x21.7m is only a slice of
the building (provisional match); model is full evidence form
32.9x18.6m centred on footprint centroid, south facade to W College St.
Heights: lower roof 4.2m, east roof 4.7m (estimated, no text height;
manifest area-default 5.0/7.18 not used), sign frame top ~7.0m.
Local: u east, v north, origin centre; south front v=-9.3.
"""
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
 {'gersId':'9af13e6a-89ea-4a2f-856b-91b617f473fe','version':1,
  'outline':[[-111.0512279,45.6713777],[-111.0511408,45.6713777],[-111.0511408,45.6715741],[-111.0512279,45.6715741],[-111.0512279,45.6713777]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100010714", "9af13e6a-89ea-4a2f-856b-91b617f473fe"
def T(u,v): return [u,v]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
U0,U1,V0,V1=-16.46,16.46,-9.3,9.3
# unit boundaries west->east: 1011 9.50, 1009 5.33, 1007 5.82, 1005 5.13, 1003 7.06
BOUNDS=[-16.46,-6.96,-1.63,4.19,9.32,16.46]
def build():
    pts,b=footprint(GERS); B=Builder([T(U0,V1),T(U1,V1),T(U1,-18),T(U0,-18)]); g=B.g
    # main walls: west/lower portion 4.2, east (1003/1005) 4.7
    segs={"south":S(U0,V0,U1,V0),"east":S(U1,V0,U1,V1),"north":S(U1,V1,U0,V1),"west":S(U0,V1,U0,V0)}
    B.wall(segs["west"][0],segs["west"][1],4.2,"wall")
    B.wall(segs["east"][0],segs["east"][1],4.7,"wall")
    # south/north walls in two height sections split at u=4.19
    for v,flip in [(V0,False),(V1,True)]:
        a,b2=S(U0,v,4.19,v); B.wall(a,b2,4.2,"wall")
        a,b2=S(4.19,v,U1,v); B.wall(a,b2,4.7,"wall")
    # two-level flat roofs
    for (u0,u1,h) in [(U0,4.19,4.2),(4.19,U1,4.7)]:
        a,bb,c,d=T(u0,V0),T(u1,V0),T(u1,V1),T(u0,V1)
        g.quad("roof",P(a,h),P(bb,h),P(c,h),P(d,h),u=6,v=4,normal=[0,1,0])
    # step flashing between roof levels
    B.wall(T(4.19,V0),T(4.19,V1),4.7,"trim",4.2,0)
    f=segs["south"]
    def at(u): return (u-U0)/(U1-U0)
    # low rustic brick base full width (trim = brick red-brown)
    B.strip(f[0],f[1],0,0.92,"wall",0.07)
    B.strip(f[0],f[1],0.92,1.02,"trim",0.09)
    # projecting CMU common-wall ends between bays
    for u in BOUNDS[1:-1]:
        B.rect(f[0],f[1],at(u),0.42,0,3.55,mat="wall",trim=False,mullions=0)
    # storefront glass + doors per unit (west->east 1011,1009,1007,1005,1003)
    units=[(BOUNDS[i],BOUNDS[i+1]) for i in range(5)]
    for idx,(a,b2) in enumerate(units):
        w=b2-a; ctr=(a+b2)/2
        if idx==3:  # 1005 infilled plywood + small window (text)
            B.rect(f[0],f[1],at(ctr),w-0.7,0.92,3.45,mat="roof",trim=False,mullions=3)
            B.rect(f[0],f[1],at(ctr+1.2),1.3,1.9,3.0,mullions=0)
            continue
        if idx==0:   # 1011 double door centre, glass both sides
            B.rect(f[0],f[1],at(ctr-2.9),3.4,0.92,3.45,mullions=1)
            B.rect(f[0],f[1],at(ctr+2.9),3.4,0.92,3.45,mullions=1)
            B.door(f[0],f[1],at(ctr),w=1.83,h0=0.05,h1=2.75,double=True,transom=True)
        elif idx in (1,2):  # door at west end, two glass panels right
            B.door(f[0],f[1],at(a+1.15),w=0.92,h0=0.05,h1=2.55,transom=True)
            B.rect(f[0],f[1],at(a+3.1),2.2,0.92,3.45,mullions=0)
            if w>5.5: B.rect(f[0],f[1],at(b2-1.35),2.0,0.92,3.45,mullions=0)
        else:  # 1003 central door, glass flanks (east panel infilled in text: roof mat)
            B.rect(f[0],f[1],at(ctr-2.2),2.6,0.92,3.45,mullions=0)
            B.rect(f[0],f[1],at(ctr+2.4),2.4,0.92,3.45,mat="roof",trim=False,mullions=1)
            B.door(f[0],f[1],at(ctr),w=0.92,h0=0.05,h1=2.55,transom=True)
    # covered walkway: projecting flat roof + beam + nine wood posts
    a,bb,c,d=T(U0,-11.62),T(U1,-11.62),T(U1,V0+0.1),T(U0,V0+0.1)
    g.quad("roof",P(a,3.62),P(bb,3.62),P(c,3.78),P(d,3.78),u=8,v=1,normal=[0,1,0])
    B.wall(a,bb,3.62,"trim",3.28,0)  # front beam/fascia
    for i in range(9):
        u=U0+1.2+i*(32.92-2.4)/8
        g.box("trim",[u,1.64,11.35],[0.16,3.28,0.16])
    # roof-top sign frames (blank panels on posts): 1011, 1007, large 1003/1005
    def signframe(ctr,w,h,base):
        for du in (-w/2+0.3,w/2-0.3):
            g.box("accent",[ctr+du,base+0.35,8.6],[0.09,0.9,0.09])
        seg=S(ctr-w/2,V0+0.55,ctr+w/2,V0+0.55)
        B.rect(seg[0],seg[1],0.5,w,base+0.75,base+0.75+h,mat="trim",trim=False,mullions=2)
    signframe((BOUNDS[0]+BOUNDS[1])/2,2.44,1.22,4.2)
    signframe((BOUNDS[2]+BOUNDS[3])/2,2.44,1.22,4.2)
    signframe((BOUNDS[3]+BOUNDS[5])/2,2.84,2.36,4.7)
    # rear (north) doors x3, east infilled window, west slider window
    n=segs["north"]
    for u in (12.5,1.3,-11.7):
        B.door(n[0],n[1],1-at(u),w=0.95,h0=0.05,h1=2.3,transom=False)
    e=segs["east"]; B.rect(e[0],e[1],0.82,1.22,1.7,2.45,mat="roof",trim=True,mullions=0)
    wst=segs["west"]; B.rect(wst[0],wst[1],0.18,1.63,1.85,2.67,mullions=1)
    # free-standing pole sign, SE parking lot (contributing object, blank)
    for du in (-0.55,0,0.55):
        g.box("trim",[14.2+du,2.1,17.5],[0.14,4.2,0.14])
    seg=S(12.7,-17.5,15.7,-17.5)
    B.rect(seg[0],seg[1],0.5,3.0,4.2,5.9,mat="trim",trim=False,mullions=0)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Westgate Village Shopping Center",GERS,B,
        [0.72,0.58,0.50,1],[0.45,0.43,0.41,1],[0.20,0.26,0.30,1],
        4.7,7.05,"Manual bespoke from nomination S7 via Bozeman WebLink (NPS PDFs Unknown Asset); MAJOR footprint mismatch: Overture 6.8x21.7m slice vs evidence 32.9x18.6m; heights estimated.",
        texture="ashlar")
