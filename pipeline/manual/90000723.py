#!/usr/bin/env python3
"""MANUAL bespoke model: Summit Lodge (90000723), main cabin 1920.
Read Section 7 + Photos PDF pp.1,3,5,7,9 (captions pp.2,4,6,8).
Evidence: wood frame, rough board-and-batten (1x4/1x12), 60x25ft with
5ft jog at north end, log pier foundation, east-facing slope, stone
retaining wall east, rolled GREEN asphalt roof, full-width front porch
length of east elevation, log supports + decorative unpeeled log
railings, letter "M" in log at center of porch railing, massive stone
chimney ground-to-through-porch-roof at northern end, double fireplaces
(porch + interior), 6-light wooden sliding sash, large plate glass at
north end (1970s), five-panel fir doors. Dining hall/generator/woodshed
are separate/noncontributing or uncounted - not modeled. ML footprint
rectangle 17.4x10.1m read as cabin+porch; ridge N-S from south-elevation
photo p.5 and looking-NE photo p.7.
"""
import io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[2]
def footprint(gers):
    cache = json.loads((ROOT/".cache-nrhp-match/overture-montana.json").read_text())
    b = [x for x in cache["buildings"] if x["id"] == gers][0]
    raw = bytes.fromhex(b["geometry_wkb_hex"]); en = "<" if raw[0] == 1 else ">"
    assert struct.unpack_from(en+"I", raw, 1)[0] == 3, "polygon expected"
    n = struct.unpack_from(en+"I", raw, 9)[0]
    coords = [struct.unpack_from(en+"dd", raw, 13+i*16) for i in range(n)][:-1]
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
REF,GERS="90000723","bdf61312-c44d-4ecf-9fe2-ca45840e00e6"
EAVE,RIDGE,PORCH_H=2.9,4.7,2.78
def texture(color):
    img=Image.new("RGB",(128,128),tuple(int(c*255) for c in color[:3])); d=ImageDraw.Draw(img)
    for x in range(0,128,16):  # board-and-batten: wide board + narrow batten shadow
        d.line([(x,0),(x,128)],fill=(52,40,28),width=3); d.line([(x+4,0),(x+4,128)],fill=(96,76,54),width=1)
    buf=io.BytesIO(); img.save(buf,"JPEG",quality=72); return buf.getvalue()
