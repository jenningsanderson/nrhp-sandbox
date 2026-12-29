#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Montana Aeronautics Commission Operations Historic District (100001392), 2630 Airport Rd..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/100001392.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Montana Aeronautics operations building only (garage/storage separate, omitted-flagged): 1-story Modernist deep-red brick, flat roofs deep eaves, lower L office wing front, taller rear hangar element, V screen wall + pentagon canopy west on 3 posts, bank of 8 windows, hangar doors south/north/east. Photos embedded Text PDF pp.56-71 viewed; Photos PDF placeholder.
Anchor (sculpt origin, models/model-anchors.json footprint ring vertex-mean):
lon -111.99315398333333, lat 46.602483299999996; GERS 21366810-88e0-4bf4-91d7-600c119d70d4;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="100001392"; NAME='Montana Aeronautics Commission Operations Historic District'; GERS="21366810-88e0-4bf4-91d7-600c119d70d4"
ANCHOR_LON=-111.99315398333333; ANCHOR_LAT=46.602483299999996
PHI=0; OFF=(0, 0)
FOOTPRINT=[[-8.82, 8.43], [-10.6, 8.39], [-11.91, 8.36], [-11.8, 4.3], [-16.06, 4.19], [-17.11, 2.8], [-16.98, 0.06], [-12.39, -1.25], [-12.32, -4.06], [-4.11, -3.84], [-3.93, -10.26], [-2.43, -10.22], [-2.4, -11.4], [7.72, -11.14], [7.69, -10.2], [9.12, -10.17], [8.97, -4.01], [37.36, -3.33], [37.11, 7.05], [18.0, 6.59], [17.97, 7.43], [4.52, 7.1], [-8.78, 6.75]]
WALL=[0.55, 0.22, 0.16, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.14, 0.2, 0.24, 1]; TEXTURE="brick"
EAVE=3.5; TOTAL=6.5
HEIGHT_NOTE='Office eave 3.5, conference parapet 3.9, lower hangar 4.7, taller hangar 6.5 (photo proportion; index area-default replaced).'

def massing(s):

    s.block(-12.4,9.1,-11.4,-3.8,3.5,("flat",))                 # office/conference south wing
    s.block(-16.9,-4.0,-1.3,8.43,3.5,("flat",))                 # office north-west element
    s.block(-4.0,18.0,3.8,7.43,6.5,("flat",))                   # taller hangar element rear
    s.block(18.0,37.36,-3.33,7.05,4.7,("flat",))                # lower hangars east
    s.block(9.1,18.0,-4.0,3.8,4.7,("flat",))                    # middle hangar south
    # V-shaped screen wall + pentagon canopy west of footprint (photographed)
    s.poly_block([(-19.6,3.4),(-18.2,1.2),(-19.6,-1.2),(-18.9,-1.2),(-17.8,1.2),(-18.9,3.4)],2.9,roof_top=2.9,mat="trim")
    s.poly_block([(-20.2,4.2),(-16.9,3.2),(-16.9,-1.0),(-20.2,-1.8),(-21.0,1.2)],3.35,roof_top=3.35,mat="roof")

def openings(s):

    s.wins(fS(-12.4,9.1,-11.4),[0.08,0.19,0.3,0.41,0.52,0.63,0.74,0.85],1.5,1.0,2.9)  # bank of eight
    s.door(fW(-16.9,-1.3,8.43),0.35,1.2,0.1,2.7)                # main entry west
    s.opening(fW(-16.9,-1.3,8.43),0.52,1.4,0.4,2.7)             # sidelight
    s.door(fS(-12.4,9.1,-11.4),0.96,1.1,0.1,2.6)                # conference secondary entry
    for t in (0.25,0.55,0.85):                                  # south sliding/folding hangar doors
        s.opening(fS(9.1,37.36,-3.6),t,4.6,0.1,3.9,mat="trim")
    s.opening(fE(37.36,-3.33,7.05),0.5,3.4,0.8,3.6)             # east steel window
    s.opening(fN(9.1,37.36,7.2),0.2,4.2,0.1,4.4,mat="trim")     # north corrugated doors
    s.opening(fN(9.1,37.36,7.2),0.75,4.2,0.1,3.6,mat="trim")
    s.wins(fN(-16.9,-4.0,8.43),[0.3,0.55,0.8],1.4,1.0,2.9)

