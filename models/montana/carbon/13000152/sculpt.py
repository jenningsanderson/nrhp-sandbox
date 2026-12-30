#!/usr/bin/env python3
"""MANUAL bespoke: Kose Hall (13000152), 1907/1910. TEXT ONLY:
Photos PDF is NPS not-yet-digitized placeholder (1p, verified) - labelled.
Read S7 narrative. Evidence: 2-story sandstone Western Commercial (E half)
+ 1-story sandstone addition (W half, concrete-block front), faces N to
Broadway, flat asphalt roofs, stepped parapets with embedded brick
chimneys E/W, front projecting cornice + belt course, 2 partially infilled
upper front windows (small 1/1), 4 ground front openings infilled T&G wood
on low fieldstone wall, addition entry E side of its facade + 2 plate
windows + purple/clear prism-glass transom, full-width open-air porch shed
roof on square wood posts (1970s), rear upper windows/door + exterior
stair/landing + vestibule, side windows near S end, no W addition windows.
Footprint OSM rectangle 14.5x18.7m; depth may include porch/rear storage
(noncontributing 1998, not modeled) - flagged. Overture height 5.56m too
low for 2 stories+parapet, rejected. Plan x=east,y=north, front y=+9.35."""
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
 {'gersId':'90d07447-c9ea-4490-8c8d-f08a84ff5722','version':2,
  'outline':[[-109.008207,45.142664],[-109.008023,45.142662],[-109.00802,45.142831],[-109.008203,45.142833],[-109.008207,45.142664]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="13000152","90d07447-c9ea-4490-8c8d-f08a84ff5722"
MAIN_H=7.6; ADD_H=4.35; XF=7.2; YF=9.35; YR=-9.35
def build():
    pts,b=footprint(GERS); B=Builder(pts)
    # east 2-story block x 0..7.2 ; west 1-story addition x -7.2..0
    for (x0,x1,h) in [(0,XF,MAIN_H),(-XF,0,ADD_H)]:
        for a,bb in [([x0,YF],[x1,YF]),([x1,YF],[x1,YR]),([x1,YR],[x0,YR]),([x0,YR],[x0,YF])]:
            B.wall(a,bb,h,"wall",0,0)
        B.g.quad("roof",P([x0+0.15,YF-0.15],h-0.12),P([x1-0.15,YF-0.15],h-0.12),
                 P([x1-0.15,YR+0.15],h-0.12),P([x0+0.15,YR+0.15],h-0.12),
                 u=4,v=5,normal=[0,1,0])
        # parapet cap strips front/rear
        B.strip([x0,YF],[x1,YF],h-0.25,h,"trim",0.09)
        B.strip([x1,YR],[x0,YR],h-0.25,h,"trim",0.09)
    # stepped parapets on E/W elevations of main block (front high -> rear)
    for x,sgn in [(XF,1),(0,-1)]:
        for (y0,y1,h) in [(YF,3.5,8.05),(3.5,-3.0,7.6),(-3.0,YR,7.15)]:
            B.wall([x,y0],[x,y1],h,"wall",MAIN_H-0.7,0.06*sgn if False else 0)
            B.strip([x,y0],[x,y1],h-0.18,h,"trim",0.07)
    # embedded brick chimneys E/W (accent)
    for x in (XF-0.15,0.15):
        B.box("accent",x-0.32,x+0.32,-0.4,0.4,5.2,8.25)
        B.box("trim",x-0.42,x+0.42,-0.5,0.5,8.12,8.25)
    # front main: cornice + belt course
    a,bb=[0,YF],[XF,YF]
    B.strip(a,bb,7.05,7.35,"trim",0.22); B.strip(a,bb,4.35,4.6,"trim",0.16)
    def at(x): return x/XF
    # upper: 2 partially infilled openings, small 1/1 centred
    for x in (2.0,5.2):
        B.rect(a,bb,at(x),1.45,5.2,6.9,mat="accent",trim=False,mullions=0)
        B.rect(a,bb,at(x),0.8,5.55,6.7,mat="trim",mullions=0)
    # ground: 4 infilled T&G openings on low fieldstone wall + concrete posts
    B.strip(a,bb,0,0.85,"wall",0.14); B.strip(a,bb,0.85,0.98,"trim",0.18)
    for x in (1.15,2.95,4.75,6.35):
        B.rect(a,bb,at(x),1.35,0.98,3.1,mat="accent",trim=False,mullions=2)
    for x in (0.25,3.85,7.0):
        B.rect(a,bb,at(x),0.32,0,3.7,mat="trim",trim=False,mullions=0)
    # addition front: concrete-block panel, entry E, 2 plate windows, prism transom
    a,bb=[-XF,YF],[0,YF]
    B.wall(a,bb,ADD_H,"trim",0,0.04)
    def ata(x): return (x+XF)/XF
    B.door(a,bb,ata(-1.15),w=1.05,h0=0.12,h1=2.75,double=False,transom=True)
    for x in (-5.6,-3.55):
        B.rect(a,bb,ata(x),1.75,0.85,3.15,mullions=1)
    # prism glass transom: segmented purple/clear (accent/trim alternating)
    for i in range(12):
        x=-6.9+i*0.58
        B.rect(a,bb,ata(x+0.29),0.52,3.35,3.92,
               mat="accent" if i%2 else "trim",trim=False,mullions=0)
    # full-width porch: shed roof + square posts + beam (1970s, text)
    B.g.quad("roof",P([-XF-0.2,YF],3.28),P([XF+0.2,YF],3.28),
             P([XF+0.2,YF+1.85],2.82),P([-XF-0.2,YF+1.85],2.82),u=8,v=1)
    B.box("accent",-XF-0.1,XF+0.1,YF+1.68,YF+1.86,2.6,2.86)
    for i in range(7):
        x=-6.9+i*2.3
        B.column(x,YF+1.72,0,2.68,r=0.13,mat="accent",square=True)
    # east elevation: 2 openings near S end (upper small 1/1 + ground)
    a,bb=[XF,YF],[XF,YR]
    for t,h0,h1 in [(0.82,5.3,6.7),(0.82,1.4,3.1),(0.68,5.3,6.7)]:
        B.rect(a,bb,t,0.95,h0,h1,mullions=0)
    # west elevation of main above addition roof; addition west blank (text)
    a,bb=[0,YR],[0,YF]
    for t in (0.16,0.30): B.rect(a,bb,t,0.95,5.3,6.7,mullions=0)
    # rear main: upper windows + central door, stair/landing, vestibule
    a,bb=[XF,YR],[0,YR]
    def atr(x): return (XF-x)/XF
    for x in (1.8,5.4):
        B.rect(a,bb,atr(x),1.45,5.15,6.9,mat="trim",trim=False,mullions=0)
        B.rect(a,bb,atr(x),0.85,5.5,6.7,mat="accent",mullions=0)
    B.door(a,bb,atr(3.6),w=1.0,h0=4.35,h1=6.6,double=False,transom=True)
    B.box("accent",2.7,4.5,YR-1.15,YR,4.18,4.38)                    # landing
    for i in range(7):                                              # exterior stair
        B.box("accent",4.5+i*0.34,4.86+i*0.34,YR-1.1,YR-0.15,
              3.85-i*0.55,4.05-i*0.55)
    for x in (2.85,4.35): B.column(x,YR-1.0,0,4.2,r=0.1,mat="accent",square=True)
    B.box("wall",2.55,4.65,YR-1.25,YR,0,3.15)                       # vestibule
    B.rect([2.55,YR-1.25],[4.65,YR-1.25],0.5,0.95,0.1,2.3,mat="accent",mullions=0)
    B.rect(a,bb,atr(1.15),0.95,1.5,3.0,mat="accent",mullions=0)     # infilled window
    # rear addition: central infilled door + flanking infilled windows
    a,bb=[0,YR],[-XF,YR]
    def atra(x): return (0-x)/XF
    B.rect(a,bb,atra(-3.6),1.05,0.1,2.85,mat="accent",mullions=0)
    for x in (-5.7,-1.5): B.rect(a,bb,atra(x),1.25,1.3,2.9,mat="accent",mullions=0)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Kose Hall",GERS,B,[0.76,0.64,0.47,1],[0.30,0.29,0.28,1],
      [0.25,0.20,0.16,1],MAIN_H,8.25,
      "Manual bespoke TEXT ONLY (Photos PDF NPS placeholder). Sandstone 2-story E half parapet 7.6m + 1-story W addition 4.35m, stepped parapets/chimneys to 8.25m, cornice/belt, infilled openings, prism transom, full-width porch. Overture height 5.56m rejected; footprint depth may include porch/storage (flagged). No generator/textures.",
      texture="stone")
