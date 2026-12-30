#!/usr/bin/env python3
"""MANUAL bespoke: Miles, George M., House (82003161), Miles City, 1897/99.
Read S7 + Photos: p.1 1978 Mildred Miles SKETCH of front (not a photo --
junipers obscured front, per S7), p.2 south side, p.4 east side/rear
additions, p.6 historic front, p.8 c.1910 SW corner, p.10 SW corner porch.
Evidence: two-story irregular frame Queen Anne eclectic/Dutch Colonial,
house of seven gables, two front gables gambrel-ended, diamond-cut shingles
on gable ends + second story, clapboard first level, L-shaped balustraded
porch entire front wrapping SW corner, paired Doric columns, triangular
pediment over central front entrance, bulls-eye windows framing paired 1/1
in large gambrel dormer, half-circle ornaments above 2nd-story S/W windows,
1/1 double-hung singly/pairs, kitchen addition S side of back, sunporch N.
Footprint 16x18.2m axis-aligned: main block + N sunporch protrusion
(x-1.4..5.3,y7.1..9.4) + E rear wing; porch inside W/S footprint edges.
Front = west (Lake St), porch wraps SW corner (photo p.10). Eave 5.6m,
ridge 9.6m by sketch/photo proportion (Overture ML height 5.34 ~ eave).
Plan x=east,y=north centroid origin; glTF [x,h,-y]. No generator/textures.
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
from manual_lib import footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'ff57ad19-f061-49ef-a8d2-b0f7d4d2e5b1','version':2,
  'outline':[[-105.8378793,46.4073849],[-105.8378794,46.4073958],[-105.8377618,46.4073965],[-105.8377633,46.4075214],[-105.8377975,46.4075212],[-105.8377979,46.4075487],[-105.837886,46.4075482],[-105.8378858,46.4075285],[-105.8379701,46.4075281],[-105.8379684,46.4073844],[-105.8378793,46.4073849]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder
REF, GERS = "82003161", "ff57ad19-f061-49ef-a8d2-b0f7d4d2e5b1"
EAVE, RIDGE = 5.6, 9.6
def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def walls(x0,x1,y0,y1,h,mat="wall",h0=0.0):
        ref=[(x0+x1)/2,(y0+y1)/2]
        for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
            B.wall(a,b,h,mat,h0,0,ref)
        return ref
    def gable_roof(x0,x1,y0,y1,eave,top,axis="y",over=0.35,gmat="roof"):
        # ridge along axis; gambrel-ish: two-stage slopes
        if axis=="y":
            rx=(x0+x1)/2
            for xa,xb,ha,hb in [(x0-over,rx- (rx-x0)*0.45,eave,(eave+top)/2+0.5),
                                (rx-(rx-x0)*0.45,rx,(eave+top)/2+0.5,top),
                                (x1+over,rx+(x1-rx)*0.45,eave,(eave+top)/2+0.5),
                                (rx+(x1-rx)*0.45,rx,(eave+top)/2+0.5,top)]:
                g.quad("roof",P([xa,y0-over],ha),P([xa,y1+over],ha),P([xb,y1+over],hb),P([xb,y0-over],hb),u=4,v=2)
            for y in (y0,y1):
                g.triangle(gmat,P([x0,y],eave),P([x1,y],eave),P([rx,y],top))
        else:
            ry=(y0+y1)/2
            for ya,yb,ha,hb in [(y0-over,ry-(ry-y0)*0.45,eave,(eave+top)/2+0.5),
                                (ry-(ry-y0)*0.45,ry,(eave+top)/2+0.5,top),
                                (y1+over,ry+(y1-ry)*0.45,eave,(eave+top)/2+0.5),
                                (ry+(y1-ry)*0.45,ry,(eave+top)/2+0.5,top)]:
                g.quad("roof",P([x0-over,ya],ha),P([x1+over,ya],ha),P([x1+over,yb],hb),P([x0-over,yb],hb),u=4,v=2)
            for x in (x0,x1):
                g.triangle(gmat,P([x,y0],eave),P([x,y1],eave),P([x,ry],top))
    # main body (porch strips W and S inside footprint)
    walls(-5.9,5.4,-5.5,7.1,EAVE)
    # foundation + floor band (clapboard below, shingle above: band marks change)
    for a,b in [([-5.9,-5.5],[5.4,-5.5]),([5.4,-5.5],[5.4,7.1]),([5.4,7.1],[-5.9,7.1]),([-5.9,7.1],[-5.9,-5.5])]:
        B.strip(a,b,0,0.55,"trim",0.05); B.strip(a,b,3.05,3.25,"trim",0.06)
    gable_roof(-5.9,5.4,-5.5,7.1,EAVE,RIDGE,"y",gmat="wall")
    # east rear wing (rear additions, photo p.4) 1.5-story gabled
    walls(5.4,8.0,-7.4,6.3,3.6)
    gable_roof(5.4,8.0,-7.4,6.3,3.6,6.4,"y",gmat="wall")
    # north sunporch 1-story, shed roof, casement bands
    walls(-1.4,5.3,7.1,9.4,2.9)
    g.quad("roof",P([-1.7,7.0],3.5),P([5.6,7.0],3.5),P([5.6,9.7],2.9),P([-1.7,9.7],2.9),u=4,v=1)
    for t in (0.2,0.5,0.8):
        B.window([-1.4,9.4],[5.3,9.4],t,1.5,0.9,2.4,mullions=2)
    # west front cross-gables: two gambrel-ended (sketch L/R), protruding
    for cy in (4.6,-3.6):
        walls(-6.7,-5.2,cy-1.6,cy+1.6,EAVE)
        gable_roof(-6.7,-4.6,cy-1.6,cy+1.6,EAVE,8.5,"x",gmat="wall")
        f=([-6.7,cy-1.6],[-6.7,cy+1.6])
        # paired 1/1 + bulls-eyes framing (S7) on upper, pair below
        for t in (0.38,0.62):
            B.window(f[0],f[1],t,0.68,3.7,5.2)
            B.window(f[0],f[1],t,0.68,0.9,2.6)
        for t in (0.14,0.86):
            B.disc(f[0],f[1],t,0.55,4.9,"accent")
            B.disc(f[0],f[1],t,0.72,4.9,"trim",off=0.06)
    # central west dormer (sketch) on main roof slope
    walls(-6.5,-5.4,-0.9,1.9,5.2)
    gable_roof(-6.5,-4.9,-0.9,1.9,5.2,7.6,"x",gmat="wall")
    B.window([-6.5,-0.9],[-6.5,1.9],0.5,1.1,3.6,5.0,mullions=1)
    # L porch: west strip full front + south wrap to x=0.2; shed/hip roof
    g.quad("roof",P([-8.1,-9.0],3.15),P([-8.1,7.3],3.15),P([-5.7,7.3],3.75),P([-5.7,-9.0],3.75),u=6,v=1)
    g.quad("roof",P([-8.1,-9.0],3.15),P([-1.4,-9.0],3.15),P([-1.4,-5.3],3.75),P([-8.1,-5.3],3.75),u=4,v=1)
    # porch deck + balustrade + paired Doric columns
    B.box_at([-6.85,-0.8],[1.9,0.36,16.0],0.18,"trim"); B.box_at([-4.75,-7.15],[6.2,0.36,1.9],0.18,"trim")
    for y in range(-8,8,2):
        for dy in (-0.22,0.22): B.column([-7.65,y+dy],0.09,0.35,3.15,"trim",seg=10)
    for x in (-6,-4,-2):
        for dx in (-0.22,0.22): B.column([x+dx,-8.65],0.09,0.35,3.15,"trim",seg=10)
    for h0,h1 in [(0.92,1.05),(0.35,0.48)]:  # balustrade rails W+S (open between)
        B.strip([-7.8,-8.8],[-7.8,7.1],h0,h1,"trim",0.0,ref=[0,0])
        B.strip([-7.8,-8.8],[-1.6,-8.8],h0,h1,"trim",0.0,ref=[0,0])
    for y in [i*0.8-8.4 for i in range(20)]: B.column([-7.8,y],0.035,0.4,1.0,"trim",seg=6)
    for x in [i*0.8-7.4 for i in range(8)]: B.column([x,-8.8],0.035,0.4,1.0,"trim",seg=6)
    # central entrance + triangular pediment (S7) on west, under porch
    wf=([-5.9,-5.5],[-5.9,7.1])
    B.door(wf[0],wf[1],0.54,w=1.2,h0=0.35,h1=2.7,transom_h=0.4)
    g.triangle("trim",P([-8.15,0.2],3.15),P([-8.15,2.6],3.15),P([-8.15,1.4],4.05))
    B.steps(wf[0],wf[1],0.54,w=2.2,top=0.35,nsteps=2)
    # west windows between cross-gables + half-circle ornaments above 2nd
    for y in (-1.6,3.0,6.3):
        t=(y+5.5)/12.6
        B.window(wf[0],wf[1],t,0.95,3.7,5.2); B.disc(wf[0],wf[1],t,0.6,5.45,"trim",off=0.06)
        B.window(wf[0],wf[1],t,0.95,0.9,2.6)
    # south facade (photo p.2): bay window E of porch, paired windows above,
    # gambrel gable shingle triangle is roof-mat gable; door under porch
    sf=([-5.9,-5.5],[5.4,-5.5])
    B.box_at([2.6,-5.85],[2.6,3.1,0.75],1.55,"wall")
    for t in (0.35,0.5,0.65): pass
    for dx in (-0.85,0,0.85):
        B.window([1.3,-6.23],[3.9,-6.23],(dx+1.3)/2.6,0.7,0.85,2.45)
    g.quad("roof",P([1.15,-6.35],2.75),P([4.05,-6.35],2.75),P([3.9,-5.4],3.15),P([1.3,-5.4],3.15),u=2,v=1)
    for x in (-3.5,-1.5,1.6,3.6):
        t=(x+5.9)/11.3; B.window(sf[0],sf[1],t,0.9,3.7,5.2); B.disc(sf[0],sf[1],t,0.6,5.45,"trim",off=0.06)
    B.window(sf[0],sf[1],(4.8+5.9)/11.3,0.9,0.9,2.6)
    B.door(sf[0],sf[1],(-3.2+5.9)/11.3,w=1.0,h0=0.35,h1=2.6)
    # east rear (photo p.4): doors + windows on wing, gable windows
    ef=([8.0,-7.4],[8.0,6.3])
    for y in (-5,-1,3):
        B.window(ef[0],ef[1],(y+7.4)/13.7,0.95,0.9,2.5)
    B.door(ef[0],ef[1],0.62,w=1.0,h0=0.15,h1=2.4)
    B.window([5.4,6.3],[8.0,6.3],0.5,0.8,3.9,5.2)
    B.window([-5.9,7.1],[5.4,7.1],0.18,0.95,3.7,5.2)
    B.window([-5.9,7.1],[5.4,7.1],0.18,0.95,0.9,2.6)
    # chimneys (sketch: two, brick)
    for x,y in [(-3.4,5.6),(2.8,-3.2)]:
        B.box_at([x,y],[0.75,2.4,0.75],9.3,"roof"); B.box_at([x,y],[0.95,0.25,0.95],10.05,"trim")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Miles, George M., House",GERS,B,
      [0.86,0.82,0.72,1],[0.32,0.30,0.29,1],[0.16,0.19,0.23,1],EAVE,RIDGE,
      "Manual bespoke from S7+Photos pp.1(sketch),2,4,6,8,10 viewed. Queen Anne/Dutch Colonial: seven-gable massing, two gambrel front cross-gables with bulls-eyes, central dormer, L balustraded porch paired Doric columns wrapping SW corner, entrance pediment, bay window S, N sunporch, E rear wing. Eave 5.6 ridge 9.6 by photo proportion. No generator, no photo textures.",
      texture="clapboard")