def refinement(s):

    for (cu,cv) in [(-19.9,3.6),(-20.4,1.2),(-19.9,-1.2)]:      # three round metal posts
        x,y=T(cu,cv); s.B.column(x,y,0,3.35,r=0.09,mat="accent")
    s.opening(fW(-16.9,-1.3,8.43),0.68,0.7,1.5,2.2,kind="disc",mat="trim")  # brass emblem (plain)
    s.band(fS(-12.4,9.1,-11.4),3.15,3.5,mat="trim")             # deep eave/fascia band
    s.band(fS(9.1,37.36,-3.6),4.35,4.7,mat="trim")
    s.box(2.0,5.0,4.6,6.4,6.82,7.5,"trim")                      # roof unit (photo approx)
    s.box(24.0,26.5,1.0,3.0,5.02,5.6,"trim")


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    for cu in (16.2,24.6,33.1): s.box(cu-2.3,cu+2.3,-3.78,-3.58,0.1,3.9,"accent")  # hangar doors, was invisible trim
    s.band(fS(-12.4,9.1,-11.4),3.15,3.52,mat="accent",off=0.09)  # deep eave fascia
    s.band(fS(9.1,37.36,-3.6),4.32,4.72,mat="accent",off=0.09)
    s.quad("accent",[(-19.65,3.45,0),(-18.15,1.2,0),(-18.15,1.2,2.95),(-19.65,3.45,2.95)])  # V screen wall panels
    s.quad("accent",[(-18.15,1.2,0),(-19.65,-1.25,0),(-19.65,-1.25,2.95),(-18.15,1.2,2.95)])
    s.poly_block([(-20.3,4.3),(-16.85,3.25),(-16.85,-1.05),(-20.3,-1.9),(-21.1,1.2)],3.58,roof_top=3.58,mat="trim")  # pentagon canopy rim

def sculptor_stage5(s):
    """Round 5 (sculptor, not judge): verdict return = district incomplete.
    Add contributing 1965 garage documented 70 ft (21.3 m) south of the
    operations building, 35x85 ft (10.7x25.9 m); exact east-west alignment
    is labelled inference (text gives offset+dims, no surveyed tie).
    Noncontributing storage building still omitted (no dims/offset in
    evidence) rather than fabricated. Also deep-eave rafter tails."""
    s.block(0.0,25.9,-43.4,-32.7,3.6,("flat",))                 # contributing garage, 70 ft south
    s.band(fS(0.0,25.9,-43.4),3.25,3.62,mat="accent",off=0.09) # garage fascia
    s.band(fN(0.0,25.9,-32.7),3.25,3.62,mat="accent",off=0.09)
    for cu in (4.3,10.8,17.3,22.5):                             # garage doors S+N
        s.box(cu-2.2,cu+2.2,-43.62,-43.42,0.1,2.9,"accent")
        s.box(cu-2.2,cu+2.2,-32.92,-32.72,0.1,2.9,"accent")
        s.box(cu-0.06,cu+0.06,-43.66,-43.44,0.1,2.9,"trim")
    for cu in [x*1.4-11.9 for x in range(16)]:                  # exposed rafter tails, office eave
        s.box(cu-0.09,cu+0.09,-11.95,-11.35,3.02,3.22,"accent")
    s.box(-12.7,9.4,-11.95,-11.35,3.35,3.62,"trim")             # deep eave overhang slab S
    s.box(8.8,37.65,-4.15,-3.55,4.52,4.78,"trim")               # hangar eave overhang S

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

def T(u,v):
    c,s=math.cos(math.radians(PHI)),math.sin(math.radians(PHI))
    return [OFF[0]+u*c-v*s, OFF[1]+u*s+v*c]
