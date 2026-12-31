#!/usr/bin/env python3
"""Pemberton, Sarah H., House (100001557), 1121 N. 2nd St., Phoenix.
Evidence: Two-story brick American Foursquare/Prairie, 38x47 ft, low hip roof broad overhang hip dormers front/rear, full-width front porch on four brick piers with open second-floor balcony wood balustrade, exposed brick, raised stuccoed concrete foundation, horizontal water table.
MATCH: candidate score 90.0 dist 0.0m area 3375m2 GERS f86c0349-c2d2-47e6-9b95-898023fbe343; identity_held merged footprint (Illuminate 3375m2); block shrunk to documented 38x47ft offset to NRHP point within merged footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame u 11.6m at 89.7deg, v 14.3m. Individually sculpted, explicit dimensions; no generator."""
import math, sys
from pathlib import Path
REF="100001557"; NAME='Pemberton, Sarah H., House'; GERS="f86c0349-c2d2-47e6-9b95-898023fbe343"
ANG=89.7; EAVE=6.4; TOTAL=8.6; W=11.60; D=14.30
U0=5.87; U1=17.47; V0=-19.99; V1=-5.69
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.35, 0.3, 0.27, 1]; ACCENT=[0.1, 0.12, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-112.06997379,33.45898748)
FOOTPRINTS=[{"gersId":"f86c0349-c2d2-47e6-9b95-898023fbe343","version":2,"outline":[[-112.0696138, 33.4593815], [-112.070255, 33.4593847], [-112.0702558, 33.4592606], [-112.0702623, 33.4592605], [-112.0702625, 33.4592098], [-112.0702445, 33.4592098], [-112.0702447, 33.4591511], [-112.0702206, 33.4591511], [-112.0702211, 33.4590153], [-112.0702566, 33.4590158], [-112.0702569, 33.4588079], [-112.0702222, 33.4588076], [-112.0702225, 33.4587906], [-112.0701697, 33.4587898], [-112.0701694, 33.4588062], [-112.0700529, 33.4588054], [-112.0700532, 33.4587889], [-112.0699998, 33.4587886], [-112.0699998, 33.4588066], [-112.0699368, 33.4588064], [-112.0699371, 33.4587891], [-112.0698781, 33.4587885], [-112.0698777, 33.4588106], [-112.0698445, 33.4588108], [-112.0698177, 33.4588373], [-112.0697838, 33.4588371], [-112.0697847, 33.4588712], [-112.0697675, 33.4588899], [-112.0697406, 33.4588894], [-112.0697406, 33.4589518], [-112.0697237, 33.4589518], [-112.0697228, 33.4589971], [-112.0696935, 33.458997], [-112.0695954, 33.4593538], [-112.0696147, 33.459354], [-112.0696138, 33.4593815]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000240000006b96708d74045cc097715303cdba40405ad8d30e7f045cc032642b1ecdba4040add62e127f045cc0b1ab240dc9ba40401229722d7f045cc01cec4d0cc9ba4040a7e8482e7f045cc058800063c7ba4040548ec9e27e045cc058800063c7ba4040e94da0e37e045cc012369776c5ba40405a208b7e7e045cc012369776c5ba40404effa3807e045cc08bee6a03c1ba404000d589157f045cc074ac9c07c1ba404060f4cb167f045cc0bed29e37baba4040011d41857e045cc000941a35baba4040603c83867e045cc02a5b7fa6b9ba4040e3aa0da97d045cc0835ec99fb9ba4040848bcba77d045cc0dc195c29baba40405b9f28bf7b045cc0361da622baba4040bbbe6ac07b045cc048a23c98b9ba404080ee70e07a045cc08963b895b9ba404080ee70e07a045cc03018b72cbaba40405c3233d879045cc00699092bbaba4040bc5175d979045cc07121ea99b9ba4040398dfee178045cc0f4a3e194b9ba4040100e51e078045cc07107454ebaba40408dd3105578045cc09b86f24fbaba4040a58ba8e477045cc0acd73e2ebbba404099b2785677045cc08258912cbbba4040b7103f5a77045cc0c3899e4abcba4040b7b41a1277045cc07c7b7ce7bcba4040050d47a176045cc093bd4ae3bcba4040050d47a176045cc05db8bdeebeba404064d0645a76045cc05db8bdeebeba404046729e5676045cc0bbbabe6ac0ba40409acfb9db75045cc026fbe769c0ba4040eebc434074045cc08c25f61accba404089f4369174045cc0b5a4a31cccba40406b96708d74045cc097715303cdba4040",-112.06997379,33.45898748)
T,_th=uv_transform(ANG)
# --- Stage-5 fix primitives (judge round): every plane panelized ~1.6 m so the
# painter-sorted renderer reads true depth/valleys; openings are flat dark
# strip panels (sub-panelled, trim backing) on modelled wall planes only --
# no fan/bowtie accent polygons, no bbox-wall opening rows.
def _q(s,pts,mat):
    nu=max(1,math.ceil(max(math.dist(pts[0],pts[1]),math.dist(pts[3],pts[2]))/1.6))
    nv=max(1,math.ceil(max(math.dist(pts[1],pts[2]),math.dist(pts[0],pts[3]))/1.6))
    def mix(i,j):
        a,b=i/nu,j/nv
        return P(s.T(*[pts[0][k]*(1-a)*(1-b)+pts[1][k]*a*(1-b)+pts[2][k]*a*b+pts[3][k]*(1-a)*b for k in (0,1)]),
                 pts[0][2]*(1-a)*(1-b)+pts[1][2]*a*(1-b)+pts[2][2]*a*b+pts[3][2]*(1-a)*b)
    for i in range(nu):
        for j in range(nv):
            s.B.g.quad(mat,mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1),u=1,v=1)
def _tri(s,a,b,c,mat):
    n=max(1,math.ceil(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/1.6))
    def mix(i,j):
        k=n-i-j; p=tuple((a[q]*k+b[q]*i+c[q]*j)/n for q in range(3)); return P(s.T(p[0],p[1]),p[2])
    for i in range(n):
        for j in range(n-i):
            s.B.g.triangle(mat,mix(i,j),mix(i+1,j),mix(i,j+1))
            if i+j<n-1: s.B.g.triangle(mat,mix(i+1,j),mix(i+1,j+1),mix(i,j+1))
def _wall(s,a,b,h0,h1,mat="wall",off=0.0,out=(0,0)):
    a=(a[0]+out[0]*off,a[1]+out[1]*off); b=(b[0]+out[0]*off,b[1]+out[1]*off)
    _q(s,[(a[0],a[1],h0),(b[0],b[1],h0),(b[0],b[1],h1),(a[0],a[1],h1)],mat)
def _block(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    if "N" in sides: _wall(s,(u0,v1),(u1,v1),h0,h1,mat,out=(0,1))
    if "S" in sides: _wall(s,(u1,v0),(u0,v0),h0,h1,mat,out=(0,-1))
    if "E" in sides: _wall(s,(u1,v0),(u1,v1),h0,h1,mat,out=(1,0))
    if "W" in sides: _wall(s,(u0,v1),(u0,v0),h0,h1,mat,out=(-1,0))
def _cap(s,u0,u1,v0,v1,h,mat="roof"):
    _q(s,[(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h)],mat)
def _slab(s,u0,u1,v0,v1,h0,h1,mat="trim"):
    _block(s,u0,u1,v0,v1,h0,h1,mat); _cap(s,u0,u1,v0,v1,h1,mat)
def _band(s,u0,u1,v0,v1,h0,h1,mat="trim",off=0.07):
    _wall(s,(u0,v1),(u1,v1),h0,h1,mat,off,(0,1)); _wall(s,(u1,v0),(u0,v0),h0,h1,mat,off,(0,-1))
    _wall(s,(u1,v0),(u1,v1),h0,h1,mat,off,(1,0)); _wall(s,(u0,v1),(u0,v0),h0,h1,mat,off,(-1,0))
def _open(s,a,b,out,c,w,h0,h1,mat="accent",mull=1,arch=False,trim=True,bars=0):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); d=((b[0]-a[0])/L,(b[1]-a[1])/L)
    def strip(c0,c1,hh0,hh1,m,off):
        p=(a[0]+d[0]*c0,a[1]+d[1]*c0); q=(a[0]+d[0]*c1,a[1]+d[1]*c1)
        _wall(s,p,q,hh0,hh1,m,off,out)
    top=h1-(w/2 if arch else 0)
    if trim: strip(c-w/2-0.09,c+w/2+0.09,h0-0.07,top+0.07,"trim",0.16)
    nx=max(1,math.ceil(w/0.55)); nz=max(1,math.ceil((top-h0)/0.85))
    for i in range(nx):
        for j in range(nz):
            strip(c-w/2+w*i/nx,c-w/2+w*(i+1)/nx,h0+(top-h0)*j/nz,h0+(top-h0)*(j+1)/nz,mat,0.23)
    if arch:
        r=w/2
        if trim:
            for j in range(5):
                y0=top+r*j/5; y1=top+r*(j+1)/5; ym=(y0+y1)/2-top
                ww=2*math.sqrt(max(0.01,(r+0.09)**2-ym*ym))
                strip(c-ww/2,c+ww/2,y0,y1+0.02,"trim",0.16)
        for j in range(5):
            y0=top+r*j/5; y1=top+r*(j+1)/5; ym=(y0+y1)/2-top
            ww=2*math.sqrt(max(0.01,r*r-ym*ym))
            strip(c-ww/2,c+ww/2,y0,y1+0.02,mat,0.23)
    for k in range(1,mull+1):
        cc=c-w/2+w*k/(mull+1); strip(cc-0.035,cc+0.035,h0,top,"trim",0.29)
    if bars:
        for k in range(bars):
            cc=c-w/2+w*(k+0.5)/bars; strip(cc-0.025,cc+0.025,h0,h1,"trim",0.30)
    if top-h0>1.1: strip(c-w/2,c+w/2,(h0+top)/2-0.035,(h0+top)/2+0.035,"trim",0.29)
def _wins(s,a,b,out,centers,w,h0,h1,**kw):
    for c in centers: _open(s,a,b,out,c,w,h0,h1,**kw)
def _gable(s,u0,u1,v0,v1,eave,ridge,axis="u",over=0.45,mat="roof",gmat="wall",ends="both"):
    if axis=="u":
        vm=(v0+v1)/2
        _q(s,[(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge)],mat)
        _q(s,[(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge)],mat)
        if ends in ("both","lo"): _tri(s,(u0,v0,eave),(u0,v1,eave),(u0,vm,ridge),gmat)
        if ends in ("both","hi"): _tri(s,(u1,v1,eave),(u1,v0,eave),(u1,vm,ridge),gmat)
    else:
        um=(u0+u1)/2
        _q(s,[(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v1+over,ridge),(um,v0-over,ridge)],mat)
        _q(s,[(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v0-over,ridge),(um,v1+over,ridge)],mat)
        if ends in ("both","lo"): _tri(s,(u0,v0,eave),(u1,v0,eave),(um,v0,ridge),gmat)
        if ends in ("both","hi"): _tri(s,(u1,v1,eave),(u0,v1,eave),(um,v1,ridge),gmat)
def _hip(s,u0,u1,v0,v1,eave,top,inset,over=0.45,mat="roof"):
    u0-=over;u1+=over;v0-=over;v1+=over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2;a,b=u0+inset,u1-inset
        _q(s,[(u0,v0,eave),(u1,v0,eave),(b,vm,top),(a,vm,top)],mat)
        _q(s,[(u1,v1,eave),(u0,v1,eave),(a,vm,top),(b,vm,top)],mat)
        _tri(s,(u1,v0,eave),(u1,v1,eave),(b,vm,top),mat); _tri(s,(u0,v1,eave),(u0,v0,eave),(a,vm,top),mat)
    else:
        um=(u0+u1)/2;a,b=v0+inset,v1-inset
        _q(s,[(u1,v0,eave),(u1,v1,eave),(um,b,top),(um,a,top)],mat)
        _q(s,[(u0,v1,eave),(u0,v0,eave),(um,a,top),(um,b,top)],mat)
        _tri(s,(u0,v1,eave),(u1,v1,eave),(um,b,top),mat); _tri(s,(u1,v0,eave),(u0,v0,eave),(um,a,top),mat)
def _shed(s,u0,u1,v0,v1,hv0,hv1,over=0.3,mat="roof"):
    _q(s,[(u0-over,v0-over,hv0),(u1+over,v0-over,hv0),(u1+over,v1+over,hv1),(u0-over,v1+over,hv1)],mat)
    _tri(s,(u0,v0,hv0),(u0,v1,hv1),(u0,v1,hv0),"wall"); _tri(s,(u1,v1,hv1),(u1,v0,hv0),(u1,v1,hv0),"wall")
def _flat(s,u0,u1,v0,v1,top,roof_h,coping="roof"):
    # pale roof cap inset behind parapet (walls already rise to top), coping strips on parapet
    _cap(s,u0+0.45,u1-0.45,v0+0.45,v1-0.45,roof_h,"trim")  # pale inset cap
    _slab(s,u0-0.06,u1+0.06,v1-0.32,v1+0.06,top-0.1,top,coping)
    _slab(s,u0-0.06,u1+0.06,v0-0.06,v0+0.32,top-0.1,top,coping)
    _slab(s,u1-0.32,u1+0.06,v0,v1,top-0.1,top,coping)
    _slab(s,u0-0.06,u0+0.32,v0,v1,top-0.1,top,coping)
def _chim(s,u,v,h0,h1,w=0.85,mat="wall"):
    _slab(s,u-w/2,u+w/2,v-w/2,v+w/2,h0,h1-0.14,mat)
    _slab(s,u-w/2-0.1,u+w/2+0.1,v-w/2-0.1,v+w/2+0.1,h1-0.14,h1,"trim")
def _rail(s,a,b,h0,h1,n=11):
    _wall(s,a,b,h1-0.09,h1,"trim",0.0,(0,0))
    for i in range(n):
        t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.column(u,v,h0,h1-0.05,0.03,mat="accent")
def _arcade(s,a,b,out,h0,h1,n=3):
    # spandrel beam + stepped basket/arch trim between supports (attached porch front)
    _wall(s,a,b,h1-0.42,h1,"wall",0.0,out)
    L=math.hypot(b[0]-a[0],b[1]-a[1]); d=((b[0]-a[0])/L,(b[1]-a[1])/L)
    for k in range(n):
        c0=L*k/n; c1=L*(k+1)/n; cc=(c0+c1)/2; r=(c1-c0)/2-0.18
        for j in range(5):
            yy=h1-0.42-0.34*(j/5); ww=2*math.sqrt(max(0.02,r*r-(0.34*(j+0.5)/5)**2)) if j<4 else r*1.2
            p=(a[0]+d[0]*(cc-ww/2),a[1]+d[1]*(cc-ww/2)); q=(a[0]+d[0]*(cc+ww/2),a[1]+d[1]*(cc+ww/2))
            _wall(s,p,q,yy-0.09,yy,"trim",0.03,out)
def build():
    s=UVSculptor(PTS,T,_th)
    # Documented 11.6x14.3 m Foursquare block inside merged footprint.
    _block(s,5.87,17.47,-19.99,-5.69,0,6.4); _hip(s,5.87,17.47,-19.99,-5.69,6.4,8.6,inset=3.9,over=0.6)
    _band(s,5.87,17.47,-19.99,-5.69,0,0.75,"trim",0.09)  # raised stucco foundation/water table
    # full-width porch + open balcony attached to front (v=-5.69) wall
    _slab(s,5.87,17.47,-5.69,-3.45,0,0.35,"trim")
    _slab(s,5.87,17.47,-5.69,-3.45,3.15,3.35,"trim")
    for u in (6.25,9.9,13.5,17.1): _slab(s,u-0.3,u+0.3,-3.95,-3.45,0.35,3.15,"wall")  # brick piers
    for u in (6.25,9.9,13.5,17.1): s.column(u,-3.65,3.35,5.9,0.11,mat="trim")
    _slab(s,5.87,17.47,-5.69,-3.35,5.9,6.08,"roof")
    _rail(s,(5.95,-3.55),(17.4,-3.55),3.35,4.3,23)
    _rail(s,(5.95,-5.6),(5.95,-3.55),3.35,4.3,5); _rail(s,(17.4,-3.55),(17.4,-5.6),3.35,4.3,5)
    # hip dormers seated on front/rear roof slopes, centred on block
    for (vf,vb,out) in ((-4.55,-7.6,1),(-21.1,-17.9,-1)):
        _block(s,10.45,12.9,min(vf,vb),max(vf,vb),6.55,7.75,sides="EW")
        _wall(s,(10.45,vf),(12.9,vf),6.55,7.75,"wall",0,(0,out))
        _hip(s,10.45,12.9,min(vf,vb),max(vf,vb),7.75,8.45,inset=1.0,over=0.18)
        _open(s,(10.45,vf),(12.9,vf),(0,out),1.22,1.15,6.8,7.6,mull=1)
    _open(s,(5.87,-5.69),(17.47,-5.69),(0,1),5.8,1.35,0.35,2.75,mull=1)
    _wins(s,(5.87,-5.69),(17.47,-5.69),(0,1),[2.2,9.4],1.35,1.0,2.7,mull=1)
    _wins(s,(5.87,-5.69),(17.47,-5.69),(0,1),[2.2,5.8,9.4],1.35,3.95,5.65,mull=1)
    _wins(s,(17.47,-19.99),(5.87,-19.99),(0,-1),[2.6,5.8,9.0],1.3,1.0,2.7,mull=1)
    _wins(s,(17.47,-19.99),(5.87,-19.99),(0,-1),[2.6,5.8,9.0],1.3,3.95,5.65,mull=1)
    _wins(s,(17.47,-5.69),(17.47,-19.99),(1,0),[3.6,7.2,10.8],1.3,1.0,2.7,mull=1)
    _wins(s,(5.87,-19.99),(5.87,-5.69),(-1,0),[3.6,7.2,10.8],1.3,3.95,5.65,mull=1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions and footprint height 10.674613952636719 checked; see README.",photo_credit="NRHP nomination Text PDF (photos embedded) / substitute description where not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
