#!/usr/bin/env python3
"""Idaho National Guard Armory (99000253), 801 Reserve St., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-34). Large rectangular form-poured concrete armory in three sections: two-story front (north, 17 bays, pilasters, stepped bands with art-deco zig-zag, central entry), central drill hall under a high arch on metal trusses, one-story rear stable/garage section with small guard house at east end; east/west sides identical (5-bay front, 7-bay arched section with central garage doors and five narrow windows above, 6-bay rear); flat roll-asphalt roofs front/rear. Photos: north front, arched side, entry and zig-zag detail.
MATCH: Point-in named Reserve Street Armory outline, near-rectangle 55x59 m converging with three-section plan. Distant outlines rejected.
Anchor = footprint ring vertex-mean (-116.1846731, 43.614042966666666), never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="99000253"; NAME='Idaho National Guard Armory'; GERS="96f6a38a-c5e9-4000-88a5-e4ec0c3f3b34"
ANG=0; EAVE=8.6; TOTAL=11.0
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="ashlar"
ANCHOR=(-116.1846731,43.614042966666666)
FOOTPRINTS=[{'gersId': '96f6a38a-c5e9-4000-88a5-e4ec0c3f3b34', 'version': 2, 'outline': [[-116.184449, 43.614289], [-116.18513, 43.6142847], [-116.1851238, 43.6137566], [-116.1844427, 43.6137609], [-116.1844449, 43.6139465], [-116.1844482, 43.6142201], [-116.184449, 43.614289]], 'wkb_hex': '01030000000100000007000000eab12d03ce0b5dc072a59e05a1ce45408be07f2bd90b5dc072778ce1a0ce454085ad7e11d90b5dc0225a86938fce45401a1fc1e8cd0b5dc0228898b78fce45407f5afbf1cd0b5dc0307f85cc95ce454097b3d2ffcd0b5dc0de05a5c39ece4540eab12d03ce0b5dc072a59e05a1ce4540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000eab12d03ce0b5dc072a59e05a1ce45408be07f2bd90b5dc072778ce1a0ce454085ad7e11d90b5dc0225a86938fce45401a1fc1e8cd0b5dc0228898b78fce45407f5afbf1cd0b5dc0307f85cc95ce454097b3d2ffcd0b5dc0de05a5c39ece4540eab12d03ce0b5dc072a59e05a1ce4540",-116.1846731,43.614042966666666)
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
    # Front (north, +v) two-story office block, flat parapet roof.
    s.walls(-36.5,18.3,12,27,0,8.6,mat="wall"); flat(s,-36.5,18.3,12,27,8.6,par=0.5)
    # Central drill hall: walls to springing, barrel arch across v.
    s.walls(-36.5,18.3,-12,12,0,7.5,mat="wall")
    for i in range(14):
        a0=math.pi*i/14; a1=math.pi*(i+1)/14
        v0=12*math.cos(a0); h0=7.5+3.5*math.sin(a0)
        v1=12*math.cos(a1); h1=7.5+3.5*math.sin(a1)
        s.B.roof_quad("roof",(s.T(-36.5,v0),h0),(s.T(18.3,v0),h0),(s.T(18.3,v1),h1),(s.T(-36.5,v1),h1))
    for u,nx in ((-36.5,-1),(18.3,1)):
        pts=[(-12,7.5)]+[(12*math.cos(math.pi*i/14),7.5+3.5*math.sin(math.pi*i/14)) for i in range(1,14)]+[(12,7.5)]
        poly_face(s,u,0,pts,nx,0,'wall',off=0.02)
    # Rear (south) one-story section + guard house at its east end.
    s.walls(-36.5,18.3,-31.5,-12,0,5.2,mat="wall"); flat(s,-36.5,18.3,-31.5,-12,5.2,par=0.4)
    s.walls(10,17.5,-31,-24,5.2,8.0,mat="wall"); flat(s,10,17.5,-31,-24,8.0,par=0.35)
def openings(s):
    # North front: 17 bays; central + periodic doors, windows elsewhere,
    # second-floor window over the entry.
    for i in range(17):
        u=-34.9+i*3.22
        if i in (0,4,8,12,16):
            door(s,u,27,1.25,0,1,h0=0.05,h1=2.9)
        else:
            op(s,u,27,1.25,1.15,3.35,0,1)
        op(s,u,27,1.15,5.15,7.15,0,1)
    op(s,-11.75,27,0.7,1.5,3.1,0,1,lintel=False); op(s,-6.45,27,0.7,1.5,3.1,0,1,lintel=False)
    # East/west sides: 5-bay front, arched-section garage doors with five
    # narrow windows above, 6-bay rear.
    for u,nx in ((-36.5,-1),(18.3,1)):
        for v in (14.2,17.2,20.2,23.2,26.0):
            op(s,u,v,1.2,1.15,3.35,nx,0); op(s,u,v,1.1,5.15,7.15,nx,0)
        door(s,u,0,4.6,nx,0,h0=0.05,h1=4.3)
        for v in (-4.4,-2.2,0,2.2,4.4): op(s,u,v,0.75,5.3,8.6,nx,0)
        for v in (-9,-6.5,6.5,9): op(s,u,v,1.2,1.4,3.6,nx,0)
        for v in (-29,-25.8,-22.6,-19.4,-16.2,-13.4): op(s,u,v,1.2,1.3,3.5,nx,0)
    # Rear (south): large garage/shop doors interspersed with windows.
    for u in (-30,-18,-6,6):
        door(s,u,-31.5,3.6,0,-1,h0=0.05,h1=3.9)
    for u in (-24,-12,0,12,16):
        op(s,u,-31.5,1.2,1.4,3.5,0,-1)
    op(s,13.7,-31,1.0,6.0,7.5,0,-1)
def details(s):
    # Pilasters between front bays + stepped/zig-zag bands + cornice frieze.
    for i in range(18):
        u=-36.5+i*3.22
        s.box(u-0.22,u+0.22,27,27.3,0,4.55,mat="wall")
    s.band(-36.5,18.3,12,27,4.35,4.62,mat="trim",off=0.1)
    for i in range(17):
        u=-34.9+i*3.22
        poly_face(s,u,27,[(-0.55,4.62),(0,4.95),(0.55,4.62),(0,-0.0+4.3)],0,1,'trim',off=0.12)
    s.band(-36.5,18.3,12,27,7.85,8.25,mat="trim",off=0.09)
    # Entry surround: projecting pilasters + cornice at the centre bay.
    s.box(-10.6,-10.1,27,27.45,0,4.4,mat="wall"); s.box(-8.1,-7.6,27,27.45,0,4.4,mat="wall")
    s.box(-10.7,-7.5,27,27.5,4.15,4.55,mat="trim")
    s.steps(((-10.4,27),(-7.8,27)),0.5,w=2.4,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Front eave/parapet 8.6-9.1 m, arch crown/total 11.0 m, from bay rhythm and photo proportion; no documented height.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
