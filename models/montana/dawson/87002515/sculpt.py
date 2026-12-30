#!/usr/bin/env python3
"""MANUAL bespoke: Blackstock Residence (87002515), Glendive, 1905-10.
Sculpted from inventory PHYSICAL DESCRIPTION (.cache-nrhp-text/87002515.txt)
+ Photos PDF pp.1,3 viewed, captions 2,4, cache-first, no NPS fetch.
NOT generic generator, no photo textures. Rear 1941 noncontributing
residence not modeled (no footprint here).
Evidence: large 2.5-story pattern-book box, hip roof asphalt shingle,
large hip-roof dormers (wood-shingle siding, projecting eaves, raking
cornices, decorative brackets, frieze), projecting eaves, horizontal
clapboard with wooden border/end boards, side bay window, large open
Neoclassical front porch (hip roof, entablature crown cornice plain
frieze, Doric round posts, 2x4 railing, wood floor, lattice apron,
stoop steel railing), concrete-block foundation, centered corbelled
brick chimney, recessed windows arch panes, upstairs 1/1 double-hung
wood surrounds crown cornices.
Photos: p.1 looking NW (front S/SE porch full width wrapping E/NE side,
bay on E side, front dormer 3 windows, steps right), p.3 looking SW
(porch wrap + steps, long side elevation, side dormer).
Footprint: Microsoft ML rectangle 11.8x10.7m rotated 52.9deg incl porch
+bay blob. Local x=NE along front, y=NW depth, front y=-5.35.
FOOTPRINT/HEIGHT FLAG: ML polygon is porch-inclusive blob, main box
inset inside it; Overture height 4.03m is far below 2.5-story eave
(conflict already in manifest) -- eave 6.75, ridge 8.65, chimney 9.5
by photo/story proportion."""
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
 {'gersId':'a34e90f8-7ef7-4405-a64f-0aecd5da9d12','version':4,
  'outline':[[-104.714921,47.106042],[-104.715034,47.1061],[-104.715128,47.106015],[-104.715015,47.105957],[-104.714921,47.106042]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model
REF, GERS = "87002515", "a34e90f8-7ef7-4405-a64f-0aecd5da9d12"
THETA = math.radians(52.9); EAVE, RIDGE = 6.75, 8.95
X0,X1,Y0,Y1 = -4.9,4.6,-3.2,5.0     # main box inside ML blob
def rotate(B):
    c,s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        for key in ("positions","normals"):
            a=bucket[key]
            for i in range(0,len(a),3):
                px,py=a[i],-a[i+2]; a[i],a[i+2]=px*c-py*s,-(px*s+py*c)
def build():
    pts,_ = footprint(GERS)
    B = Builder([[X0,Y0],[X1,Y0],[X1,Y1],[X0,Y1]]); g=B.g
    def quad(mat,a,b,c,d): g.quad(mat,P(a[0],a[1]),P(b[0],b[1]),P(c[0],c[1]),P(d[0],d[1]),u=5,v=2)
    def tri(mat,a,b,c): g.triangle(mat,P(a[0],a[1]),P(b[0],b[1]),P(c[0],c[1]))
    def box(mat,x0,x1,y0,y1,h0,h1):
        g.box(mat,[(x0+x1)/2,(h0+h1)/2,-(y0+y1)/2],[x1-x0,h1-h0,y1-y0])
    F=([X0,Y0],[X1,Y0]); R=([X1,Y1],[X0,Y1]); W=([X0,Y1],[X0,Y0]); E=([X1,Y0],[X1,Y1])
    for a,b in (F,R,W,E):
        B.wall(a,b,0.65,"roof",0,0.05)                 # concrete-block foundation
        B.wall(a,b,EAVE,"wall",0.65,0)                 # clapboard
        B.strip(a,b,6.32,6.72,"trim",0.12)             # frieze / eave band
        for i in range(9):                             # decorative eave brackets
            B.rect(a,b,(i+0.5)/9,0.15,6.02,6.34,"trim",0.16)
    for x,y in ((X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)):      # wooden end boards
        box("trim",x-0.11,x+0.11,y-0.11,y+0.11,0.65,EAVE)
    # hip roof over main box, projecting eaves
    e=0.55; rx0,rx1,ry=X0+2.6,X1-2.6,(Y0+Y1)/2
    quad("roof",([X0-e,Y0-e],EAVE),([X1+e,Y0-e],EAVE),([rx1,ry],RIDGE),([rx0,ry],RIDGE))
    quad("roof",([X1+e,Y1+e],EAVE),([X0-e,Y1+e],EAVE),([rx0,ry],RIDGE),([rx1,ry],RIDGE))
    tri("roof",([X1+e,Y0-e],EAVE),([X1+e,Y1+e],EAVE),([rx1,ry],RIDGE))
    tri("roof",([X0-e,Y1+e],EAVE),([X0-e,Y0-e],EAVE),([rx0,ry],RIDGE))
    # large hip dormers: front (photo, 3 win), E (photo), W+rear inferred matching
    def dormer(face):
        w=3.5; de,dt=8.18,8.78
        if face=='F': seg=([ -w/2,Y0+0.15],[w/2,Y0+0.15]); cx,cy=0,Y0+0.15; out=(0,-1)
        elif face=='R': seg=([w/2,Y1-0.15],[-w/2,Y1-0.15]); cx,cy=0,Y1-0.15; out=(0,1)
        elif face=='E': seg=([X1-0.15,0.9-w/2],[X1-0.15,0.9+w/2]); cx,cy=X1-0.15,0.9; out=(1,0)
        else: seg=([X0+0.15,0.9+w/2],[X0+0.15,0.9-w/2]); cx,cy=X0+0.15,0.9; out=(-1,0)
        B.wall(seg[0],seg[1],de,"roof",6.35,0,ref=[0,0.9])   # shingle dormer face
        for t in (0.24,0.5,0.76): B.window(seg[0],seg[1],t,0.78,6.82,7.98,ref=[0,0.9])
        # hip dormer cap: frustum to small flat top, projecting eave
        fx,fy=out; px,py=-fy,fx
        corners=[(cx+px*w/2*sgn+fx*0.35, cy+py*w/2*sgn+fy*0.35) for sgn in (-1,1)]
        back=[(cx+px*w/2*sgn-fx*1.7, cy+py*w/2*sgn-fy*1.7) for sgn in (-1,1)]
        top=[(cx+px*0.8*sgn-fx*0.55, cy+py*0.8*sgn-fy*0.55) for sgn in (-1,1)]
        quad("roof",(corners[0],de),(corners[1],de),(top[1],dt),(top[0],dt))
        quad("roof",(corners[1],de),(back[1],de+0.25),(top[1],dt),(top[1],dt))
        quad("roof",(back[0],de+0.25),(corners[0],de),(top[0],dt),(top[0],dt))
        quad("roof",(back[1],de+0.25),(back[0],de+0.25),(top[0],dt),(top[1],dt))
        for sgn in (-1,1):  # cheeks
            a=[cx+px*w/2*sgn,cy+py*w/2*sgn]; b=[a[0]-fx*1.7,a[1]-fy*1.7]
            B.wall(a,b,de,"roof",6.35,0,ref=[0,0.9])
    for f in ('F','E','W','R'): dormer(f)
    # centered corbelled brick chimney (roof mat = dark warm)
    box("roof",-0.42,0.42,0.45,1.35,7.6,9.28)
    box("roof",-0.52,0.52,0.35,1.45,9.28,9.5)
    # ---- Neoclassical porch: front full width + E wrap (photos) ----
    pf=-5.25; pe=5.75   # porch front plane / east wrap plane
    box("wall",X0-0.15,pe,pf,Y0,0.45,0.68)             # porch floor front
    box("wall",X1,pe,Y0,0.6,0.45,0.68)                 # porch floor wrap
    box("accent",X0-0.15,pe,pf,pf+0.12,0.02,0.45)      # lattice apron front
    box("accent",pe-0.12,pe,pf,0.6,0.02,0.45)
    # entablature + hip porch roof
    B.strip([X0-0.2,pf],[pe,pf],3.18,3.58,"trim",0.10,ref=[0,0])
    B.strip([pe,pf],[pe,0.65],3.18,3.58,"trim",0.10,ref=[0,0])
    quad("roof",([X0-0.35,pf-0.25],3.58),([pe+0.25,pf-0.25],3.58),([pe+0.25,Y0+0.3],3.98),([X0-0.35,Y0+0.3],3.98))
    quad("roof",([pe+0.25,pf-0.25],3.58),([pe+0.25,0.8],3.58),([X1-0.2,0.8],3.98),([X1-0.2,Y0+0.3],3.98))
    cols=[(X0+0.05,pf+0.18),(-2.4,pf+0.18),(0.2,pf+0.18),(2.8,pf+0.18),(pe-0.18,pf+0.18),
          (pe-0.18,-2.2),(pe-0.18,0.35)]
    for x,y in cols: B.column([x,y],0.14,0.68,3.18,mat="trim")   # Doric posts
    # 2x4 railing: rails + sparse balusters, gap at front steps (x~3.6)
    def rail(a,b,ref):
        B.rect(a,b,0.5,abs(b[0]-a[0])+abs(b[1]-a[1]),1.52,1.62,"trim",0.02,ref=ref)
        B.rect(a,b,0.5,abs(b[0]-a[0])+abs(b[1]-a[1]),0.78,0.86,"trim",0.02,ref=ref)
        n=max(2,int((abs(b[0]-a[0])+abs(b[1]-a[1]))/0.45))
        for i in range(n): B.rect(a,b,(i+0.5)/n,0.06,0.86,1.52,"trim",0.03,ref=ref)
    rail([X0+0.05,pf+0.18],[2.85,pf+0.18],[0,0])
    rail([pe-0.18,pf+0.18],[pe-0.18,-0.4],[0,0])
    B.steps([2.75,pf],[4.65,pf],0.5,w=1.9,top=0.68,nsteps=4,ref=[0,0])  # front stoop
    # fenestration: crown-cornice windows
    def win(a,b,t,w,h0,h1):
        B.window(a,b,t,w,h0,h1)
        B.rect(a,b,t,w+0.34,h1+0.08,h1+0.24,"trim",0.10)
    for t in (0.18,0.50,0.82): win(F[0],F[1],t,1.05,4.15,5.95)   # upstairs front
    win(F[0],F[1],0.18,1.25,1.25,3.0); win(F[0],F[1],0.48,1.05,1.25,3.0)
    B.door(F[0],F[1],0.84,w=1.1,h0=0.68,h1=2.95)
    # east side bay window (2-story, photo p.1 left)
    box("wall",X1,X1+0.62,1.35,3.35,0.65,6.1)
    quad("roof",([X1+0.78,1.2],6.18),([X1+0.78,3.5],6.18),([X1-0.1,3.5],6.55),([X1-0.1,1.2],6.55))
    for h0,h1 in ((1.25,3.0),(4.15,5.95)):
        B.window([X1+0.62,1.35],[X1+0.62,3.35],0.5,1.35,h0,h1,ref=[0,0.9])
    win(E[0],E[1],0.16,0.95,4.15,5.95); win(E[0],E[1],0.88,0.95,1.25,3.0); win(E[0],E[1],0.88,0.95,4.15,5.95)
    for t in (0.25,0.55,0.85):
        win(W[0],W[1],t,0.95,1.25,3.0); win(W[0],W[1],t,0.95,4.15,5.95)
        win(R[0],R[1],t,0.95,4.15,5.95)
    win(R[0],R[1],0.30,1.0,1.25,3.0); B.door(R[0],R[1],0.72,w=0.95,h0=0.35,h1=2.6)
    rotate(B); return B
if __name__=="__main__":
    write_model(REF,"Blackstock Residence",GERS,build(),
      [0.88,0.86,0.80,1],[0.34,0.30,0.28,1],[0.17,0.21,0.25,1],EAVE,9.5,
      "Manual bespoke from inventory description+Photos pp.1,3 viewed. 2.5-story hip-roof box, clapboard, large hip dormers, Neoclassical wraparound porch Doric posts, east bay, corbelled chimney. Eave 6.75m ridge 8.95m by photo (Overture 4.03m flagged too low; ML footprint porch-inclusive). No generator, no photo textures.",
      texture="clapboard")