bm.facade_texture=texture
def build():
    pts=footprint(GERS); b=B(pts)
    A,Bc,C,D=pts  # S, E, N, W corners; long axis S->N, porch on NE (B-C) side
    def pt(s,t):  # s 0 south..1 north, t 0 SW wall..1 NE porch edge
        lo=[A[0]+(Bc[0]-A[0])*t, A[1]+(Bc[1]-A[1])*t]
        hi=[D[0]+(C[0]-D[0])*t, D[1]+(C[1]-D[1])*t]
        return [lo[0]+(hi[0]-lo[0])*s, lo[1]+(hi[1]-lo[1])*s]
    T=0.76  # main-cabin NE wall; porch strip beyond (25ft cabin + ~2.4m porch = footprint)
    # main walls (raised on log piers, east slope: floor 0.55)
    b.wall(pt(0,0),pt(1,0),EAVE,h0=0.45)            # west
    b.wall(pt(0,T),pt(1,T),EAVE,h0=0.55)            # east wall behind porch
    b.wall(pt(0,0),pt(0,T),EAVE,h0=0.45)            # south gable end
    b.wall(pt(1,0),pt(1,T),EAVE,h0=0.45)            # north end (5ft jog not in ML footprint)
    for s in (0.05,0.3,0.55,0.8,0.97):
        b.post(pt(s,0.02),0.14,0,0.5,"accent"); b.post(pt(s,T-0.02),0.14,0,0.6,"accent")
    # gable triangles S + N, ridge along long axis
    for s in (0,1):
        b.tri3("wall",pt(s,0),EAVE,pt(s,T),EAVE,pt(s,T/2),RIDGE)
    # main roof slopes, green rolled asphalt, slight overhang
    b.quad3("roof",pt(-0.02,-0.03),EAVE,pt(1.02,-0.03),EAVE,pt(1.02,T/2),RIDGE,pt(-0.02,T/2),RIDGE)
    b.quad3("roof",pt(-0.02,T/2),RIDGE,pt(1.02,T/2),RIDGE,pt(1.02,T+0.03),EAVE+0.15,pt(-0.02,T+0.03),EAVE+0.15)
    # full-width east porch: shed roof, deck, log posts + unpeeled log railings
    b.quad3("roof",pt(-0.01,T),3.25,pt(1.01,T),3.25,pt(1.01,1.04),PORCH_H,pt(-0.01,1.04),PORCH_H)
    b.quad3("trim",pt(0,T),0.88,pt(1,T),0.88,pt(1,1.0),0.88,pt(0,1.0),0.88)  # deck
    b.strip(pt(0,1),pt(1,1),0.0,0.82,"trim",0.05)   # stone retaining wall, east
    posts=[0.03,0.2,0.37,0.54,0.71,0.88,0.98]
    for s in posts: b.post(pt(s,0.97),0.11,0,PORCH_H,"accent")
    for h in (1.28,1.72):  # two log rails (photo east elevation)
        for s0,s1 in zip(posts,posts[1:]): b.rail(pt(s0,0.97),pt(s1,0.97),h)
    # letter "M" in log pieces, center of porch railing (text)
    a,bm_=pt(0.44,1.0),pt(0.56,1.0)
    for (u0,h0,u1,h1) in [(-.5,0.95,-.5,1.95),(-.5,1.95,0,1.25),(0,1.25,.5,1.95),(.5,1.95,.5,0.95)]:
        b.poly(a,bm_,0.5,2.1,[(u0,h0),(u1,h1),(u1,h1+0.09),(u0,h0+0.09)],"accent",0.10)
    # massive stone chimney, north end, ground through porch roof; exterior fireplace
    cp=pt(0.90,0.88); yaw=math.atan2(-(pt(1,0)[1]-pt(0,0)[1]),pt(1,0)[0]-pt(0,0)[0])
    b.g.box("trim",[cp[0],2.8,-cp[1]],[1.45,5.6,1.45],yaw=yaw)
    b.g.box("roof",[cp[0],5.68,-cp[1]],[1.35,0.16,1.35],yaw=yaw)
    b.rect(pt(0.84,0.97),pt(0.96,0.97),0.5,0.7,1.15,1.95,mull=0)  # porch fireplace opening
    # east wall: 6-light sliding sash + five-panel fir doors onto porch
    ea,eb=pt(0,T),pt(1,T)
    for t in (0.14,0.30,0.62,0.78): b.rect(ea,eb,t,1.25,1.05,2.5,mull=2)
    for t in (0.46,0.92): b.rect(ea,eb,t,0.92,0.6,2.45,mat="accent",mull=0)
    # south gable end: wide multi-light window (photo) + small window
    b.rect(pt(0,0),pt(0,T),0.38,1.9,1.25,2.3,mull=3)
    b.rect(pt(0,0),pt(0,T),0.78,0.8,1.35,2.25,mull=1)
    # north end: large plate-glass window (1970s, text)
    b.rect(pt(1,0),pt(1,T),0.45,1.8,1.15,2.4,mull=1)
    # west wall small 6-light windows (photo looking NE)
    for t in (0.22,0.48,0.74): b.rect(pt(1,0),pt(0,0),t,0.95,1.35,2.3,mull=2)
    return b
if __name__=="__main__":
    finish(build(),{"slug":REF,"name":"Summit Lodge","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"East elevation","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":3,
      "wallColor":[0.42,0.33,0.24,1],"roofColor":[0.27,0.40,0.31,1],"accentColor":[0.20,0.15,0.11,1],
      "eaveHeightM":EAVE,"totalHeightM":5.76,
      "heightNote":"Manual model from nomination Section 7 + Photos pp.1,3,5,7,9 viewed. 60x25ft cabin + east porch in ML footprint (17.4x10.1m); eave 2.9m/ridge 4.7m photo proportion (Overture height 4.21m), stone chimney 5.76m. No generic generator, no photo textures."})
