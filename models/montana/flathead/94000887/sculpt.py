#!/usr/bin/env python3
"""MANUAL bespoke: Gibson--Lebert House (94000887), Kalispell, 461 E California.
Read S7 + Photos pp.1,3,5,7. One-story Craftsman frame, narrow clapboard,
side-gable composition roof, wide eaves/exposed rafter tails/knee braces,
full-width south porch on large square columns, huge front gable dormer
(band of four 12/1, low shingled balcony), rear shed dormer, square 3-window
bays E/W with shed roofs, flared partially-exposed brick chimney west,
argillite foundation, picture windows + 12/1 flanking front door.
Footprint 15x18m rotated ~9deg; model main+porch+rear screened porch
~12.6x13.7m placed on south portion (extra footprint depth = rear
porch/yard ML overreach, flagged). Overture eave 5.45/total 9.6 rejected
for 1-story house; photo-proportion eave 4.0/ridge 7.6.
Local: x east along front, y north; rotated +9.3deg to footprint front edge.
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'223e1a86-718f-4444-b60e-adbf084c0cd5','version':2,
  'outline':[[-114.310251,48.206281],[-114.310286,48.206426],[-114.310403,48.206413],[-114.310398,48.206391],[-114.310454,48.206385],[-114.310424,48.206262],[-114.310251,48.206281]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "94000887", "223e1a86-718f-4444-b60e-adbf084c0cd5"
EAVE, RIDGE = 4.0, 7.6

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def walls(x0,x1,y0,y1,h0,h1,mat="wall"):
        ref=[(x0+x1)/2,(y0+y1)/2]
        for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
            B.wall(a,b,h1,mat,h0,0.0,ref)
        return ref
    # foundation (argillite, roof-dark) + main block
    walls(-6,6,-3.5,5.5,0,0.7,"roof")
    refM = walls(-6,6,-3.5,5.5,0.7,EAVE)
    # shingle band above first-floor windows (text)
    for a,b in [([-6,-3.5],[6,-3.5]),([6,-3.5],[6,5.5]),([6,5.5],[-6,5.5]),([-6,5.5],[-6,-3.5])]:
        B.strip(a,b,3.35,EAVE,"roof",0.05,refM)
    # side-gable roof, wide overhang, ridge along x at y=1
    g.quad("roof",P([-6.8,-4.3],EAVE),P([6.8,-4.3],EAVE),P([6.8,1],RIDGE),P([-6.8,1],RIDGE),u=5,v=2)
    g.quad("roof",P([6.8,6.3],EAVE),P([-6.8,6.3],EAVE),P([-6.8,1],RIDGE),P([6.8,1],RIDGE),u=5,v=2)
    for x in (-6,6):  # gable ends, shingled
        g.triangle("roof",P([x,-3.5],EAVE),P([x,5.5],EAVE),P([x,1],RIDGE))
        # gable windows (photo p.1 west pair, p.3 east pair)
        B.window([x,-3.5],[x,5.5],0.42,0.8,4.6,6.0,ref=refM)
        B.window([x,-3.5],[x,5.5],0.58,0.8,4.6,6.0,ref=refM)
    # exposed rafter tails + knee braces under front eave
    for i in range(13):
        x=-6+i*1.0
        B.box_at([x,-4.05],(0.12,0.18,0.7),EAVE-0.18,"trim")
    for x in (-5.6,5.6):
        g.quad("trim",P([x,-3.55],2.9),P([x+0.18,-3.55],2.9),P([x+0.18,-4.25],3.85),P([x,-4.25],3.85))
    # --- full-width front porch
    walls(-6,6,-5.7,-3.5,0,0.55,"roof")  # foundation to porch front (text)
    refP=[0,-4.6]
    # porch roof: shallow shed continuing main slope line, wide eave
    g.quad("roof",P([-6.7,-6.3],3.15),P([6.7,-6.3],3.15),P([6.7,-3.4],4.05),P([-6.7,-3.4],4.05),u=5,v=1)
    for x in (-5.7,-2.9,2.9,5.7):  # large square columns (ivy-covered in photo)
        B.box_at([x,-5.55],(0.5,2.6,0.5),1.85,"trim")
        B.box_at([x,-5.55],(0.72,0.35,0.72),0.72,"roof")
    B.strip([-6,-5.7],[6,-5.7],0.55,0.95,"trim",0.0,refP)  # porch skirt/rail base
    for i in range(13):  # rafter tails porch eave
        B.box_at([-6+i*1.0,-6.05],(0.11,0.16,0.55),2.98,"trim")
    # front door center, picture windows flanking w/ 12/1 units
    south=([-6,-3.5],[6,-3.5])
    B.door(south[0],south[1],0.5,w=1.05,h0=0.62,h1=2.85,ref=refM,transom_h=0.0)
    for t in (0.22,0.78):
        B.window(south[0],south[1],t,2.0,1.05,2.95,mullions=2,transom=True,ref=refM)
    for t in (0.055,0.945):
        B.window(south[0],south[1],t,0.75,1.05,2.95,ref=refM)
    B.steps(south[0],south[1],0.5,w=2.4,top=0.62,nsteps=3,ref=[0,0]) if False else None
    # wide front steps at porch front + rock cheeks
    for i in range(3):
        B.box_at([0,-5.95-i*0.34],(2.6,0.62-i*0.2,0.36),(0.62-i*0.2)/2,"trim")
    for x in (-1.7,1.7):
        B.box_at([x,-6.0],(0.8,0.75,1.1),0.37,"roof")
    # --- huge front gable dormer: band of four, shingled balcony
    walls(-2.9,2.9,-3.95,-0.6,3.55,5.9)  # dormer body (front proud of wall)
    refD=[0,-2.2]
    g.triangle("roof",P([-2.9,-3.95],5.9),P([2.9,-3.95],5.9),P([0,-3.95],7.15))
    g.quad("roof",P([-3.35,-4.35],5.75),P([0,-4.35],7.3),P([0,0.4],7.3),P([-3.35,0.4],5.75),u=3,v=2)
    g.quad("roof",P([0,-4.35],7.3),P([3.35,-4.35],5.75),P([3.35,0.4],5.75),P([0,0.4],7.3),u=3,v=2)
    for t in (0.16,0.39,0.61,0.84):
        B.window([-2.9,-3.95],[2.9,-3.95],t,0.95,4.5,5.7,mullions=1,ref=refD)
    B.strip([-2.9,-3.95],[2.9,-3.95],3.55,4.25,"roof",0.16,refD)  # low shingled balcony
    B.strip([-2.9,-3.95],[2.9,-3.95],4.25,4.38,"trim",0.2,refD)
    # --- rear shed dormer (north slope, photo p.3 band of windows)
    walls(-3.2,1.8,3.4,5.6,4.3,6.15)
    g.quad("roof",P([-3.5,3.1],6.5),P([2.1,3.1],6.5),P([2.1,6.0],5.95),P([-3.5,6.0],5.95),u=3,v=1)
    for t in (0.14,0.32,0.5,0.68,0.86):
        B.window([-3.2,5.6],[1.8,5.6],t,0.72,4.75,5.95,ref=[-0.7,4.5])
    # --- square 3-window bays E/W with shed roofs
    for sgn in (-1,1):
        x0,x1=(6,6.65) if sgn>0 else (-6.65,-6)
        walls(x0,x1,-0.6,2.4,0.55,2.95)
        g.quad("roof",P([x0-0.15,-0.85],3.35),P([x1+0.15,-0.85],3.35),P([x1+0.15,2.65],3.35),P([x0-0.15,2.65],3.35),u=1,v=1) if False else None
        # shed roof sloping down outward
        xi, xo = (6,6.9) if sgn>0 else (-6,-6.9)
        g.quad("roof",P([xi,-0.85],3.45),P([xi,2.65],3.45),P([xo,2.65],3.0),P([xo,-0.85],3.0),u=2,v=1)
        face=([x1,-0.6],[x1,2.4]) if sgn>0 else ([x0,2.4],[x0,-0.6])
        for t in (0.22,0.5,0.78):
            B.window(face[0],face[1],t,0.72,1.0,2.8,ref=[sgn*6.3,0.9])
        # side windows main block
        side=([6*sgn,-3.5],[6*sgn,5.5])
        B.window(side[0],side[1],0.12,0.85,1.05,2.9,ref=refM)
        B.window(side[0],side[1],0.88,0.85,1.05,2.9,ref=refM)
    # rear windows + screened rear porch wing (p.3)
    for t in (0.72,0.9):
        B.window([-6,5.5],[6,5.5],t,0.95,1.05,2.9,ref=refM)
    walls(-5.2,0.6,5.5,8.0,0,0.5,"roof")
    refR=walls(-5.2,0.6,5.5,8.0,0.5,2.75)
    g.quad("roof",P([-5.6,5.3],3.5),P([1.0,5.3],3.5),P([1.0,8.4],2.85),P([-5.6,8.4],2.85),u=3,v=1)
    for t in (0.16,0.38,0.6,0.82):
        B.window([-5.2,8.0],[0.6,8.0],t,1.15,0.95,2.55,mullions=1,ref=refR)
    B.door([0.6,5.5],[0.6,8.0],0.5,w=0.9,h0=0.5,h1=2.6,ref=refR)
    # flared brick chimney, partially exposed west
    B.box_at([-6.25,3.6],(0.95,3.2,1.5),1.6,"roof")       # flared base
    B.box_at([-6.15,3.6],(0.75,5.2,1.05),5.4,"roof")
    B.box_at([-6.15,3.6],(0.95,0.22,1.25),8.05,"trim")
    B.box_at([4.6,1.0],(0.7,1.6,0.7),7.9,"roof")          # small ridge chimney E (p.3/5)
    # rotate +9.3deg in plan, translate to footprint south portion
    th=math.radians(9.3); c,s=math.cos(th),math.sin(th); tx,ty=0.3,-1.6
    for bucket in g.materials.values():
        for key in ("positions","normals"):
            v=bucket[key]
            for i in range(0,len(v),3):
                X,Y,Z=v[i],v[i+1],v[i+2]
                v[i]=X*c+Z*s+(tx if key=="positions" else 0)
                v[i+2]=-X*s+Z*c+(-ty if key=="positions" else 0)
    return B

def main():
    B=build()
    bm.facade_texture=plain_texture("clapboard"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Gibson--Lebert House","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.90,0.87,0.78,1],"roofColor":[0.32,0.29,0.26,1],"accentColor":[0.15,0.18,0.21,1],
      "eaveHeightM":EAVE,"totalHeightM":8.16,
      "heightNote":"Manual from S7+photos pp.1,3,5,7; eave 4.0/ridge 7.6 by photo proportion, overriding Overture ML 5.45/9.6 for 1-story house."}
    print(bm.write_gltf(model,B.g,b""))
if __name__=="__main__": main()
