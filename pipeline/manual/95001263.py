#!/usr/bin/env python3
"""MANUAL bespoke model: Childs Carriage House (95001263), 1872 stone barn.
Read Section 7 + Photos PDF pp.1,3,5,7,9. Evidence: small 1.5-story
coursed native stone, rectangular mass, CLIPPED gable (jerkinhead) roof
wood shingle, heavy cut-stone quoins SE corner (repair), segmental brick
arches + heavy wooden sills, windows originally 2-over-2 now fixed panes.
Primary facade south to Sixth Ave: central carriage entrance, heavy
wooden lintel, glass doors replacing originals, gabled dormer centered
above (converted from shed/beadboard, wood shingle), east-offset former
panelled door infilled to fixed window. East side: doorway + window
first floor, pair of windows in gable. West: three small first-floor
windows, larger centered unit beneath gable second story. Footprint
(OSM, rotated Helena grid): SE long edge = south facade, NE/SW short
edges = east/west gable ends, NW long edge = rear (fenestration inferred).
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
REF,GERS="95001263","b51f0a49-6558-4dbf-9bbe-78dd14246cd1"
EAVE,RIDGE,CLIP=4.3,7.05,5.9
def texture(color):
    img=Image.new("RGB",(160,128),tuple(int(c*255) for c in color[:3])); d=ImageDraw.Draw(img)
    import random; random.seed(1872)
    for row,y in enumerate(range(0,128,16)):  # coursed native stone
        x=-(row%2)*24
        while x<160:
            w=random.choice([34,44,54]); tone=random.randint(-28,28)
            d.rectangle([x+1,y+1,x+w-2,y+14],fill=tuple(max(0,min(255,int(c*255)+tone)) for c in color[:3]),outline=(74,68,60))
            x+=w
    buf=io.BytesIO(); img.save(buf,"JPEG",quality=74); return buf.getvalue()
bm.facade_texture=texture
def build():
    pts=footprint(GERS); b=B(pts)
    SE,NE,NW,SW=pts[0],pts[1],pts[2],pts[3]
    def lerp(a,c,t): return [a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t]
    def pt(s,t): return lerp(lerp(SE,NE,s),lerp(NW,SW,s),t)  # s SE->NE long, t SE facade->NW rear... check below
    # NOTE pt(s,0)=SE-NE facade, pt(s,1)=NW-SW rear reversed; use explicit edges for openings.
    for i in range(len(pts)): b.wall(pts[i],pts[(i+1)%len(pts)],EAVE)
    # clipped-gable ends: truncated gable wall + clip roof plane to inset ridge ends
    ridge_a,ridge_b=lerp(SE,NE,0.16),lerp(SE,NE,0.84)  # plan of ridge ends (x along long axis)
    # ridge plan line at mid-depth:
    def mid(s): return lerp(lerp(SE,NE,s),lerp(SW,NW,s),0.5)
    ra,rb=mid(0.08),mid(0.92)
    for end_a,end_b,r in [(SW,SE,ra),(NE,NW,rb)]:
        # gable wall: trapezoid eave->clip width
        c1,c2=lerp(end_a,end_b,0.30),lerp(end_a,end_b,0.70)
        b.quad3("wall",end_a,EAVE,end_b,EAVE,c2,CLIP,c1,CLIP)
        b.quad3("roof",c1,CLIP,c2,CLIP,r,RIDGE,r,RIDGE)  # clip (jerkinhead) plane
    # main roof slopes with overhang
    def out(s,t,ds=0.0):
        p=lerp(lerp(SE,NE,s),lerp(SW,NW,s),t); return p
    b.quad3("roof",out(-0.02,-0.035),EAVE-0.05,out(1.02,-0.035),EAVE-0.05,rb,RIDGE,ra,RIDGE)
    b.quad3("roof",out(-0.02,1.035),EAVE-0.05,out(1.02,1.035),EAVE-0.05,rb,RIDGE,ra,RIDGE)
    def seg_arch(a,c,t,w,h0,h1):
        # segmental brick arch band + heavy wooden sill + fixed pane
        o=[(-.5,h1),( -.5,h1+0.16)]
        for i in range(9):
            ang=math.pi*i/8; o.append((-0.5*math.cos(ang),h1+0.16+0.20*math.sin(ang)))
        o.append((.5,h1))
        b.poly(a,c,t,w+0.34,o,"trim",0.06)
        b.rect(a,c,t,w,h0,h1,mull=1)
        b.poly(a,c,t,w+0.3,[(-.5,h0-0.17),(.5,h0-0.17),(.5,h0-0.03),(-.5,h0-0.03)],"accent",0.09)
    # south (SE) facade: central carriage entrance, lintel, glass doors; east infilled door-window
    seg_arch(SE,NE,0.50,3.2,0.05,3.0)
    b.poly(SE,NE,0.50,3.5,[(-.5,3.02),(.5,3.02),(.5,3.24),(-.5,3.24)],"accent",0.10)  # heavy lintel
    b.poly(SE,NE,0.50,0.09,[(-.5,0.05),(.5,0.05),(.5,3.0),(-.5,3.0)],"trim",0.10)
    seg_arch(SE,NE,0.80,0.95,0.95,2.55)
    # central gabled dormer above entrance, wood-shingle cheeks/roof
    dc=lerp(SE,NE,0.5); n,_=b.outward(SE,NE); dvec=[(NE[0]-SE[0]),(NE[1]-SE[1])]; L=math.hypot(*dvec); dvec=[dvec[0]/L,dvec[1]/L]
    def dp(u,off): return [dc[0]+dvec[0]*u+n[0]*off,dc[1]+dvec[1]*u+n[1]*off]
    b.wall(dp(-1.1,0.8),dp(1.1,0.8),6.15,h0=4.0)          # dormer front
    b.tri3("wall",dp(-1.1,0.8),6.15,dp(1.1,0.8),6.15,dp(0,0.8),6.9)
    b.quad3("wall",dp(-1.1,0.8),4.0,dp(-1.1,-1.8),4.0,dp(-1.1,-1.8),6.3,dp(-1.1,0.8),6.15)
    b.quad3("wall",dp(1.1,0.8),4.0,dp(1.1,-1.8),4.0,dp(1.1,-1.8),6.3,dp(1.1,0.8),6.15)
    b.quad3("roof",dp(-1.28,0.95),6.2,dp(0,0.95),6.97,dp(0,-1.9),6.97,dp(-1.28,-1.9),6.2)
    b.quad3("roof",dp(1.28,0.95),6.2,dp(0,0.95),6.97,dp(0,-1.9),6.97,dp(1.28,-1.9),6.2)
    b.rect(dp(-1.1,0.8),dp(1.1,0.8),0.5,1.05,4.45,5.95,mull=1)
    # east (NE) gable end: door + window, pair in gable
    seg_arch(NE,NW,0.32,0.95,0.05,2.35); seg_arch(NE,NW,0.68,0.9,1.0,2.5)
    seg_arch(NE,NW,0.36,0.8,4.75,5.95); seg_arch(NE,NW,0.64,0.8,4.75,5.95)
    # west (SW) gable end: three small + larger centered upper (photos pp.3,5)
    seg_arch(pts[3],pts[4],0.35,0.78,1.25,2.45); seg_arch(pts[3],pts[4],0.78,0.78,1.25,2.45); seg_arch(pts[6],SE,0.5,0.78,1.25,2.45)  # on actual stepped west wall, not chord
    seg_arch(SW,SE,0.5,1.25,4.55,6.0)
    # rear (NW) inferred: two small segmental windows
    for t in (0.3,0.7): seg_arch(NW,SW,t,0.85,1.3,2.5)
    # heavy cut-stone quoins, SE corner: alternating blocks both faces
    for i in range(7):
        h0=0.15+i*0.58
        b.poly(SE,NE,0.018,0.55,[(-.5,h0),(.5,h0),(.5,h0+0.42),(-.5,h0+0.42)],"trim",0.06)
        b.poly(SW,SE,0.982,0.55,[(-.5,h0),(.5,h0),(.5,h0+0.42),(-.5,h0+0.42)],"trim",0.06)
    return b
if __name__=="__main__":
    finish(build(),{"slug":REF,"name":"Childs Carriage House","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"South facade","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.54,0.49,0.42,1],"roofColor":[0.34,0.29,0.24,1],"accentColor":[0.20,0.22,0.24,1],
      "eaveHeightM":EAVE,"totalHeightM":RIDGE,
      "heightNote":"Manual model from nomination Section 7 + Photos pp.1,3,5,7,9 viewed. Clipped-gable stone barn on OSM footprint; eave 4.3m/ridge 7.05m by photo proportion vs carriage door (Overture height 5.57m, manifest total 8.05m generic). No generic generator, no photo textures."})
