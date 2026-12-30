#!/usr/bin/env python3
"""MANUAL bespoke: Polson Feed Mill (80002423), warehouse pre-1910, mill addition pre-1927.
Read S7 + Photos pp.1,3,5 (captions 2,4,6: looking west/east side, looking
southeast, side looking east). Evidence: wood-frame, 1x8 shiplap, multiple
sides and SIX roof levels, wood-shingle roofing; originally long 1-story grain
warehouse w/ false front; 2-story eastern addition for feed mill; small
shed-roofed addition abutting it; concrete piers; wall height 9ft (2.75m),
26ft (7.9m) main hopper area; office north squared false front to roof top,
2 large windows + centred door north, large window east; north grain-dump
2 windows, north elevator upper small window; east main 2 windows+door, upper
3 windows above hopper; south main sliding door 9x9ft + 9x9 dock, south grain
dump doors 9x12ft; east grain-dump window 2.5ft above floor; single stack
chimney NE office roof. Photos: tall central hopper block w/ monitor/cupola
band windows, low gabled wings, boarded openings, false-front north block.
Footprint OSM stepped polygon 31x25m (NE arm + SW arm, NW quadrant empty):
internal block divisions inferred from text/photos within polygon, flagged.
Eave (low wall) 2.75m, total hopper ridge 7.9m (text); Overture 4.43m is
ML average, not used for either."""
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
 {'gersId':'a2b9415b-37a3-4dba-8197-89148aba6858','version':2,
  'outline':[[-114.1622398,47.6911985],[-114.1622408,47.6910865],[-114.1624508,47.6910875],[-114.1624508,47.6909705],[-114.1622418,47.6909695],[-114.1622418,47.6910365],[-114.1620348,47.6910355],[-114.1620338,47.6911985],[-114.1622398,47.6911985]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002423", "a2b9415b-37a3-4dba-8197-89148aba6858"
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    def panel(seg,t,w,h0,h1,mat,off=0.08):
        B.poly(seg[0],seg[1],t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def block(x0,x1,y0,y1,h,roof,top):
        faces={"n":([x0,y1],[x1,y1]),"s":([x1,y0],[x0,y0]),
               "e":([x1,y0],[x1,y1]),"w":([x0,y1],[x0,y0])}
        for seg in faces.values():
            B.wall(seg[0],seg[1],h,"wall")
            B.strip(seg[0],seg[1],0,0.35,"trim",0.05)      # concrete pier base line
        if roof=="gable-y": B.gable(x0,x1,y0,y1,h,top,axis="y",over=0.28)
        elif roof=="gable-x": B.gable(x0,x1,y0,y1,h,top,axis="x",over=0.28)
        elif roof=="shed-e":  # slopes down to east
            g.quad("roof",P([x0-0.2,y0-0.2],top),P([x0-0.2,y1+0.2],top),
                   P([x1+0.3,y1+0.2],h),P([x1+0.3,y0-0.2],h),u=3,v=3)
        elif roof=="shed-s":
            g.quad("roof",P([x1+0.2,y1+0.2],top),P([x0-0.2,y1+0.2],top),
                   P([x0-0.2,y0-0.3],h),P([x1+0.2,y0-0.3],h),u=3,v=3)
        return faces
    def win(seg,t,w=1.0,h0=1.1,h1=2.3,boarded=False):
        if boarded: panel(seg,t,w,h0,h1,"trim",0.08)
        else: B.rect(seg[0],seg[1],t,w,h0,h1,mullions=0)
    # 1 original warehouse, west strip of SW arm: long N-S, gable ridge N-S
    f=block(-16.6,-8.2,-11.9,0.6,2.75,"gable-y",4.85)
    win(f["w"],0.22,1.5,1.0,2.35,boarded=True); win(f["w"],0.55,1.9,1.0,2.35,boarded=True)
    B.door(f["w"][0],f["w"][1],0.86,w=1.05,h0=0.1,h1=2.35,transom=False)
    panel(f["s"],0.5,2.75,0.08,2.72,"accent",0.09)         # south sliding door 9x9
    B.box("trim",-14.6,-10.2,-13.15,-11.9,0,0.55)         # loading dock
    win(f["n"],0.35); win(f["n"],0.7,boarded=True)
    # 2 south-central wing of SW arm
    f=block(-8.2,-0.8,-11.9,-3.9,2.75,"gable-x",4.35)
    panel(f["s"],0.45,2.4,0.1,2.6,"accent",0.09); win(f["s"],0.82,boarded=True)
    win(f["e"],0.5,boarded=True)
    # 3 tall hopper/elevator block, centre-east (26ft)
    f=block(0.5,10.5,-0.5,9.5,5.55,"gable-y",7.05)
    win(f["e"],0.72,1.0,4.55,5.45)                          # small high east window (photo p.1)
    for t in (0.30,0.42,0.54): win(f["e"],t,0.85,3.85,5.0)  # 3 windows above hopper
    win(f["n"],0.5,0.85,4.45,5.3)                           # north elevator upper
    win(f["w"],0.45,1.2,1.2,2.5,boarded=True)
    # monitor/cupola w/ band windows on ridge (photos pp.3,5)
    B.box("wall",3.9,6.4,2.6,6.2,6.55,7.45)
    B.gable(3.9,6.4,2.6,6.2,7.45,7.92,axis="y",over=0.18)
    seg=([3.9,6.2],[3.9,2.6])
    B.c=(12,4.4)
    for t in (0.22,0.42,0.62,0.82): panel(seg,t,0.55,6.82,7.32,"accent",0.08)
    B.c=(sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts))
    # 4 office north block, squared false front to roof top
    f=block(-0.8,8.0,8.0,13.0,4.35,"shed-s",5.15)
    B.wall([-0.8,13.0],[8.0,13.0],6.0,"wall",4.35,0.03)    # false front extension
    B.strip([-0.8,13.0],[8.0,13.0],5.78,6.0,"trim",0.10)
    win(f["n"],0.24,1.55,0.95,2.85); win(f["n"],0.76,1.55,0.95,2.85)
    B.door(f["n"][0],f["n"][1],0.5,w=1.1,h0=0.12,h1=2.75,transom=True)
    win(f["e"],0.5,1.55,0.95,2.85)                         # east office large window
    c=[7.0,11.6]; g.cylinder("accent",[c[0],5.0,-c[1]],0.16,1.5,segments=10)  # stack chimney
    # 5 grain-dump gabled addition, south of tall block
    f=block(2.5,9.5,-4.8,-0.5,3.25,"gable-y",5.25)
    panel(f["s"],0.5,2.75,0.05,3.62,"accent",0.10)         # 9x12 grain-dump doors
    panel(f["s"],0.5,0.09,0.05,3.62,"trim",0.13)
    win(f["e"],0.5,0.95,1.15,2.25)                         # east window 2.5ft above floor
    win(f["w"],0.5,boarded=True)
    # 6 shed-roofed addition east of mill
    f=block(10.5,14.2,-4.8,5.0,3.0,"shed-e",4.15)
    win(f["e"],0.28); win(f["e"],0.72,boarded=True)
    B.door(f["e"][0],f["e"][1],0.5,w=1.05,h0=0.1,h1=2.45,transom=False)
    # 7 north-east low wing (grain dump north windows)
    f=block(8.0,14.2,5.0,13.0,2.95,"gable-x",4.7)
    win(f["n"],0.32); win(f["n"],0.68,boarded=True)
    win(f["e"],0.35); B.door(f["e"][0],f["e"][1],0.75,w=1.05,h0=0.1,h1=2.45,transom=False)
    # connecting links inside polygon (centre + south-centre gaps in iter1)
    f=block(-0.9,2.0,0.6,8.0,2.9,"gable-y",4.55); win(f["w"],0.5,boarded=True)
    f=block(-0.8,2.5,-4.8,-0.5,2.9,"gable-x",4.35); win(f["s"],0.5,boarded=True)
    # concrete piers along west warehouse (every ~10ft, text)
    for y in (-11,-8,-5,-2,0.2):
        B.box("trim",-16.95,-16.55,y-0.28,y+0.28,0,0.55)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Polson Feed Mill",GERS,B,
      [0.74,0.66,0.54,1],[0.33,0.30,0.28,1],[0.25,0.22,0.20,1],2.75,7.92,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Shiplap wood-frame complex, six roof levels: west warehouse (9ft wall), south wing, tall hopper block 26ft/7.92m w/ monitor band windows, north office squared false front w/ door+2 large windows, grain-dump gabled addition w/ 9x12 south doors, shed east addition, NE wing; south sliding door+dock, boarded openings, stack chimney. Stepped OSM footprint internal divisions inferred (flagged). No generator, no photo textures.",
      texture="clapboard")
