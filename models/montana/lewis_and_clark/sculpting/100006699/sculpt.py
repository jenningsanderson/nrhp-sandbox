#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Shaw’s Best Factory (100006699), 426 ½ Harrison Ave..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/100006699.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Shaw's Best Factory: NPS text/photos placeholders; Historic Montana summary + nomination north alley photo + historic south/east view (index evidence): 1890 stone carriage house, rough coursed rubble, steep hip, north centered carriage door segmental-arch 5-pane transom no other north openings, side tall upper windows, east arched doorway, dormer+chimney historic.
Anchor (sculpt origin, models/model-anchors.json footprint ring vertex-mean):
lon -112.0462869, lat 46.59122522; GERS 3dbac2eb-a25f-4d3d-9518-2f5090855789;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="100006699"; NAME='Shaw’s Best Factory'; GERS="3dbac2eb-a25f-4d3d-9518-2f5090855789"
ANCHOR_LON=-112.0462869; ANCHOR_LAT=46.59122522
PHI=0; OFF=(0, 0)
FOOTPRINT=[[3.72, 3.65], [-5.68, 3.54], [-5.58, -5.46], [3.82, -5.36]]
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.14, 0.3, 0.22, 1]; TEXTURE="stone"
EAVE=3.5; TOTAL=7.5
HEIGHT_NOTE='Eave 3.5, hip ridge 7.3, chimney 7.5 photo pitch; manifest total 4.76 rejected. NPS PDFs not digitized.'

def massing(s):

    s.block(-5.68,3.82,-5.46,3.65,3.5,("hip",7.3,3.6))
    s.foundation(-5.71,3.85,-5.49,3.68,0.4)
    s.dormer(-0.9,1.9,(0,1),1.3,4.2,5.9,depth=1.5)              # small roof dormer (historic view)

def openings(s):

    s.opening(fN(-5.68,3.82,3.65),0.5,2.6,0.15,2.85,mat="accent")   # north carriage door, dark green
    s.opening(fN(-5.68,3.82,3.65),0.5,2.6,2.9,3.35,kind="arch")     # segmental-arch 5-pane transom
    s.wins(fS(-5.68,3.82,-5.46),[0.3,0.7],0.9,1.9,3.2)              # south tall upper windows
    s.opening(fS(-5.68,3.82,-5.46),0.5,0.7,0.7,1.5)                 # small lower
    s.opening(fE(3.82,-5.46,3.65),0.5,1.1,0.15,2.5,kind="arch")     # east arched doorway
    s.wins(fW(-5.68,-5.46,3.65),[0.5],0.85,1.9,3.1)                 # west inferred (unseen, labeled)

def refinement(s):

    s.chimney(1.8,-2.5,6.2,7.5,0.65)
    s.band(fN(-5.68,3.82,3.65),3.3,3.5,mat="accent")            # dark-green fascia/eaves
    s.band(fS(-5.68,3.82,-5.46),3.3,3.5,mat="accent")
    s.box(-2.4,0.6,3.65,4.35,0,0.18,"trim")                      # concrete step north
    for i in range(5):                                           # transom panes
        s.opening(fN(-5.68,3.82,3.65),0.5+(i-2)*0.055,0.07,2.95,3.3,mat="trim",trim=False)


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    s.box(-3.32,-2.42,-5.62,-5.44,1.9,3.2,"accent"); s.box(0.52,1.42,-5.62,-5.44,1.9,3.2,"accent")  # south tall uppers
    s.wins(fW(-5.68,-5.46,3.65),[0.24,0.76],0.85,1.9,3.1)  # west tall uppers (was single)
    for cu,cv in [(-5.68,-5.46),(3.82,-5.46),(-5.68,3.65),(3.82,3.65)]:
        s.box(cu-0.2,cu+0.2,cv-0.2,cv+0.2,0,3.5,"trim")  # stone quoins
    s.box(-1.65,-0.15,1.72,1.92,4.55,5.55,"accent")  # dormer glazing N slope

def sculptor_stage5(s):
    """Round 5 (sculptor, not judge): principal north carriage facade was
    hidden/blank in render; make carriage door + segmental arch + stone
    coursing read. Sparse-evidence label remains."""
    s.box(-2.35,0.49,3.58,3.78,0.12,2.9,"accent")               # north carriage door, proud
    for cu in (-1.72,-0.93,-0.14): s.box(cu-0.07,cu+0.07,3.72,3.86,0.12,2.9,"trim")  # door leaves
    s.box(-2.35,0.49,3.72,3.86,1.42,1.58,"trim")
    s.opening(fN(-5.68,3.82,3.65),0.5,3.15,2.82,3.48,kind="arch",mat="trim")  # segmental arch ring
    s.opening(fN(-5.68,3.82,3.65),0.5,2.6,2.9,3.38,kind="arch",mat="accent")  # 5-pane transom
    for h in (0.85,1.7,2.55):                                   # coursed-rubble bands S/W/E
        s.band(fS(-5.68,3.82,-5.46),h,h+0.14,mat="trim",off=0.08)
        s.band(fW(-5.68,-5.46,3.65),h,h+0.14,mat="trim",off=0.08)
        s.band(fE(3.82,-5.46,3.65),h,h+0.14,mat="trim",off=0.08)
    for cu,cv in [(-5.68,-5.46),(3.82,-5.46),(-5.68,3.65),(3.82,3.65)]:
        s.box(cu-0.3,cu+0.3,cv-0.3,cv+0.3,0,3.5,"trim")         # quoins, larger
    s.box(-1.85,-0.0,3.55,3.78,0.0,0.2,"trim")                  # carriage threshold/step N
    s.opening(fE(3.82,-5.46,3.65),0.5,1.25,0.12,2.65,kind="arch",mat="accent")  # east arched door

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
