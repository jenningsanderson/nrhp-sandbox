#!/usr/bin/env python3
"""O'Farrell, John A., Cabin (99001415), W. Fort St., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-34). Single-pen horizontal cottonwood-log cabin, side-gabled hand-split shake roof, south front with board-and-batten door at west end and six-over-six window east of it, east gable end blank with brick chimney, west gable four-over-four window, board-and-batten gable infill, small enclosed rear doorway, concrete pad; 1958 protective log/timber roof on posts over the whole cabin and chain-link fence. Photos: front, gable ends, rear, interior fireplace.
MATCH: Named John A. O'Farrell Cabin outline at the present (1911 relocation) Fort St site; outline read as protective-roof extent with the cabin inset inside it. Large unnamed outline NE rejected as neighbouring building.
Anchor = footprint ring vertex-mean (-116.19437765, 43.6188043), never NRHP point. Frame u at -68 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="99001415"; NAME="O'Farrell, John A., Cabin"; GERS="39ecb064-eb34-4a3e-bc39-750591cad29e"
ANG=-68; EAVE=3.4; TOTAL=5.0
WALL=[0.42, 0.33, 0.24, 1]; ROOF=[0.55, 0.56, 0.55, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-116.19437765,43.6188043)
FOOTPRINTS=[{'gersId': '39ecb064-eb34-4a3e-bc39-750591cad29e', 'version': 1, 'outline': [[-116.1943314, 43.618787], [-116.194362, 43.6188404], [-116.1944241, 43.6188216], [-116.1943931, 43.6187682], [-116.1943314, 43.618787]], 'wkb_hex': '010300000001000000050000007fe5f7ec6f0c5dc05018946934cf45407365506d700c5dc0c7b8872936cf454079c3c771710c5dc07907d38b35cf45405bc4c1ef700c5dc00367dfcb33cf45407fe5f7ec6f0c5dc05018946934cf4540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000007fe5f7ec6f0c5dc05018946934cf45407365506d700c5dc0c7b8872936cf454079c3c771710c5dc07907d38b35cf45405bc4c1ef700c5dc00367dfcb33cf45407fe5f7ec6f0c5dc05018946934cf4540",-116.19437765,43.6188043)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    du,dv=-ny,nx; o=0.07
    _fw=w+0.2; _fo=0.045
    _fp=[(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h0-0.1),(u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h0-0.1),
         (u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h1+0.1),(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h1+0.1)]
    s.B.g.quad('trim',*[P(s.T(a,b),h) for a,b,h in _fp],normal=[nx,0,-ny])
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),
             (u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.3):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof",lintel=True)
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])
def flat(s,u0,u1,v0,v1,h,par=0.45):
    # Flat roof set behind a parapet with a plain cornice band.
    cap(s,u0+0.25,u1-0.25,v0+0.25,v1-0.25,h)
    s.band(u0,u1,v0,v1,h-0.28,h-0.02,mat="trim",off=0.07)
    s.walls(u0,u1,v0,v1,h-0.02,h+par,mat="wall")
    s.band(u0,u1,v0,v1,h+par-0.12,h+par,mat="trim",off=0.09)
def plinth(s):
    # Demoted merged/oversize-footprint remainder: quiet ground-tone slab
    # 0.35 m, no cream/parapet read; sides and cap panelized <=1.2 m.
    _fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    pts=[]
    for i in range(len(_fp)):
        a,b=_fp[i],_fp[(i+1)%len(_fp)]; n=max(1,math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/1.2))
        for j in range(n): pts.append((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n))
    s.prism(pts,0,0.35,mat='roof')
    def inside(x,y):
        c=False
        for i in range(len(_fp)):
            a,b=_fp[i],_fp[(i+1)%len(_fp)]
            if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
        return c
    x0,x1=min(p[0] for p in _fp),max(p[0] for p in _fp)
    y0,y1=min(p[1] for p in _fp),max(p[1] for p in _fp)
    nx=max(1,math.ceil((x1-x0)/1.2)); ny=max(1,math.ceil((y1-y0)/1.2))
    for i in range(nx):
        for j in range(ny):
            xa,xb=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx
            ya,yb=y0+(y1-y0)*j/ny,y0+(y1-y0)*(j+1)/ny
            if inside((xa+xb)/2,(ya+yb)/2) or any(xa<=p[0]<=xb and ya<=p[1]<=yb for p in _fp):
                s.B.g.quad('roof',P(s.T(xa,ya),0.35),P(s.T(xb,ya),0.35),P(s.T(xb,yb),0.35),P(s.T(xa,yb),0.35),normal=[0,1,0])
def poly_face(s,u,v,pts,nx,ny,mat,off=0.07):
    du,dv=-ny,nx
    pp=[(u+du*a+nx*off,v+dv*a+ny*off,h) for a,h in pts]
    cen=(sum(p[0] for p in pp)/len(pp),sum(p[1] for p in pp)/len(pp),sum(p[2] for p in pp)/len(pp))
    for i in range(len(pp)):
        a,b=pp[i],pp[(i+1)%len(pp)]
        s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),normal=[nx,0,-ny])
def half_arch(s,u,v,r,hbase,nx,ny):
    for rr,mat,off in ((r+0.13,'trim',0.055),(r,'accent',0.075)):
        pts=[(-rr+2*rr*i/10,hbase+rr*math.sin(math.pi*i/10)) for i in range(11)]
        poly_face(s,u,v,pts,nx,ny,mat,off=off)
def _panelize(s):
    g=s.B.g; _tri=g.triangle; _quad=g.quad
    def tri(mat,a,b,c,uv_a=(0,0),uv_b=(1,0),uv_c=(1,1),normal=None):
        if max(math.dist(a,b),math.dist(b,c),math.dist(c,a))<=1.25:
            return _tri(mat,a,b,c,uv_a,uv_b,uv_c,normal)
        def mid(p,q): return [(p[i]+q[i])/2 for i in range(3)]
        def miduv(p,q): return ((p[0]+q[0])/2,(p[1]+q[1])/2)
        ab,bc,ca=mid(a,b),mid(b,c),mid(c,a)
        uab,ubc,uca=miduv(uv_a,uv_b),miduv(uv_b,uv_c),miduv(uv_c,uv_a)
        tri(mat,a,ab,ca,uv_a,uab,uca,normal); tri(mat,ab,b,bc,uab,uv_b,ubc,normal)
        tri(mat,ca,bc,c,uca,ubc,uv_c,normal); tri(mat,ab,bc,ca,uab,ubc,uca,normal)
    def quad(mat,a,b,c,d,u=1,v=1,normal=None):
        n=max(1,math.ceil(max(math.dist(a,b),math.dist(d,c))/1.2))
        m=max(1,math.ceil(max(math.dist(b,c),math.dist(a,d))/1.2))
        def pt(i,j):
            t,w=i/n,j/m
            return [(a[k]*(1-t)+b[k]*t)*(1-w)+(d[k]*(1-t)+c[k]*t)*w for k in range(3)]
        g.triangle=_tri
        try:
            for i in range(n):
                for j in range(m):
                    _quad(mat,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),u/n,v/m,normal)
        finally:
            g.triangle=tri
    g.triangle=tri; g.quad=quad
    def shed_v(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h0),(s.T(u1+over,v1+over),h1),(s.T(u0-over,v1+over),h1))
        for u in (u0,u1):
            s.B.g.triangle("wall",P(s.T(u,v0),h0),P(s.T(u,v1),h1),P(s.T(u,v1 if h1>h0 else v0),min(h0,h1)))
    def shed_u(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v1+over),h0),(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h1),(s.T(u1+over,v1+over),h1))
        for v in (v0,v1):
            s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h1),P(s.T(u1 if h1>h0 else u0,v),min(h0,h1)))
    s.roof_shed_v=shed_v; s.roof_shed_u=shed_u

def massing(s):
    # Concrete pad, log cabin inset, its own shake gable under the
    # 1958 protective roof carried on posts at the outline extent.
    s.box(-3.1,3.1,-2.6,2.6,0,0.18,mat="roof")
    s.walls(-2.6,2.6,-2.1,2.1,0.18,2.7,mat="wall")
    s.roof_gable(-2.6,2.6,-2.1,2.1,2.7,3.95,axis="u",over=0.3,gable="wall")
    for u in (-3.0,0,3.0):
        for v in (-2.5,2.5): s.column(u,v,0,3.4,r=0.11,mat="wall")
    s.box(-3.2,3.2,-2.62,-2.42,3.2,3.42,mat="wall"); s.box(-3.2,3.2,2.42,2.62,3.2,3.42,mat="wall")
    s.roof_gable(-3.2,3.2,-2.7,2.7,3.42,5.0,axis="u",over=0.12,gable="wall")
def openings(s):
    # South front (-v): board-and-batten door west, window east of it.
    door(s,-1.7,-2.1,0.95,0,-1,h0=0.18,h1=2.25)
    op(s,0.7,-2.1,0.95,1.05,2.25,0,-1)
    # West gable (-u) window; east gable blank; enclosed rear doorway.
    op(s,-2.6,0,0.85,1.05,2.25,-1,0)
    poly_face(s,0.5,2.1,[(-0.45,0.18),(0.45,0.18),(0.45,2.1),(-0.45,2.1)],0,1,'roof',off=0.05)
def details(s):
    # Brick chimney at the east (+u) end, reassembled 1911 (wall-tone).
    s.chimney(2.88,0,0,4.55,w=0.62,mat="wall")
    # Horizontal log courses proud of front and rear walls.
    for i in range(6):
        h=0.42+i*0.4
        s.box(-2.6,2.6,-2.18,-2.1,h,h+0.13,mat="wall")
        s.box(-2.6,2.6,2.1,2.18,h,h+0.13,mat="wall")
    # Steeple-notched corner log ends.
    for cu,cv in ((-2.6,-2.1),(-2.6,2.1),(2.6,-2.1),(2.6,2.1)):
        for i in range(5):
            h=0.35+i*0.48
            s.box(cu-0.2,cu+0.2,cv-0.11,cv+0.11,h,h+0.26,mat="wall")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Protective-roof eave 3.4 m / total 5.0 m from photo proportion; cabin ridge 3.95 m beneath it.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
