#!/usr/bin/env python3
"""MANUAL bespoke: Billsborough House (94000873), Kalispell, ca.1914.
Sculpted from nomination S7 (.cache-nrhp-text/94000873.txt) + Photos PDF
pp.1,3,5,7,9 viewed (captions 2,4,6,8,10), cache-first, no NPS fetch.
NOT generic generator, no photo textures.
Evidence: 1.5-story Craftsman, side-gabled, wood-shingle roof, narrow
clapboard ground floor + wood shingles 2nd floor, LARGE gabled front and
rear dormers, wide bracket-supported eaves, exposed rafter tails,
projecting window on south, engaged porch SE corner, 1/1 double-hung,
diamond leaded front window (not readable in snow photos; placed in
porch recess wall, labeled), free-standing concrete-block chimney north,
original front door oval glass, low concrete basement (1940s).
Photos: p.1/p.7 front (E/SE): porch left (S) post+recessed window/door,
triple window right (N), huge shingled front dormer triple window,
dark shingle band under eave, chimney behind N end. p.5 NE: front +
north gable end. p.3 SW/rear: rear dormer offset S, single narrow
window, rear door, projecting bay at S end. p.9 garage (noncontributing,
not modeled).
Footprint: OSM rectangle 13.0x9.7m rotated 16.8deg, long SE front.
Local x=NE along front (-6.51..6.51), y=NW depth (front -4.85).
Overture height 6.16m < photo ridge; eave 4.35, ridge 7.05 by photo
proportion (flagged)."""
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'a7d4aa1d-88ba-42d8-b66e-ac396e420f7a','version':2,
  'outline':[[-114.307171,48.205098],[-114.307134,48.205014],[-114.306966,48.205048],[-114.307004,48.205131],[-114.307171,48.205098]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model
REF, GERS = "94000873", "a7d4aa1d-88ba-42d8-b66e-ac396e420f7a"
THETA = math.radians(16.8); EAVE, RIDGE = 4.35, 7.55
X0,X1,Y0,Y1 = -6.51,6.51,-4.85,4.85
def rotate(B):
    c,s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        for key in ("positions","normals"):
            a = bucket[key]
            for i in range(0,len(a),3):
                px,py = a[i],-a[i+2]
                a[i],a[i+2] = px*c-py*s, -(px*s+py*c)
def build():
    pts,_ = footprint(GERS)
    B = Builder([[X0,Y0],[X1,Y0],[X1,Y1],[X0,Y1]]); g=B.g
    def quad(mat,a,b,c,d): g.quad(mat,P(a[0],a[1]),P(b[0],b[1]),P(c[0],c[1]),P(d[0],d[1]),u=5,v=2)
    def tri(mat,a,b,c): g.triangle(mat,P(a[0],a[1]),P(b[0],b[1]),P(c[0],c[1]))
    def box(mat,x0,x1,y0,y1,h0,h1):
        g.box(mat,[(x0+x1)/2,(h0+h1)/2,-(y0+y1)/2],[x1-x0,h1-h0,y1-y0])
    F=([X0,Y0],[X1,Y0]); R=([X1,Y1],[X0,Y1]); S=([X0,Y1],[X0,Y0]); N=([X1,Y0],[X1,Y1])
    # foundation + ground clapboard + shingle upper band, all faces.
    # Front ground floor: porch recess S portion set back to y=-3.55.
    for a,b in (R,S,N):
        B.wall(a,b,0.45,"roof",0,0.04); B.wall(a,b,3.15,"wall",0.45,0)
        B.wall(a,b,EAVE,"roof",3.15,0.03)          # shingled 2nd floor
        B.strip(a,b,3.08,3.22,"trim",0.09)         # belt course
    # front: N portion full plane, S porch recess + return
    B.wall([-2.55,Y0],[X1,Y0],0.45,"roof",0,0.04)
    B.wall([-2.55,Y0],[X1,Y0],3.15,"wall",0.45,0)
    B.wall([X0,Y0],[X1,Y0],EAVE,"roof",3.15,0.03)  # shingle band over porch
    B.strip([X0,Y0],[X1,Y0],3.08,3.22,"trim",0.09)
    rec=([X0,-3.55],[-2.55,-3.55])
    B.wall(rec[0],rec[1],3.15,"wall",0,0,ref=[-4.5,0])
    B.wall([-2.55,-3.55],[-2.55,Y0],3.15,"wall",0,0,ref=[-4.5,0])  # porch return
    box("roof",X0,-2.55,Y0,-3.55,0,0.32)           # porch floor
    B.column([-6.25,-4.6],0.13,0.32,3.15,mat="trim")  # engaged porch post
    box("trim",-6.45,-6.05,-4.8,-4.4,2.85,3.15)
    for x in (-5.9,-4.9,-3.9,-2.9):                # porch steps zone / rail hint
        pass
    B.steps(rec[0],rec[1],0.80,w=1.7,top=0.34,nsteps=2,ref=[-4.5,0])
    # main side-gable roof, ridge along x; wide eaves, rafter-tail band
    quad("roof",([X0-0.45,Y0-0.6],EAVE),([X1+0.45,Y0-0.6],EAVE),([X1+0.45,0],RIDGE),([X0-0.45,0],RIDGE))
    quad("roof",([X1+0.45,Y1+0.6],EAVE),([X0-0.45,Y1+0.6],EAVE),([X0-0.45,0],RIDGE),([X1+0.45,0],RIDGE))
    for x in (X0,X1): tri("roof",([x,Y0],EAVE),([x,Y1],EAVE),([x,0],RIDGE))  # shingle gables
    for a,b in (F,R):
        B.strip(a,b,EAVE-0.28,EAVE-0.05,"trim",0.42)   # eave fascia shadow
        for i in range(13):                            # brackets / rafter tails
            t=(i+0.5)/13; B.rect(a,b,t,0.14,EAVE-0.62,EAVE-0.28,"trim",0.30)
    # LARGE front dormer (photo): face y=-4.5, x -3.0..3.6, shingled
    def dormer(cx,w,face,dirn,win_ws):
        x0,x1=cx-w/2,cx+w/2; de,dr=6.15,7.58
        seg=([x0,face],[x1,face]) if dirn<0 else ([x1,face],[x0,face])
        B.wall(seg[0],seg[1],de,"roof",4.0,0,ref=[cx,0])
        tri("roof",([x0,face],de),([x1,face],de),([cx,face],dr))
        back=face-dirn*3.4
        quad("roof",([x0-0.35,face+dirn*0.35],de),([cx,face+dirn*0.35],dr),([cx,back],dr+0.12),([x0-0.35,back],de+0.55))
        quad("roof",([cx,face+dirn*0.35],dr),([x1+0.35,face+dirn*0.35],de),([x1+0.35,back],de+0.55),([cx,back],dr+0.12))
        for x in (x0,x1):  # cheeks
            B.wall([x,face],[x,back],de,"roof",4.0,0,ref=[cx,0])
        # gable brackets
        for dx in (-w/2+0.25,w/2-0.25):
            B.rect(seg[0],seg[1],(dx+w/2)/w if dirn<0 else 1-(dx+w/2)/w,0.16,5.55,6.15,"trim",0.16,ref=[cx,0])
        for dx,ww in win_ws:
            t=(dx+w/2)/w if dirn<0 else 1-(dx+w/2)/w
            B.window(seg[0],seg[1],t,ww,4.65,6.02,ref=[cx,0])
    dormer(0.3,5.6,-4.72,-1,[(-1.55,0.95),(0,1.15),(1.55,0.95)])   # front triple
    dormer(-2.3,3.2,4.72,1,[(0.55,0.62)])                            # rear single narrow
    # front fenestration
    B.window(rec[0],rec[1],0.30,1.25,1.05,2.65,ref=[-4.5,0])        # porch window
    B.door(rec[0],rec[1],0.80,w=1.0,h0=0.34,h1=2.55,ref=[-4.5,0])   # oval-glass door
    B.disc(rec[0],rec[1],0.80,0.42,1.95,"trim",0.11,ref=[-4.5,0])
    B.disc(rec[0],rec[1],0.80,0.30,1.95,"accent",0.13,ref=[-4.5,0])
    # diamond leaded window (text; location inferred beside door)
    B.poly_on_face(rec[0],rec[1],0.58,0.55,[(0,1.55),(0.5,2.05),(0,2.55),(-0.5,2.05)],"trim",0.08,ref=[-4.5,0])
    B.poly_on_face(rec[0],rec[1],0.58,0.42,[(0,1.63),(0.5,2.05),(0,2.47),(-0.5,2.05)],"accent",0.10,ref=[-4.5,0])
    for dx,ww in ((-1.25,0.62),(0,1.55),(1.25,0.62)):               # front triple
        B.window(F[0],F[1],(3.65+dx-X0)/(X1-X0),ww,0.95,2.75)
    # south projecting bay (text+ p.3/p.7), shallow, pent top
    box("wall",X0-0.5,X0+0.05,-1.35,1.35,0.35,2.95)
    quad("roof",([X0-0.65,-1.55],3.05),([X0-0.65,1.55],3.05),([X0+0.1,1.55],3.45),([X0+0.1,-1.55],3.45))
    B.window([X0-0.5,-1.35],[X0-0.5,1.35],0.5,1.5,1.0,2.65,ref=[0,0])
    B.window(S[0],S[1],0.16,0.9,1.05,2.6); B.window(S[0],S[1],0.84,0.9,1.05,2.6)
    B.window(S[0],S[1],0.5,0.85,3.55,4.55)                          # gable window (in band/roof zone)
    # north gable end + freestanding chimney
    B.window(N[0],N[1],0.28,0.95,1.05,2.6); B.window(N[0],N[1],0.72,0.95,1.05,2.6)
    B.window(N[0],N[1],0.5,0.85,3.55,4.55)
    box("wall",X1+0.12,X1+0.92,0.35,1.25,0,7.15)                    # concrete-block chimney
    box("trim",X1+0.05,X1+0.99,0.28,1.32,7.15,7.32)
    # rear: door + windows + basement
    B.door(R[0],R[1],0.22,w=0.95,h0=0.35,h1=2.5)
    B.window(R[0],R[1],0.52,1.1,1.05,2.6); B.window(R[0],R[1],0.80,1.1,1.05,2.6)
    for a,b in (F,R,N,S):
        for t in (0.22,0.78): B.window(a,b,t,0.8,0.10,0.40,trim=False)
    rotate(B); return B
if __name__=="__main__":
    write_model(REF,"Billsborough House",GERS,build(),
      [0.86,0.83,0.76,1],[0.30,0.27,0.25,1],[0.16,0.20,0.24,1],EAVE,7.55,
      "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. 1.5-story Craftsman side-gable, clapboard+shingle, large front/rear dormers, engaged SE porch, south projecting bay, freestanding N chimney. Eave 4.35m ridge 7.55m by photo (Overture 6.16m low for ridge, flagged). No generator, no photo textures.",
      texture="clapboard")
