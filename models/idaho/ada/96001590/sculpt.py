#!/usr/bin/env python3
"""Sensenig, Emerson and Lucretia, House (96001590), 1519 W. Jefferson St., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-34). Two-story rectangular house approx 50x30 ft, shallow hipped roof, brick first story, shingled second, wrap porch north+west on round columns over brick balustrade, hipped dormers north+west, two corbelled brick chimneys, two-story rear (south) el with enclosed/sleeping porches, Palladian-like north window, three-sided west bay. Photos: north, west, south/rear views.
MATCH: Corner-lot outline at Jefferson/16th verified against Mapillary pano (see README); 282 m2 outline overstates documented main block, so documented size inset on demoted plinth. Neighbouring 137 m2 outline SE and named Bush Apartments rejected as adjacent buildings.
Anchor = footprint ring vertex-mean (-116.21070625, 43.622375250000005), never NRHP point. Frame u at -30 deg from east.
Stage-5 fix: tight clipped quiet plinth, cream shingled second story distinct from darker roof, enlarged hipped dormers. No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="96001590"; NAME='Sensenig, Emerson and Lucretia, House'; GERS="7d360348-810c-4e56-8869-fc9637030cca"
ANG=-30; EAVE=6.3; TOTAL=9.2
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-116.21070625,43.622375250000005)
FOOTPRINTS=[{'gersId': '7d360348-810c-4e56-8869-fc9637030cca', 'version': 2, 'outline': [[-116.210696, 43.622264], [-116.210568, 43.622424], [-116.210716, 43.622486], [-116.210845, 43.622327], [-116.210696, 43.622264]], 'wkb_hex': '010300000001000000050000007959130b7c0d5dc034bdc458a6cf4540626534f2790d5dc06d1ff296abcf45409d2ff65e7c0d5dc0e31b0a9fadcf45409ce1067c7e0d5dc07a354069a8cf45407959130b7c0d5dc034bdc458a6cf4540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000007959130b7c0d5dc034bdc458a6cf4540626534f2790d5dc06d1ff296abcf45409d2ff65e7c0d5dc0e31b0a9fadcf45409ce1067c7e0d5dc07a354069a8cf45407959130b7c0d5dc034bdc458a6cf4540",-116.21070625,43.622375250000005)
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
    if mat=="accent" and h1-h0>1.1 and w<1.7:  # plain sash meeting rail
        _mh=(h0+h1)/2; _o3=0.085
        _sp=[(u-du*w/2+nx*_o3,v-dv*w/2+ny*_o3,_mh-0.035),(u+du*w/2+nx*_o3,v+dv*w/2+ny*_o3,_mh-0.035),
             (u+du*w/2+nx*_o3,v+dv*w/2+ny*_o3,_mh+0.035),(u-du*w/2+nx*_o3,v-dv*w/2+ny*_o3,_mh+0.035)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in _sp],normal=[nx,0,-ny])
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
def plinth(s,h=0.15,mat='roof',tight=None):
    if tight is not None:
        # tight plinth clipped to the footprint outline: grid cells kept only
        # when every corner lies inside the outline (never overshoots it);
        # quiet 0.15 m ground-tone slab under the inset documented building
        u0,u1,v0,v1=tight
        def _inside(x,y):
            c=False
            for i in range(len(PTS)):
                a,b=PTS[i],PTS[(i+1)%len(PTS)]
                if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
            return c
        step=1.05; cells=set()
        nu=max(1,int((u1-u0)/step)); nv=max(1,int((v1-v0)/step))
        for i in range(nu):
            for j in range(nv):
                xa,xb=u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu
                ya,yb=v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv
                if all(_inside(*s.T(x,y)) for x,y in ((xa,ya),(xb,ya),(xb,yb),(xa,yb))):
                    cells.add((i,j))
        for i,j in cells:
            xa,xb=u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu
            ya,yb=v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv
            cap(s,xa,xb,ya,yb,h,mat=mat)
            if (i,j-1) not in cells: s.seg((xb,ya),(xa,ya),0,h,mat)
            if (i,j+1) not in cells: s.seg((xa,yb),(xb,yb),0,h,mat)
            if (i+1,j) not in cells: s.seg((xb,ya),(xb,yb),0,h,mat)
            if (i-1,j) not in cells: s.seg((xa,yb),(xa,ya),0,h,mat)
        return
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
    plinth(s,h=0.15,tight=(-7.0,6.2,-8.0,10.15))
    # Main block inset to documented depth (30 ft = 9.1 m); brick first
    # story, shingled second (roof-tone), shallow hip with flared eaves.
    s.walls(-5.2,5.6,-1.5,7.6,0,3.2,mat="wall")
    s.walls(-5.35,5.75,-1.65,7.75,3.2,6.3,mat="trim")
    s.band(-5.35,5.75,-1.65,7.75,3.05,3.28,mat="trim",off=0.08)
    s.roof_hip(-5.35,5.75,-1.65,7.75,6.3,8.6,3.0,over=0.5)
    # Two-story rear el to the south: brick kitchen + shingled sleeping porch.
    s.walls(-3.5,4.5,-7.5,-1.5,0,3.1,mat="wall")
    s.walls(-2.6,3.6,-7.5,-1.5,3.1,5.9,mat="trim")
    s.roof_hip(-2.6,3.6,-7.5,-1.5,5.9,7.5,2.2,over=0.4)
    s.roof_shed_v(-3.5,4.5,-7.5,-1.5,3.35,3.05,over=0.25)
    # Wrap porch north (+v) and west (-u): deck, brick balustrade, columns,
    # half-hipped porch roofs sloping to the street.
    s.box(-6.9,5.6,7.6,9.7,0,0.55,mat="wall"); s.box(-6.9,-5.2,-1.5,7.6,0,0.55,mat="wall")
    s.walls(-6.9,5.6,9.45,9.7,0.55,1.05,mat="wall",sides="N")
    s.walls(-6.9,-6.65,-1.5,7.6,0.55,1.05,mat="wall",sides="W")
    s.roof_shed_v(-6.9,5.6,7.5,9.85,3.75,3.2,over=0.15)
    s.roof_shed_u(-7.05,-5.1,-1.5,7.7,3.2,3.75,over=0.15)
    for u in (-6.55,-3.4,-0.2,3.0,5.3): s.column(u,9.45,0.55,3.25,r=0.17,mat="trim")
    for v in (-1.1,1.8,4.7,7.3): s.column(-6.55,v,0.55,3.25,r=0.17,mat="trim")
    # Three-sided west bay, south of the French doors.
    s.walls(-6.15,-5.2,-0.6,1.9,0,3.2,mat="wall",sides="W")
    s.seg((-6.15,-0.6),(-5.2,-1.3),0,3.2,"wall"); s.seg((-5.2,2.6),(-6.15,1.9),0,3.2,"wall")
def openings(s):
    # North (+v) first story: offset entry, large fixed west, 24-light east.
    door(s,1.8,7.6,1.05,0,1,h0=0.55,h1=2.75)
    op(s,-2.8,7.6,1.9,0.95,2.75,0,1); op(s,4.3,7.6,1.5,0.95,2.75,0,1)
    op(s,1.8,7.6,1.3,2.8,3.15,0,1,lintel=False)  # leaded transom
    # North second story: Palladian-like centre, shadow-box east, single west.
    op(s,0.6,7.75,1.0,3.9,5.9,0,1); half_arch(s,0.6,7.75,0.5,5.9,0,1)
    op(s,-0.45,7.75,0.45,4.1,5.7,0,1,lintel=False); op(s,1.65,7.75,0.45,4.1,5.7,0,1,lintel=False)
    poly_face(s,3.9,7.75,[(-0.95,3.85),(0.95,3.85),(0.95,6.0),(-0.95,6.0)],0,1,'wall',off=0.05)
    op(s,3.55,7.75,0.4,4.2,5.8,0,1,lintel=False); op(s,4.25,7.75,0.4,4.2,5.8,0,1,lintel=False)
    op(s,-3.9,7.75,0.9,4.0,5.9,0,1)
    # West (-u): French doors, bay windows, upper sash rhythm.
    door(s,-5.2,4.6,1.5,-1,0,h0=0.55,h1=2.75)
    op(s,-6.15,0.65,1.3,0.95,2.75,-1,0)
    op(s,-5.35,5.9,0.9,4.0,5.9,-1,0); op(s,-5.35,3.2,0.65,4.1,5.8,-1,0)
    op(s,-5.35,2.2,0.65,4.1,5.8,-1,0); op(s,-5.35,-0.9,0.7,4.4,5.5,-1,0)
    # East (+u): fixed + sash first story, sash + square fixed second.
    op(s,5.6,5.8,1.3,0.95,2.75,1,0); op(s,5.6,3.6,0.9,0.95,2.75,1,0)
    op(s,5.6,0.8,0.9,0.95,2.75,1,0); op(s,5.6,-0.9,0.9,0.95,2.75,1,0)
    op(s,5.75,5.9,0.9,4.0,5.9,1,0); op(s,5.75,3.4,0.9,4.0,5.9,1,0)
    op(s,5.75,1.2,0.9,4.0,5.9,1,0); op(s,5.75,-0.9,1.0,4.3,5.6,1,0)
    # South el: enclosed-porch sash, doors, sleeping-porch ribbon above.
    for u in (-2.6,-0.6,1.6,3.6): op(s,u,-7.5,0.95,1.15,2.65,0,-1)
    door(s,0.5,-7.5,0.95,0,-1,h0=0.05,h1=2.35)
    for u in (-1.8,-0.4,1.0,2.4): op(s,u,-7.5,0.95,4.35,5.75,0,-1)
    for v in (-6.2,-4.4,-2.6):
        op(s,3.6,v,0.95,4.35,5.75,1,0); op(s,-2.6,v,0.95,4.35,5.75,-1,0)
    op(s,-3.5,-4.5,0.95,1.15,2.65,-1,0); op(s,4.5,-4.5,0.95,1.15,2.65,1,0)
def details(s):
    # Hipped dormers centred on north and west roof slopes.
    s.walls(-1.3,1.3,5.9,7.75,6.45,7.7,mat="trim",sides="EWN")
    s.roof_hip(-1.3,1.3,5.9,7.75,7.7,8.35,0.8,over=0.22)
    op(s,0,7.75,1.25,6.8,7.5,0,1,lintel=False)
    s.walls(-5.35,-3.7,1.75,4.35,6.45,7.7,mat="trim",sides="NSW")
    s.roof_hip(-5.35,-3.7,1.75,4.35,7.7,8.35,0.8,over=0.22)
    op(s,-5.35,3.05,1.25,6.8,7.5,-1,0,lintel=False)
    # Eave brackets under the flared main eaves (north + west).
    for i in range(9):
        u=-4.8+i*1.3; s.box(u-0.08,u+0.08,7.75,8.05,5.85,6.28,mat="trim")
    for i in range(7):
        v=-1.0+i*1.35; s.box(-5.65,-5.35,v-0.08,v+0.08,5.85,6.28,mat="trim")
    # Two corbelled brick chimneys: main peak and east side.
    s.chimney(0.5,3.0,7.6,9.2,w=0.85,mat="wall"); s.chimney(4.9,0.8,6.6,9.0,w=0.8,mat="wall")
    # Porch steps with brick side rails, offset on the north front.
    s.steps(((0.6,9.7),(3.0,9.7)),0.5,w=1.7,top=0.55,n=3)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.3 m / total 9.2 m (chimney) from two-story form and photo proportion; no documented height.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
