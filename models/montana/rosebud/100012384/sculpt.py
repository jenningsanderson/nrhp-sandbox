#!/usr/bin/env python3
"""MANUAL bespoke: Shy Brothers Mercantile (100012384), Ashland, built 1910.
NPS Text/Photos PDFs return 'Unknown Asset' placeholder (not digitized);
sculpted from Montana Historical Society photo (news.mt.gov,
Shy-Bros-Mercantile-Ashland.jpg, viewed) + Overture footprint + listing
facts (104 Main St, listed 2025-12-22, longest-operating business).
Photo evidence: two-story white-painted masonry (concrete-block/brick)
commercial block, flat roof behind parapet, bracketed/stepped cornice on
the street front only, flat projecting storefront canopy, recessed door
left-of-centre, large display window right, smaller window left, one
four-pane upper front window right of a projecting sign panel, four tall
narrow upper windows on the SE side, blank SE ground floor, low lean-to
addition at rear SE. Principal facade = SW short edge (Main St frontage,
8.9m), depth 18.9m NE; SE long side is the photo side. Heights estimated
from two-story proportion: parapet 7.1m, cornice cap 7.45m (Overture ML
3.8m rejected as one-story under-read). Sign lettering omitted (blank panel).
Local: u NW->SE along front, v SW->NE inward, origin front centre.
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
 {'gersId':'c15669ce-3b4f-4bde-b02b-4c74eeb53f50','version':2,
  'outline':[[-106.2627612,45.5900815],[-106.2628515,45.5901315],[-106.2630035,45.5899974],[-106.2629133,45.5899473],[-106.2627612,45.5900815]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100012384", "c15669ce-3b4f-4bde-b02b-4c74eeb53f50"
EU=(0.781,-0.625); EV=(0.625,0.781); ORIGIN=(-5.9,-7.4)
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
U0,U1,V1=-4.48,4.48,18.9; PAR=7.1
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    faces={"front":S(U0,0,U1,0),"se":S(U1,0,U1,V1),"rear":S(U1,V1,U0,V1),"nw":S(U0,V1,U0,0)}
    for name,seg in faces.items():
        B.wall(seg[0],seg[1],PAR,"wall")
        B.strip(seg[0],seg[1],0,0.45,"trim",0.05)
    # flat roof behind parapet
    a,bb,c,d=T(U0,0),T(U1,0),T(U1,V1),T(U0,V1)
    g.quad("roof",P(a,6.85),P(bb,6.85),P(c,6.85),P(d,6.85),u=4,v=6,normal=[0,1,0])
    f=faces["front"]
    # stepped/bracketed cornice, front only (photo), plain cap on sides
    for h0,h1,off in [(6.55,6.8,0.14),(6.8,7.05,0.26),(7.05,7.45,0.18)]:
        B.strip(f[0],f[1],h0,h1,"trim",off)
    for i in range(11):  # cornice brackets
        B.rect(f[0],f[1],(i+0.5)/11,0.22,6.35,6.8,mat="trim",trim=False,mullions=0)
    for name in ("se","nw","rear"):
        B.strip(faces[name][0],faces[name][1],6.9,7.1,"trim",0.12)
    def at(u): return (u-U0)/(U1-U0)
    # upper front: four-pane window right; projecting blank sign panel left
    B.rect(f[0],f[1],at(1.9),1.7,4.45,6.15,mullions=1)
    B.rect(f[0],f[1],at(-2.6),2.3,4.7,6.1,mat="accent",trim=True,mullions=0)
    # storefront: display window right, door left-of-centre, small window left
    B.rect(f[0],f[1],at(2.3),3.1,0.55,2.95,mullions=2)
    B.door(f[0],f[1],at(-0.9),w=1.05,h0=0.1,h1=2.6,transom=False)
    B.rect(f[0],f[1],at(-3.3),1.5,0.8,2.7,mullions=1)
    B.strip(f[0],f[1],3.05,3.3,"trim",0.08)  # storefront band under canopy
    # flat projecting canopy (photo), thin slab + edge fascia, no posts seen
    a,bb,c,d=T(U0+0.2,-1.7),T(U1-0.1,-1.7),T(U1-0.1,0.05),T(U0+0.2,0.05)
    g.quad("roof",P(a,3.32),P(bb,3.32),P(c,3.42),P(d,3.42),u=4,v=1,normal=[0,1,0])
    B.wall(a,bb,3.32,"trim",3.05,0)
    # SE side: four tall narrow upper windows toward front, blank ground
    se=faces["se"]
    for v in (2.6,5.4,8.2,11.0):
        B.rect(se[0],se[1],v/V1,0.95,4.55,6.25,mullions=0)
    # rear SE lean-to addition (photo, white, low)
    for seg in [S(U1,13.2,U1+1.3,13.2),S(U1+1.3,13.2,U1+1.3,18.4),S(U1+1.3,18.4,U1,18.4)]:
        B.wall(seg[0],seg[1],2.4,"wall")
    a,bb,c,d=T(U1,13.2),T(U1+1.35,13.2),T(U1+1.35,18.45),T(U1,18.45)
    g.quad("roof",P(a,2.65),P(bb,2.4),P(c,2.4),P(d,2.65),u=1,v=3)
    # NW side + rear: inferred sparse openings (unseen, flagged)
    nw=faces["nw"]
    for v in (4.0,9.0):
        B.rect(nw[0],nw[1],1-v/V1,0.95,4.55,6.25,mullions=0)
    r=faces["rear"]
    B.door(r[0],r[1],0.35,w=1.0,h0=0.1,h1=2.4,transom=False)
    B.rect(r[0],r[1],0.7,1.1,3.2,5.0,mullions=0)
    # small rear chimney/vent seen on SE roofline in photo
    cx,cy=T(3.4,15.5); B.chimney(cx,cy,6.8,7.7,w=0.45,mat="wall")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Shy Brothers Mercantile",GERS,B,
        [0.88,0.86,0.80,1],[0.42,0.40,0.38,1],[0.16,0.20,0.30,1],
        7.1,7.45,"Manual bespoke from MHS photo (NPS PDFs Unknown Asset placeholder); footprint Overture 8.9x18.9m, SW Main St front; parapet estimated two-story proportion, Overture ML 3.8m rejected.",
        texture="ashlar")
