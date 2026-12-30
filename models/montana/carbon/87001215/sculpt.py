#!/usr/bin/env python3
"""MANUAL bespoke: Bridger Coal Company House (87001215), Bridger.
Read text + Photos p.1 (caption p.2: looking N, Feb 1987).
Evidence: 1-story hipped-roof four-square, central brick chimney, front
porch spans south facade, wooden floor, turned posts, symmetrical central
door flanked by 1/1 double-hung windows, two 1/1 windows in east and west
elevations, small shed-roofed rear addition, uncoursed sandstone foundation,
novelty siding w/ corner+fascia boards, wood-shingle roof.
Photo p.1: steep pyramidal hip, low hipped porch roof, 5 turned posts,
raised porch deck w/ centre steps, door slightly right of centre w/ screen,
tall front windows, west side window visible, chimney near ridge centre,
light-painted siding, dark shingles.
Footprint 10.88x7.82m axis-aligned; interpreted main box y[-1.95,3.88]
(porch y[-3.88,-1.95] inside footprint). Eave 3.9m (Overture height 3.83),
ridge 6.85m, chimney 7.1m (manifest total 7.08).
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
 {'gersId':'078da921-1761-43a1-8e0f-a0eff1f52202','version':4,
  'outline':[[-108.9174656,45.2960678],[-108.9174646,45.295998],[-108.9173266,45.295999],[-108.9173276,45.2960688],[-108.9174656,45.2960678]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001215", "078da921-1761-43a1-8e0f-a0eff1f52202"
EAVE=3.9; RIDGE=6.7

def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    x0,x1,y0,y1=-5.4,5.4,-1.95,3.88
    faces={"S":([x0,y0],[x1,y0]),"E":([x1,y0],[x1,y1]),"N":([x1,y1],[x0,y1]),"W":([x0,y1],[x0,y0])}
    for a,bb in faces.values():
        B.wall(a,bb,EAVE,"wall")
        B.strip(a,bb,0,0.55,"trim",0.07)          # sandstone foundation (light approx)
        B.strip(a,bb,EAVE-0.32,EAVE-0.05,"trim",0.06)  # fascia/frieze
    for x in (x0,x1):  # corner boards S corners
        B.rect(faces["S"][0],faces["S"][1],0.012 if x<0 else 0.988,0.22,0.55,EAVE-0.3,mat="trim",trim=False,mullions=0)
    B.hip(x0,x1,y0,y1,EAVE,6.85,inset=3.55,mat="roof",over=0.38)
    B.box("roof",-0.26,0.46,0.64,1.36,5.9,7.1); B.box("trim",-0.34,0.54,0.56,1.44,7.0,7.12)
    def W(face,at,w,h0,h1,**kw):
        a,bb=faces[face]; L=math.hypot(bb[0]-a[0],bb[1]-a[1])
        d=abs(at-a[0]) if abs(bb[0]-a[0])>abs(bb[1]-a[1]) else abs(at-a[1])
        B.rect(a,bb,d/L,w,h0,h1,**kw)
    # south front: window-door-window (door x=0.55 per photo)
    W("S",-2.9,0.95,1.0,3.0,mullions=0); W("S",3.4,0.95,1.0,3.0,mullions=0)
    a,bb=faces["S"]; B.door(a,bb,(0.55-x0)/(x1-x0),w=1.05,h0=0.62,h1=2.85,transom=False)
    # east/west: two windows each (text)
    for f in ("E","W"):
        for y in (0.2,2.6): W(f,y,0.9,1.05,2.95,mullions=0)
    # north: two windows + rear door
    W("N",3.0,0.95,1.05,2.95,mullions=0)  # west N window covered by rear addition
    a,bb=faces["N"]; B.door(a,bb,(x1-0.3)/(x1-x0),w=0.95,h0=0.45,h1=2.6,transom=False)
    # shed-roofed rear addition (protrudes N beyond footprint - flagged)
    B.box("wall",-4.6,-1.2,y1,y1+1.7,0,2.55)
    # shed roof slab sloping down north
    g.quad("roof",P([-4.85,y1-0.1],3.05),P([-0.95,y1-0.1],3.05),P([-0.95,y1+1.95],2.5),P([-4.85,y1+1.95],2.5),u=3,v=1)
    seg=([-4.6,y1+1.7],[-1.2,y1+1.7])
    B.rect(seg[0],seg[1],0.5,0.9,1.1,2.25,mullions=0)
    # PORCH: deck, turned posts (5), low hipped roof, steps, rail-less (photo)
    B.box("trim",x0-0.05,x1+0.05,-3.95,y0,0,0.62)                 # raised deck/foundation
    B.box("trim",x0-0.02,x1+0.02,-3.92,y0+0.02,0.62,0.70)         # wooden floor edge
    for x in (-5.15,-2.6,0.0,2.6,5.15):
        B.column(x,-3.72,0.70,2.95,r=0.09)
        B.g.cylinder("trim",[x,1.75,3.72],0.115,0.38,segments=10)   # turned bulge approx
    # porch hip roof: front slope + side slopes, top edge against wall
    g.quad("roof",P([x0-0.35,-4.15],2.95),P([x1+0.35,-4.15],2.95),P([x1+0.1,y0+0.25],3.38),P([x0-0.1,y0+0.25],3.38),u=6,v=1)
    for sx in (x0-0.35,x1+0.35):
        g.triangle("roof",P([sx,-4.15],2.95),P([sx*0.98,y0+0.25],3.38),P([sx,y0-0.1],2.95))
    B.box("trim",x0-0.3,x1+0.3,-4.18,-4.02,2.78,2.95)              # porch fascia beam
    a,bb=([x0,-3.95],[x1,-3.95]); B.steps(a,bb,(0.55-x0)/(x1-x0),w=1.7,top=0.62,n=3)
    return B

if __name__=="__main__":
    B=build()
    write_model(REF,"Bridger Coal Company House",GERS,B,[0.93,0.90,0.84,1],[0.32,0.28,0.24,1],
      [0.18,0.22,0.25,1],EAVE,7.1,
      "Manual bespoke from text + Photos p.1 viewed (looking N). 1-story hip-roof box bungalow, "
      "novelty siding, steep hip ridge 6.85m eave 3.9m (Overture 3.83), central brick chimney 7.1m, "
      "full-length south porch w/ 5 turned posts, raised deck, window-door-window front, 2 windows "
      "E/W, shed rear addition. Porch inside footprint; rear addition protrudes N (flagged). "
      "No generator, no photo textures.",texture="clapboard")
