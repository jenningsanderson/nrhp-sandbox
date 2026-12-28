#!/usr/bin/env python3
"""MANUAL bespoke model: Donovan--Mayer House (05001471), 1886/1926.
Read Section 7 + Photos PDF pp.1,3,5,7,11 (13,15 sheds/fence).
Evidence: 1200sqft wood-frame STUCCOED house, stone/concrete foundation,
complicated roofline, gable-front-and-wing from front (east): front-gable
bay across south side, open porch within the ell, north side-gable wing
paralleled by slightly wider side gable behind (west), both intersect
front gable, shed additions rear (west), asphalt shingles. Windows tall
wood 2-over-2 double-hung. East: two windows evenly spaced in south
front-gable bay, decorative picket shutters on outer sides (south of
south window, north of north). Five wooden steps to south side of porch;
porch shed roof north extending from side gable, shallow pediment south
side of porch roof, slope to midway on front gable; milled lumber column
at steps, turned spindle column NE corner, knee wall east side, round
wood frame + square four-light window in full north porch wall, multi-
light entry door + single window sheltered. South: two windows rear
two-thirds. West: shed pantry (entry east, small window), 1926 bedroom/
sleeping-porch north-west (single off-center + pair north), shed
additions N+S west. Garage/sheds/fence contributing but separate - not
modeled. OSM footprint ~16x11m incl additions/porch, notch NE = ell.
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
REF,GERS="05001471","67ac2a1f-fca9-4085-b434-2cb5f50ad0e1"
EAVE,RIDGE=3.05,5.35
def texture(color):
    img=Image.new("RGB",(128,128),tuple(int(c*255) for c in color[:3])); d=ImageDraw.Draw(img)
    import random; random.seed(1886)
    for _ in range(900):  # stucco speckle, no baked window
        x,y=random.randrange(128),random.randrange(128); t=random.randint(-14,14)
        d.point((x,y),fill=tuple(max(0,min(255,int(c*255)+t)) for c in color[:3]))
    buf=io.BytesIO(); img.save(buf,"JPEG",quality=72); return buf.getvalue()
bm.facade_texture=texture
def build():
    pts=footprint(GERS); b=B(pts)
    # pts: 0 NE-notch-top,1 NW,2 SW,3 SE,4 E-north,5 ell inner
    for i in range(len(pts)):
        b.wall(pts[i],pts[(i+1)%len(pts)],0.55,mat="trim")                 # stone/concrete foundation
        b.wall(pts[i],pts[(i+1)%len(pts)],EAVE,h0=0.55)                    # stucco walls
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    def gable_roof_x(xa,xb,ya,yb,ridge_y,h):
        # ridge E-W (front gable), slopes N+S, gable triangles E+W
        b.quad3("roof",[xa,ya],EAVE,[xb,ya],EAVE,[xb,ridge_y],h,[xa,ridge_y],h)
        b.quad3("roof",[xa,yb],EAVE,[xb,yb],EAVE,[xb,ridge_y],h,[xa,ridge_y],h)
        b.tri3("wall",[xb,ya],EAVE,[xb,yb],EAVE,[xb,ridge_y],h)
        b.tri3("wall",[xa,ya],EAVE,[xa,yb],EAVE,[xa,ridge_y],h)
    def gable_roof_y(xa,xb,ya,yb,ridge_x,h):
        # ridge N-S (side gable), slopes E+W, gable triangles N+S
        b.quad3("roof",[xa,ya],EAVE,[xa,yb],EAVE,[ridge_x,yb],h,[ridge_x,ya],h)
        b.quad3("roof",[xb,ya],EAVE,[xb,yb],EAVE,[ridge_x,yb],h,[ridge_x,ya],h)
        b.tri3("wall",[xa,yb],EAVE,[xb,yb],EAVE,[ridge_x,yb],h)
        b.tri3("wall",[xa,ya],EAVE,[xb,ya],EAVE,[ridge_x,ya],h)
    # intersecting roofs (complicated roofline): front gable south bay,
    # north-east side gable, wider rear side gable west
    gable_roof_x(x0-0.25,x1+0.3,y0-0.25,-0.2,(y0-0.2)/2,RIDGE)
    gable_roof_y(0.2,5.1,-0.6,y1-0.6,2.65,4.8)  # east slope ends at porch back wall
    gable_roof_y(x0-0.25,0.4,-0.6,y1+0.25,-4.6,4.85)
    # shed additions rear/west: low shed roof strip + walls proud of west edge
    b.quad3("roof",[x0-0.9,y0+1.2],2.45,[x0-0.9,y1-0.8],2.45,[x0+0.2,y1-0.8],3.0,[x0+0.2,y0+1.2],3.0)
    b.wall([x0-0.85,y0+1.2],[x0-0.85,y1-0.8],2.45)
    # east front: two tall windows in south front-gable bay + outer picket shutters
    E=[pts[3],pts[4]]
    for t in (0.22,0.48): b.rect(E[0],E[1],t,0.95,1.05,2.75,mull=1)
    b.poly(E[0],E[1],0.12,0.42,[(-.5,1.05),(.5,1.05),(.5,2.75),(-.5,2.75)],"accent",0.06)  # shutter S of S win
    b.poly(E[0],E[1],0.58,0.42,[(-.5,1.05),(.5,1.05),(.5,2.75),(-.5,2.75)],"accent",0.06)  # shutter N of N win
    # porch in ell (NE): recessed dark back, door + window, columns, knee wall, pediment, steps
    b.rect(E[0],E[1],0.72,0.95,0.55,2.6,mull=2)      # multi-light entry door
    b.rect(E[0],E[1],0.90,0.9,1.05,2.65,mull=1)      # porch window
    px=x1+0.55
    b.post([px,0.4],0.09,0.55,2.95,"trim")            # milled column at steps
    b.post([px,3.6],0.07,0.9,2.95,"trim")             # turned spindle NE (slender)
    b.wall([px,1.0],[px,3.7],0.92,mat="wall",h0=0.5)  # knee wall east
    # porch shed roof + shallow pediment over south/steps side
    b.quad3("roof",[x1-1.6,-0.2],3.45,[x1-1.6,4.2],3.3,[px+0.35,4.2],2.95,[px+0.35,-0.2],3.1)
    b.tri3("wall",[px+0.35,-0.2],3.1,[px+0.35,1.9],3.02,[px+0.35,0.85],3.62)  # pediment
    for i in range(5):  # five wooden steps, south side of porch
        b.g.box("trim",[px-0.2,0.5-i*0.1,-(-0.55-i*0.32)],[1.15,0.1,0.34])
    # round window in north porch wall (ell inner segment 5->4 faces north)
    b.disc(pts[5],pts[4],0.45,1.25,2.0,"accent",0.09,ring=True)
    b.poly(pts[5],pts[4],0.45,0.62,[(-.5,1.69),(.5,1.69),(.5,2.31),(-.5,2.31)],"trim",0.11)  # square 4-light in round frame
    b.poly(pts[5],pts[4],0.45,0.62,[(-.5,1.97),(.5,1.97),(.5,2.03),(-.5,2.03)],"accent",0.13)
    # south elevation: two windows rear two-thirds
    for t in (0.68,0.88): b.rect(pts[2],pts[3],t,0.9,1.05,2.65,mull=1)
    # north elevation: sleeping-porch pair + single
    for t in (0.25,0.45,0.75): b.rect(pts[0],pts[1],t,0.9,1.05,2.65,mull=1)
    # west shed additions: pantry entry + small windows
    b.rect([x0-0.85,y0+1.2],[x0-0.85,y1-0.8],0.3,0.85,0.4,2.25,mull=0)
    for t in (0.55,0.8): b.rect([x0-0.85,y0+1.2],[x0-0.85,y1-0.8],t,0.8,1.1,2.1,mull=1)
    # chimneys: small at front-gable ridge junction (photo p.1), metal flue rear (p.5)
    b.g.box("trim",[1.2,5.15,-(-3.6)],[0.55,1.1,0.55])
    b.post([-4.6,2.2],0.14,4.6,6.15,"accent")
    return b
if __name__=="__main__":
    finish(build(),{"slug":REF,"name":"Donovan--Mayer House","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"East front elevation","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.84,0.80,0.72,1],"roofColor":[0.31,0.30,0.29,1],"accentColor":[0.17,0.21,0.19,1],
      "eaveHeightM":EAVE,"totalHeightM":RIDGE,
      "heightNote":"Manual model from nomination Section 7 + Photos pp.1,3,5,7,11 viewed. Gable-front-and-wing stucco house on OSM footprint; eave 3.05m/front ridge 5.35m photo proportion (Overture height 5.02m). Intersecting side gables + porch-in-ell + round porch window. No generic generator, no photo textures."})
