#!/usr/bin/env python3
"""MANUAL bespoke: Malmborg School (81000349), 1906, Gallatin County.
Read S7 (form 19/20c) + Photos p.1 (1906, bell tower intact, clapboard,
open Doric porch) and p.3 (1979 from south: stuccoed, tower removed,
porch enclosed). MODEL EPOCH = nomination era (1979), per text alterations:
clapboard stuccoed over, corbelled chimney truncated, porch enclosed,
bell tower removed, 1940s NW shed addition, concrete foundation.
Evidence: one-story detached frame OCTAGONAL building, octagonal
pyramidal roof, windows 2 SW / 3 S / 1 SE (grouped, white trim p.3),
shed-roof addition projecting west wall (1 window), entry east face
originally open porch on wooden Doric columns on high plinths, now
enclosed (square window on its south face p.3), brick chimney NW slope,
thin metal flue over west addition (p.3).
Footprint Overture/OSM w338036586 octagon-ish 11.2x10.4m merging porch
and west addition into outline; Overture height 2.59m is below window
heads in photo -- overridden to eave 3.4m. Provisional join flagged.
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
 {'gersId':'d3b7f0b6-30c4-45a5-9797-5b74efc852a9','version':2,
  'outline':[[-110.8372959,45.6712315],[-110.8373469,45.6712315],[-110.837395,45.6712145],[-110.8374026,45.6711864],[-110.8373957,45.6711582],[-110.8373638,45.6711377],[-110.8372913,45.6711377],[-110.8372583,45.6711715],[-110.8372583,45.6712128],[-110.8372959,45.6712315]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "81000349", "d3b7f0b6-30c4-45a5-9797-5b74efc852a9"
def build():
    pts,b = footprint(GERS); B=Builder(pts); g=B.g
    # edge heights: 0 N,1 NW,2 W-add,3 W-add,4 SW,5 S,6 SE,7 E-porch,8 NE
    H=[3.4,3.4,2.85,2.85,3.4,3.4,3.4,2.9,3.4]
    for i in range(len(pts)):
        a,bb=pts[i],pts[(i+1)%len(pts)]
        B.wall(a,bb,0.32,"roof",0,0.05)
        B.wall(a,bb,H[i],"wall",0.32,0)
        B.strip(a,bb,H[i]-0.18,H[i],"trim",0.17)   # white eave fascia (p.3)
    # octagonal pyramidal roof over main octagon, truncated flat cap
    # (bell tower removed); overhang ring -> cap ring
    octagon=[[2.94,-5.2],[5.05,-2.15],[5.05,2.7],[2.58,5.17],[-1.38,5.17],
             [-4.25,2.95],[-4.65,-0.55],[-2.7,-5.2]]
    cx=sum(p[0] for p in octagon)/8; cy=sum(p[1] for p in octagon)/8
    eave=[[cx+(p[0]-cx)*1.08, cy+(p[1]-cy)*1.08] for p in octagon]
    cap=[[cx+(p[0]-cx)*0.12, cy+(p[1]-cy)*0.12] for p in octagon]
    for i in range(8):
        B.roof_quad("roof",(eave[i],3.58),(eave[(i+1)%8],3.58),(cap[(i+1)%8],6.4), (cap[i],6.4))
    for i in range(8):
        g.triangle("roof",P([cx,cy],6.43),P(cap[i],6.43),P(cap[(i+1)%8],6.43))
    # west shed addition roof + east enclosed-porch flat roof
    # additions protrude beyond simplified footprint outline (photo p.3 proportions)
    for a,bb in [([-6.9,-2.6],[-4.55,-2.6]),([-6.9,1.3],[-6.9,-2.6]),([-4.55,1.3],[-6.9,1.3])]:
        B.wall(a,bb,2.72,"wall",0,0)
    B.roof_quad("roof",([-4.55,1.55],3.3),([-4.55,-2.85],3.3),([-7.15,-2.85],2.66),([-7.15,1.55],2.66))
    B.rect([-6.9,-2.6],[-4.55,-2.6],0.5,0.9,0.95,2.35,mullions=1)
    for a,bb in [([6.3,-1.5],[4.7,-1.5]),([6.3,1.7],[6.3,-1.5])]:
        B.wall(a,bb,2.9,"wall",0,0)
    B.roof_quad("roof",([4.55,-1.75],2.98),([6.55,-1.75],2.98),([6.55,1.95],2.98),([4.55,1.95],2.98))
    B.rect([6.3,-1.5],[4.7,-1.5],0.5,0.95,1.15,2.35,mullions=1)
    # windows: S3 grouped, SW2, SE1 (text), W addition 1, porch square 1
    def win(i,t,w=0.98):
        B.poly(pts[i],pts[(i+1)%len(pts)],t,w+0.30,[(-.5,0.84),(.5,0.84),(.5,2.96),(-.5,2.96)],"trim",0.05)
        B.rect(pts[i],pts[(i+1)%len(pts)],t,w,0.95,2.85,mullions=1)
    for t in (0.24,0.50,0.76): win(5,t)
    for t in (0.30,0.70): win(4,t,w=0.95)
    win(6,0.5,w=0.95); win(3,0.5,w=0.9)
    B.rect(pts[7],pts[8],0.28,0.95,1.15,2.35,mullions=1)   # enclosed porch window (S part of E face)
    B.door(pts[7],pts[8],0.72,w=0.95,h0=0.15,h1=2.35,transom=False)  # east entry
    B.steps(pts[7],pts[8],0.72,w=1.5,top=0.32,n=2)
    # truncated brick chimney NW slope + thin flue over west addition
    g.box("accent",[-2.55,5.55,-2.75],[0.68,3.1,0.68]); g.box("trim",[-2.55,7.12,-2.75],[0.84,0.14,0.84])
    g.cylinder("accent",[-5.6,2.7,0.75],0.09,1.9,segments=8)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Malmborg School",GERS,B,
      [0.72,0.66,0.58,1],[0.25,0.22,0.20,1],[0.30,0.24,0.20,1],3.4,7.19,
      "Manual bespoke, nomination-era epoch (1979 photo): stucco over clapboard, bell tower removed (1906 photo shows it), porch enclosed, west shed addition. Eave 3.4m roof cap 6.4m chimney 7.19m by photo; Overture height 2.59m overridden. No generator, no photo textures.",
      texture="stucco")
