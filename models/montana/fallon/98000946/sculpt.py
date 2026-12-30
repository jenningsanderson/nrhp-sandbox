#!/usr/bin/env python3
"""MANUAL bespoke model: Fallon County Jail (98000946), 1916, Link & Haire.
Read Section 7 + Photos PDF pp.1,3,5,7,9 (11 interior stair).
Evidence: two-story Craftsman, poured concrete, SQUARE 26ft each side,
rough stucco three sides, smooth concrete belt course encircles at first
floor sill level, smooth concrete second-floor sills, second-floor
windows extend to roofline, wood-shingle HIPPED roof wide overhangs,
enclosed soffits, single brick chimney center of south wall, galvanized
ventilator near roof center. Small gable-front porches on ALL FOUR sides:
east (sheriff residence, open, gable returns, two round Doric columns,
half-timbering = three exposed-aggregate panels in gable), north (jail
stair, replaced: plain gable, exposed rafter tails, clapboard enclosed),
west (back entrance, roof identical to east, lower clapboard), south
(enclosed basement stair, front gable asphalt shingle, clapboard walls).
Windows double-hung 1-over-1, steel bars second floor original, added
first floor 1986. Lambert homestead house north is noncontributing, not
modeled.
FOOTPRINT MISMATCH (major): manifest/Overture GERS ba819061... is the
1976 Fallon County Courthouse complex (~83x87m, named as such, low
confidence/provisional), NOT the 26ft jail sharing its block. Modeling
that polygon as the jail would fabricate a courthouse-sized jail, so
this model is the documented 7.92m square centered at origin; placement
/GERS join needs coordinator rematch to the jail footprint. Height also
overridden from text/photo (Overture 4.77m is courthouse-derived).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'ba819061-68a4-42b4-8746-8dbf6938593d','version':2,
  'outline':[[-104.2763227,46.3607835],[-104.2767268,46.3607843],[-104.2767183,46.3605332],[-104.2767621,46.3605315],[-104.2767657,46.3603274],[-104.2766964,46.3603274],[-104.2766891,46.3600006],[-104.2765966,46.3600015],[-104.2765966,46.3600141],[-104.2765637,46.3600141],[-104.2765552,46.3603282],[-104.2763958,46.3603265],[-104.276397,46.3604996],[-104.2763264,46.3604979],[-104.2763276,46.3605399],[-104.2759394,46.3605365],[-104.2759394,46.3605533],[-104.2756862,46.3605516],[-104.2756898,46.3607297],[-104.2759394,46.3607289],[-104.2759381,46.3607499],[-104.2763239,46.3607482],[-104.2763227,46.3607835]]},
]
footprints.use(FOOTPRINTS)
from PIL import Image, ImageDraw
ROOT = _REPO
def footprint(gers):
    coords = footprints.ring(gers)
    # polygon area centroid (lon/lat, small extent)
    ox, oy = coords[0]  # offset first: raw lon/lat cross terms cancel catastrophically
    rel = [(x-ox, y-oy) for x,y in coords]
    A = cx = cy = 0.0
    for (x0,y0),(x1,y1) in zip(rel, rel[1:]+rel[:1]):
        cr = x0*y1-x1*y0; A += cr; cx += (x0+x1)*cr; cy += (y0+y1)*cr
    lon0, lat0 = ox+cx/(3*A), oy+cy/(3*A)
    return [[(lon-lon0)*111320*math.cos(math.radians(lat0)), (lat-lat0)*110540] for lon,lat in coords]
def P(p,h): return [p[0], h, -p[1]]
class B:
    def __init__(self, pts):
        self.g = bm.Geometry(); self.pts = pts
        self.c = (sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))
    def outward(self,a,b):
        dx,dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx,dy) or 1
        n = [dy/L,-dx/L]; mid = [(a[0]+b[0])/2,(a[1]+b[1])/2]
        if (mid[0]-self.c[0])*n[0]+(mid[1]-self.c[1])*n[1] < 0: n=[-n[0],-n[1]]
        return n,L
    def wall(self,a,b,h,mat="wall",h0=0.0,off=0.0):
        n,L = self.outward(a,b)
        a2=[a[0]+n[0]*off,a[1]+n[1]*off]; b2=[b[0]+n[0]*off,b[1]+n[1]*off]
        self.g.quad(mat,P(a2,h0),P(b2,h0),P(b2,h),P(a2,h),u=max(.5,L/2.2),v=max(.4,(h-h0)/2.2),normal=[n[0],0,-n[1]])
    def strip(self,a,b,h0,h1,mat,off): self.wall(a,b,h1,mat,h0,off)
    def poly(self,a,b,t,w,outline,mat,off=0.07):
        n,L = self.outward(a,b); d=[(b[0]-a[0])/L,(b[1]-a[1])/L]
        cx=a[0]+(b[0]-a[0])*t+n[0]*off; cy=a[1]+(b[1]-a[1])*t+n[1]*off
        pts=[[cx+d[0]*u*w,h,-(cy+d[1]*u*w)] for u,h in outline]
        cen=[sum(p[i] for p in pts)/len(pts) for i in range(3)]
        for i in range(len(pts)):
            self.g.triangle(mat,cen,pts[i],pts[(i+1)%len(pts)],normal=[n[0],0,-n[1]])
    def rect(self,a,b,t,w,h0,h1,mat="accent",trim=True,mull=1,bars=0):
        if trim: self.poly(a,b,t,w+0.16,[(-.5,h0-.05),(.5,h0-.05),(.5,h1+.05),(-.5,h1+.05)],"trim",0.05)
        self.poly(a,b,t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,0.075)
        n,L=self.outward(a,b)
        for i in range(mull):
            tt=t+(i-(mull-1)/2)*(w*0.55/L) if mull>1 else t
            self.poly(a,b,tt,0.07,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",0.09)
        if mull: self.poly(a,b,t,w,[(-.5,(h0+h1)/2-.035),(.5,(h0+h1)/2-.035),(.5,(h0+h1)/2+.035),(-.5,(h0+h1)/2+.035)],"trim",0.09)
        for i in range(bars):
            tt=t+((i+1)/(bars+1)-.5)*w/L
            self.poly(a,b,tt,0.035,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",0.10)
    def disc(self,a,b,t,diam,hc,mat="accent",off=0.08,ring=False,seg=20):
        if ring: self.disc(a,b,t,diam+0.3,hc,"trim",off-0.02,seg=seg)
        o=[(0.5*math.cos(2*math.pi*i/seg),hc+diam/2*math.sin(2*math.pi*i/seg)) for i in range(seg)]
        self.poly(a,b,t,diam,o,mat,off)
    def quad3(self,mat,a,ha,b,hb,c,hc,d,hd):
        self.g.quad(mat,P(a,ha),P(b,hb),P(c,hc),P(d,hd),u=3,v=2)
    def tri3(self,mat,a,ha,b,hb,c,hc):
        self.g.triangle(mat,P(a,ha),P(b,hb),P(c,hc))
    def post(self,p,r,h0,h1,mat="trim"):
        self.g.cylinder(mat,[p[0],h0,-p[1]],r,h1-h0,segments=10)
    def rail(self,a,b,h,mat="accent",thick=0.09):
        # horizontal log/beam between plan points a,b at height h
        L=math.hypot(b[0]-a[0],b[1]-a[1]); yaw=math.atan2(-(b[1]-a[1]),b[0]-a[0])
        self.g.box(mat,[(a[0]+b[0])/2,h,-(a[1]+b[1])/2],[L,thick,thick],yaw=yaw)
    def box_at(self,mat,p,size,yaw=0):
        self.g.box(mat,[p[0],size[1]/2 if len(size)>3 else p[2] if len(p)>2 else 0,-p[1]],size[:3],yaw=yaw)
def finish(builder,model):
    bm.OUT = ROOT/"public/models/montana"
    print(model["nrhpRef"], bm.write_gltf(model,builder.g,b""))
REF,GERS="98000946","ba819061-68a4-42b4-8746-8dbf6938593d"
S=7.92/2; EAVE,RIDGE=6.5,8.55  # 26ft square; 2 stories, upper windows to roofline
def texture(color):
    img=Image.new("RGB",(128,128),tuple(int(c*255) for c in color[:3])); d=ImageDraw.Draw(img)
    import random; random.seed(1916)
    for _ in range(2600):  # very rough stucco
        x,y=random.randrange(128),random.randrange(128); t=random.randint(-22,22)
        d.rectangle([x,y,x+1,y+1],fill=tuple(max(0,min(255,int(c*255)+t)) for c in color[:3]))
    buf=io.BytesIO(); img.save(buf,"JPEG",quality=72); return buf.getvalue()
bm.facade_texture=texture
def build():
    corners=[[S,-S],[S,S],[-S,S],[-S,-S]]  # SE,NE,NW,SW; faces E,N,W,S
    b=B(corners)
    faces=[(corners[0],corners[1]),(corners[1],corners[2]),(corners[2],corners[3]),(corners[3],corners[0])]
    for a,c in faces:
        b.wall(a,c,EAVE)
        b.strip(a,c,1.44,1.72,"trim",0.11)   # smooth concrete belt course at 1st-floor sill
        b.strip(a,c,0.0,0.5,"trim",0.05)     # concrete foundation
        b.strip(a,c,EAVE-0.28,EAVE,"trim",0.5)  # wide-overhang enclosed soffit band
    # hipped roof, wide overhang, short E-W ridge, ventilator
    ov=S+0.58; r=1.35
    b.quad3("roof",[ov,-ov],EAVE,[ov,ov],EAVE,[r,0],RIDGE,[-r,0],RIDGE)      # east hip slope (trapezoid approx via quad)
    b.quad3("roof",[-ov,-ov],EAVE,[-ov,ov],EAVE,[-r,0],RIDGE,[r,0],RIDGE)
    b.tri3("roof",[ov,-ov],EAVE,[-ov,-ov],EAVE,[0,0],RIDGE)                  # south hip (peak approx)
    b.tri3("roof",[ov,ov],EAVE,[-ov,ov],EAVE,[0,0],RIDGE)
    b.post([0.7,0],0.22,RIDGE-0.15,RIDGE+0.75,"trim")                        # galvanized ventilator
    b.g.cone("trim",[0.7,RIDGE+0.75,0],0.34,0.35,segments=12)
    # brick chimney center of south wall
    b.g.box("trim",[0,4.6,S+0.15],[0.72,9.2,0.55])
    b.g.box("trim",[0,9.28,S+0.18],[1.0,0.16,0.75])
    def barred(a,c,t,w,h0,h1):
        b.rect(a,c,t,w,h0,h1,mull=0,bars=4)
        b.poly(a,c,t,w+0.24,[(-.5,h0-0.14),(.5,h0-0.14),(.5,h0-0.02),(-.5,h0-0.02)],"trim",0.09)  # concrete sill
        for hh in (h0+(h1-h0)*0.33,h0+(h1-h0)*0.66):
            b.poly(a,c,t,w,[(-.5,hh),(.5,hh),(.5,hh+0.04),(-.5,hh+0.04)],"trim",0.10)  # bar cross-rails
    for fi,(a,c) in enumerate(faces):
        for t in (0.2,0.5,0.8): barred(a,c,t,0.92,3.95,6.38)   # upper, to roofline
        for t in (0.18,0.82): barred(a,c,t,0.95,1.7,3.45)      # lower flanking porch
    def porch(a,c,kind):
        n,_=b.outward(a,c); d=[c[0]-a[0],c[1]-a[1]]; L=math.hypot(*d); d=[d[0]/L,d[1]/L]
        mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
        def pp(u,off): return [mid[0]+d[0]*u+n[0]*off,mid[1]+d[1]*u+n[1]*off]
        depth=1.8 if kind!="south" else 1.9
        # door center behind porch
        b.rect(a,c,0.5,0.95,0.45,2.55,mull=1)
        if kind in ("north","west","south"):  # clapboard-enclosed lower porch/shed
            hh=2.55 if kind!="south" else 2.3
            b.wall(pp(-1.05,depth),pp(1.05,depth),hh,mat="trim")
            b.wall(pp(-1.05,0),pp(-1.05,depth),hh,mat="trim"); b.wall(pp(1.05,0),pp(1.05,depth),hh,mat="trim")
            b.rect(pp(-1.05,depth),pp(1.05,depth),0.5,0.8,0.45,2.15,mull=1)  # enclosed-porch door/window
            for i in range(5):  # clapboard shadow lines
                b.strip(pp(-1.05,depth),pp(1.05,depth),0.5+i*0.42,0.56+i*0.42,"accent",0.03)
        else:  # east open: two round Doric columns + platform
            for u in (-1.28,1.28):
                b.post(pp(u,depth-0.15),0.14,0.35,2.85,"trim")
                b.g.box("trim",[pp(u,depth-0.15)[0],2.92,-pp(u,depth-0.15)[1]],[0.42,0.14,0.42])
            b.quad3("trim",pp(-1.55,0),0.35,pp(1.55,0),0.35,pp(1.55,depth+0.2),0.35,pp(-1.55,depth+0.2),0.35)
        # gable-front porch roof + pediment
        top=3.85 if kind!="south" else 3.45; eavep=2.95 if kind!="south" else 2.55
        b.quad3("roof",pp(-1.62,depth+0.25),eavep,pp(0,depth+0.25),top,pp(0,-0.1),top-0.15,pp(-1.62,-0.1),eavep-0.15)
        b.quad3("roof",pp(1.62,depth+0.25),eavep,pp(0,depth+0.25),top,pp(0,-0.1),top-0.15,pp(1.62,-0.1),eavep-0.15)
        b.tri3("trim",pp(-1.45,depth+0.18),eavep,pp(1.45,depth+0.18),eavep,pp(0,depth+0.18),top-0.08)
        if kind=="east":  # half-timbering: three exposed-aggregate panels
            for u in (-0.78,0,0.78):
                b.poly(pp(-1.45,depth+0.18),pp(1.45,depth+0.18),0.5+u/2.9,0.58,
                       [(-.5,eavep+0.12),(.5,eavep+0.12),(.5,eavep+0.52),(-.5,eavep+0.52)],"accent",0.05)
        if kind=="north":  # exposed rafter tails
            for u in (-1.0,-0.5,0,0.5,1.0): b.rail(pp(u,depth-0.3),pp(u,depth+0.45),eavep-0.12,"accent",0.07)
    porch(faces[0][0],faces[0][1],"east"); porch(faces[1][0],faces[1][1],"north")
    porch(faces[2][0],faces[2][1],"west"); porch(faces[3][0],faces[3][1],"south")
    return b
if __name__=="__main__":
    finish(build(),{"slug":REF,"name":"Fallon County Jail","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"East elevation","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":3,
      "wallColor":[0.85,0.81,0.74,1],"roofColor":[0.43,0.37,0.31,1],"accentColor":[0.24,0.22,0.20,1],
      "eaveHeightM":EAVE,"totalHeightM":9.36,
      "heightNote":"Manual model from nomination Section 7 + Photos pp.1,3,5,7,9 viewed. Documented 26ft-square 2-story jail, eave 6.5m/hip ridge 8.55m/chimney 9.36m by text+photo. WARNING: manifest GERS footprint is the 1976 courthouse complex (low/provisional), not the jail - rematch required before map placement. No generic generator, no photo textures."})