def P3(u,v,h):
    x,y=T(u,v); return [x,h,-y]
# faces: (a_uv, b_uv, outward_uv)
def fE(u,v0,v1): return ((u,v0),(u,v1),(1,0))
def fW(u,v0,v1): return ((u,v1),(u,v0),(-1,0))
def fN(u0,u1,v): return ((u1,v),(u0,v),(0,1))
def fS(u0,u1,v): return ((u0,v),(u1,v),(0,-1))

class S:
    def __init__(self,stage):
        self.stage=stage; self.B=Builder(FOOTPRINT); self.g=self.B.g
    def quad(self,mat,pts):  # pts: [(u,v,h)]*4
        p=[P3(*q) for q in pts]; self.g.quad(mat,p[0],p[1],p[2],p[3],u=3,v=2)
    def tri(self,mat,pts):
        p=[P3(*q) for q in pts]; self.g.triangle(mat,p[0],p[1],p[2])
    def wall(self,face,h0,h1,mat="wall",off=0.0):
        (a,b,o)=face
        self.quad(mat,[(a[0]+o[0]*off,a[1]+o[1]*off,h0),(b[0]+o[0]*off,b[1]+o[1]*off,h0),
                       (b[0]+o[0]*off,b[1]+o[1]*off,h1),(a[0]+o[0]*off,a[1]+o[1]*off,h1)])
    def box(self,u0,u1,v0,v1,h0,h1,mat="wall"):
        for f in (fE(u1,v0,v1),fW(u0,v0,v1),fN(u0,u1,v1),fS(u0,u1,v0)): self.wall(f,h0,h1,mat)
        self.quad(mat,[(u0,v0,h1),(u1,v0,h1),(u1,v1,h1),(u0,v1,h1)])
    def roof(self,u0,u1,v0,v1,eave,roof,over=0.28):
        kind=roof[0]; top=roof[1] if len(roof)>1 else eave
        a,b,c,d=u0-over,u1+over,v0-over,v1+over
        if kind=="flat":
            self.quad("roof",[(a,c,eave),(b,c,eave),(b,d,eave),(a,d,eave)])
            for f in (fE(u1,v0,v1),fW(u0,v0,v1),fN(u0,u1,v1),fS(u0,u1,v0)):
                self.wall(f,eave,eave+0.32,"wall",off=0.02)
        elif kind=="hip":
            inset=roof[2] if len(roof)>2 else min(b-a,d-c)/2*0.85
            if (b-a)>=(d-c):
                vm=(c+d)/2; r0,r1=a+inset,b-inset
                self.quad("roof",[(a,c,eave),(b,c,eave),(r1,vm,top),(r0,vm,top)])
                self.quad("roof",[(b,d,eave),(a,d,eave),(r0,vm,top),(r1,vm,top)])
                self.tri("roof",[(b,c,eave),(b,d,eave),(r1,vm,top)])
                self.tri("roof",[(a,d,eave),(a,c,eave),(r0,vm,top)])
            else:
                um=(a+b)/2; r0,r1=c+inset,d-inset
                self.quad("roof",[(b,c,eave),(b,d,eave),(um,r1,top),(um,r0,top)])
                self.quad("roof",[(a,d,eave),(a,c,eave),(um,r0,top),(um,r1,top)])
                self.tri("roof",[(a,d,eave),(b,d,eave),(um,r1,top)])
                self.tri("roof",[(b,c,eave),(a,c,eave),(um,r0,top)])
        elif kind in ("gable_u","gable_v"):
            if kind=="gable_u":  # ridge along u, gables at u ends
                vm=(c+d)/2
                self.quad("roof",[(a,c,eave),(b,c,eave),(b,vm,top),(a,vm,top)])
                self.quad("roof",[(b,d,eave),(a,d,eave),(a,vm,top),(b,vm,top)])
                self.tri("wall",[(u0,v0,eave),(u0,v1,eave),(u0,(v0+v1)/2,top)])
                self.tri("wall",[(u1,v1,eave),(u1,v0,eave),(u1,(v0+v1)/2,top)])
            else:
                um=(a+b)/2
                self.quad("roof",[(b,c,eave),(b,d,eave),(um,d,top),(um,c,top)])
                self.quad("roof",[(a,d,eave),(a,c,eave),(um,c,top),(um,d,top)])
                self.tri("wall",[(u0,v0,eave),(u1,v0,eave),((u0+u1)/2,v0,top)])
                self.tri("wall",[(u1,v1,eave),(u0,v1,eave),((u0+u1)/2,v1,top)])
        elif kind=="mansard":
            inset=roof[2] if len(roof)>2 else 1.1
            mid=(eave+top)/2; mi=inset*0.42
            for (h0,i0,h1,i1) in [(eave,0.0,mid,mi),(mid,mi,top,inset)]:
                A=[(u0+i0,v0+i0),(u1-i0,v0+i0),(u1-i0,v1-i0),(u0+i0,v1-i0)]
                B=[(u0+i1,v0+i1),(u1-i1,v0+i1),(u1-i1,v1-i1),(u0+i1,v1-i1)]
                for k in range(4):
                    self.quad("roof",[(A[k][0],A[k][1],h0),(A[(k+1)%4][0],A[(k+1)%4][1],h0),
                                      (B[(k+1)%4][0],B[(k+1)%4][1],h1),(B[k][0],B[k][1],h1)])
            self.box(u0+inset,u1-inset,v0+inset,v1-inset,top-0.07,top,"roof")
        elif kind=="pyramid":
            um,vm=(a+b)/2,(c+d)/2
            for q in [[(a,c,eave),(b,c,eave),(um,vm,top)],[(b,c,eave),(b,d,eave),(um,vm,top)],
                      [(b,d,eave),(a,d,eave),(um,vm,top)],[(a,d,eave),(a,c,eave),(um,vm,top)]]:
                self.tri("roof",q)
    def block(self,u0,u1,v0,v1,eave,roof=None,mat="wall",base=0.0,over=0.28):
        for f in (fE(u1,v0,v1),fW(u0,v0,v1),fN(u0,u1,v1),fS(u0,u1,v0)):
            self.wall(f,base,eave,mat)
        if roof: self.roof(u0,u1,v0,v1,eave,roof,over=over)
    def poly_block(self,pts,eave,roof_top=None,mat="wall",base=0.0):
        # pts uv polygon; walls + flat/hipped-to-centroid cap
        n=len(pts)
        for i in range(n):
            a,b=pts[i],pts[(i+1)%n]
            cx=sum(p[0] for p in pts)/n; cy=sum(p[1] for p in pts)/n
            mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
            o=(my-cy,-(mx-cx)); L=math.hypot(*o) or 1; o=(o[0]/L,o[1]/L)
            if (mx-cx)*o[0]+(my-cy)*o[1]<0: o=(-o[0],-o[1])
            self.wall((a,b,o),base,eave,mat)
        if roof_top is not None:
            cx=sum(p[0] for p in pts)/n; cy=sum(p[1] for p in pts)/n
            for i in range(n):
                a,b=pts[i],pts[(i+1)%n]
                self.tri("roof",[(a[0],a[1],eave),(b[0],b[1],eave),(cx,cy,roof_top)])
    def opening(self,face,t,w,h0,h1,mat="accent",kind="rect",trim=True):
        (a,b,o)=face; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        d=((b[0]-a[0])/L,(b[1]-a[1])/L)
        cu,cv=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
        def outline(wid,hh0,hh1,off):
            if kind=="arch":
                r=wid/2; spring=hh1-r; pts=[(-wid/2,hh0),(wid/2,hh0),(wid/2,spring)]
                for i in range(1,8):
                    ang=math.pi*i/8; pts.append((r*math.cos(ang),spring+r*math.sin(ang)))
                pts.append((-wid/2,spring))
            elif kind=="disc":
                pts=[(wid/2*math.cos(2*math.pi*i/14),(hh0+hh1)/2+wid/2*math.sin(2*math.pi*i/14)) for i in range(14)]
            else:
                pts=[(-wid/2,hh0),(wid/2,hh0),(wid/2,hh1),(-wid/2,hh1)]
            return [(cu+d[0]*x+o[0]*off,cv+d[1]*x+o[1]*off,h) for x,h in pts]
        def fan(pts,m):
            cen=(sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts),sum(p[2] for p in pts)/len(pts))
            for i in range(len(pts)): self.tri(m,[cen,pts[i],pts[(i+1)%len(pts)]])
        if trim: fan(outline(w+0.2,h0-0.07,h1+0.09,0.045),"trim")
        fan(outline(w,h0,h1,0.07),mat)
        if kind=="rect" and w>0.55:  # sash bars
            fan(outline(0.06,h0,h1,0.09),"trim")
            fan(outline(w,(h0+h1)/2-0.03,(h0+h1)/2+0.03,0.09),"trim")
    def wins(self,face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: self.opening(face,t,w,h0,h1,mat,kind)
    def door(self,face,t,w=1.1,h0=0.15,h1=2.45,double=False):
        self.opening(face,t,w,h0,h1,"accent","rect")
        if double: self.opening(face,t,0.07,h0,h1,"trim","rect",trim=False)
        self.opening(face,t,w*0.8,h1+0.08,h1+0.5,"accent","rect")  # transom
    def band(self,face,h0,h1,mat="trim",off=0.05): self.wall(face,h0,h1,mat,off=off)
    def foundation(self,u0,u1,v0,v1,h):
        for f in (fE(u1,v0,v1),fW(u0,v0,v1),fN(u0,u1,v1),fS(u0,u1,v0)): self.wall(f,0,h,"trim",off=0.04)
    def porch(self,u0,u1,v0,v1,deck,roofh,edge,cols,mat="trim"):
        self.box(u0,u1,v0,v1,0,deck,"trim")  # deck/base massing (stage 1)
        # sloped porch roof slab, high at house side
        hi=roofh+0.55
        if edge=="E": self.quad("roof",[(u0,v0,hi),(u1+0.25,v0,roofh),(u1+0.25,v1,roofh),(u0,v1,hi)])
        elif edge=="W": self.quad("roof",[(u1,v1,hi),(u0-0.25,v1,roofh),(u0-0.25,v0,roofh),(u1,v0,hi)])
        elif edge=="S": self.quad("roof",[(u0,v1,hi),(u1,v1,hi),(u1,v0-0.25,roofh),(u0,v0-0.25,roofh)])
        else: self.quad("roof",[(u1,v0,hi),(u0,v0,hi),(u0,v1+0.25,roofh),(u1,v1+0.25,roofh)])
        if self.stage>=2:
            for (cu,cv) in cols:
                x,y=T(cu,cv); self.B.column(x,y,deck,roofh,r=0.1,mat=mat)
        if self.stage>=3:  # balustrade along column edge
            if edge in ("E","W"):
                u=u1-0.06 if edge=="E" else u0+0.06
                self.box(u-0.05,u+0.05,v0+0.1,v1-0.1,deck+0.45,deck+0.85,"trim")
            else:
                v=v0+0.06 if edge=="S" else v1-0.06
                self.box(u0+0.1,u1-0.1,v-0.05,v+0.05,deck+0.45,deck+0.85,"trim")
    def steps(self,face,t,w=1.8,top=0.8,n=4):
        (a,b,o)=face; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        d=((b[0]-a[0])/L,(b[1]-a[1])/L)
        cu,cv=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
        for i in range(n):
            hh=top*(n-i)/n; off=0.28+i*0.3
            cx,cy=cu+o[0]*off,cv+o[1]*off
            # axis-aligned approx in uv: box spanning w along d
            pts=[(cx+d[0]*sx+o[0]*sy,cy+d[1]*sx+o[1]*sy) for sx,sy in [(-w/2,-0.16),(w/2,-0.16),(w/2,0.16),(-w/2,0.16)]]
            self.poly_block(pts,hh,roof_top=hh,mat="trim")
    def dormer(self,cu,cv,outward,w,base,top,depth=1.5,kind="gable"):
        o=outward; d=(-o[1],o[0])
        u0,u1=cu-w/2,cu+w/2
        # front wall + cheeks, in uv rect approx via poly_block rotated by outward
        front=[(cu+d[0]*w/2,cv+d[1]*w/2),(cu-d[0]*w/2,cv-d[1]*w/2),
               (cu-d[0]*w/2-o[0]*depth,cv-d[1]*w/2-o[1]*depth),(cu+d[0]*w/2-o[0]*depth,cv+d[1]*w/2-o[1]*depth)]
        self.poly_block(front,top-0.55,mat="wall",base=base)
        if kind=="gable":
            ridge_h=top
            f0,f1=front[0],front[1]; b0,b1=front[3],front[2]
            self.quad("roof",[(f0[0],f0[1],top-0.55),(cu,cv,ridge_h),(cu-o[0]*depth,cv-o[1]*depth,ridge_h),(b0[0],b0[1],top-0.55)])
            self.quad("roof",[(cu,cv,ridge_h),(f1[0],f1[1],top-0.55),(b1[0],b1[1],top-0.55),(cu-o[0]*depth,cv-o[1]*depth,ridge_h)])
            self.tri("wall",[(f0[0],f0[1],top-0.55),(f1[0],f1[1],top-0.55),(cu,cv,ridge_h)])
        else:  # shed
            self.quad("roof",[(front[0][0],front[0][1],top-0.4),(front[1][0],front[1][1],top-0.4),
                              (front[2][0],front[2][1],top),(front[3][0],front[3][1],top)])
        if self.stage>=2:
            face=((front[1][0],front[1][1]),(front[0][0],front[0][1]),o)
            self.opening(face,0.5,w*0.45,base+0.35,top-0.85)
    def chimney(self,cu,cv,h0,h1,w=0.7,mat="wall"):
        self.box(cu-w/2,cu+w/2,cv-w/2,cv+w/2,h0,h1,mat)
        if self.stage>=3: self.box(cu-w/2-0.09,cu+w/2+0.09,cv-w/2-0.09,cv+w/2+0.09,h1-0.14,h1+0.05,"trim")

def build(stage):
    s=S(stage)
    massing(s)
    if stage>=2: openings(s)
    if stage>=3: refinement(s)
    if stage>=4: judge_stage4(s)
    if stage>=5: sculptor_stage5(s)
    return s

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--stage",type=int,choices=[1,2,3,4,5],default=3,
                    help="1=massing/roof, 2=+openings/features/materials, 3=+sculptor refinement, 4=+independent judge fix, 5=+sculptor round-5 fix")
    ap.add_argument("--out",default=str(HERE/"candidate.gltf"))
    args=ap.parse_args()
    s=build(args.stage)
    bm.facade_texture=(lambda color: plain_texture(TEXTURE)([0.96,0.94,0.9,1])) if args.stage>=4 else plain_texture(TEXTURE)
    bm.OUT=Path(args.out).parent
    model={"slug":Path(args.out).stem,"name":NAME,"nrhpRef":REF,"buildingId":GERS,
           "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"",
           "photoPdfPage":1,"wallColor":WALL,"roofColor":ROOF,"accentColor":ACCENT,
           "eaveHeightM":EAVE,"totalHeightM":TOTAL,"heightNote":HEIGHT_NOTE}
    try:
        result=bm.write_gltf(model,s.B.g,b"")
    except ValueError:  # --out outside repo: file already written, report stats
        tris=sum(len(b["indices"])//3 for b in s.B.g.materials.values())
        result={"path":args.out,"bytes":Path(args.out).stat().st_size,"triangles":tris}
    if args.stage>=4:
        import json as _json
        _p=Path(args.out); _d=_json.loads(_p.read_text())
        for _m in _d["materials"]:
            if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL4
        _p.write_text(_json.dumps(_d)); result["bytes"]=_p.stat().st_size
    print(REF,"stage",args.stage,result)
if __name__=="__main__": main()
