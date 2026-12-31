#!/usr/bin/env python3
"""Kehrer, Thomas J., House (83002342), N of Jerome, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-23). 1.5-story 31x32ft lava-rock house, basement, shingled gable roof exposed rafters, shingles in gables above one-story stone walls, shed dormer centered rear, centered front door flanked by two double-hung windows, pair windows centered each gable and dormer, concrete lintels/lug sills, centered stoop 6x8ft with pedestal corners, offset left 8x10ft porch pyramidal roof stone walls square posts screen-enclosed. Photo from southwest: stone walls, shingle gables, pyramidal porch left.
MATCH: Point-in-footprint score 90 but outline 128m2/11x13m exceeds documented 9.4x9.8m house plus porch; documented size inset, remainder demoted to low plinth. Chosen GERS 66c129ed-064d-4106-9686-214969d56231 v4, score 90.0, dist 0.0 m, area 127.8 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5290723, 42.8164453), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="83002342"; NAME='Kehrer, Thomas J., House'; GERS="66c129ed-064d-4106-9686-214969d56231"
ANG=0; EAVE=3.1; TOTAL=6.0
WALL=[0.36, 0.3, 0.26, 1]; ROOF=[0.23, 0.20, 0.17, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5290723333,42.8164453333)
FOOTPRINTS=[{'gersId': '66c129ed-064d-4106-9686-214969d56231', 'version': 4, 'outline': [[-114.529008, 42.816466], [-114.529067, 42.816466], [-114.529067, 42.816494], [-114.529142, 42.816494], [-114.529142, 42.816376], [-114.529008, 42.816376], [-114.529008, 42.816466]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000a2d45e44dba15cc0e12538f5816845402499d53bdca15cc0e12538f5816845402499d53bdca15cc0abb019e082684540293c6876dda15cc0abb019e082684540293c6876dda15cc0a19e3e027f684540a2d45e44dba15cc0a19e3e027f684540a2d45e44dba15cc0e12538f581684540",-114.5290723333,42.8164453333)
T,_th=uv_transform(ANG)


def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    du,dv=-ny,nx
    def quad(off,ww,hh0,hh1,m,shift=0.0):
        cu,cv=u+du*shift,v+dv*shift
        pts=[(cu-du*ww/2+nx*off,cv-dv*ww/2+ny*off,hh0),(cu+du*ww/2+nx*off,cv+dv*ww/2+ny*off,hh0),
             (cu+du*ww/2+nx*off,cv+dv*ww/2+ny*off,hh1),(cu-du*ww/2+nx*off,cv-dv*ww/2+ny*off,hh1)]
        s.B.g.quad(m,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    quad(0.055,w+0.18,h0-0.09,h1+0.09,"trim")
    quad(0.075,w,h0,h1,mat)
    if mat=="accent" and h1-h0>=0.9:
        shifts=[0.0] if w<1.6 else [-w/6,w/6]
        for sh in shifts: quad(0.09,0.06,h0,h1,"trim",shift=sh)
        quad(0.09,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim")
    if lintel:
        quad(0.085,w+0.24,h1+0.09,h1+0.25,"trim")
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.3):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof",lintel=True)
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])
def plinth(s):
    _fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    s.prism(_fp,0,0.35,mat='roof',cap='roof')
def _gable_profile(s,axis,fix,lo,hi,eave,mid,ridge,mat):
    # Closed gambrel gable: horizontal panelized strips following the
    # two-slope profile (no open centre, no floating triangles).
    inset=(hi-lo)*0.24; c=(lo+hi)/2; half=(hi-lo)/2
    def hw(h):
        if h<=mid: return half-inset*(h-eave)/max(mid-eave,0.01)
        return (half-inset)*(1-(h-mid)/max(ridge-mid,0.01))
    hs=[eave]
    for a,b in [(eave,mid),(mid,ridge)]:
        n=max(1,math.ceil((b-a)/1.0))
        hs += [a+(b-a)*i/n for i in range(1,n+1)]
    for ha,hb in zip(hs,hs[1:]):
        wa,wb=hw(ha),max(hw(hb),0.02)
        n=max(1,math.ceil(2*wa/1.25))
        for i in range(n):
            t0=-1+2*i/n; t1=-1+2*(i+1)/n
            pts2=[(c+t0*wa,ha),(c+t1*wa,ha),(c+t1*wb,hb),(c+t0*wb,hb)]
            if axis=='u': pts=[P(s.T(fix,x),h) for x,h in pts2]
            else: pts=[P(s.T(x,fix),h) for x,h in pts2]
            s.B.g.quad(mat,*pts)
def gambrel_u(s,u0,u1,v0,v1,eave,mid,ridge,gable='roof'):
    vm=(v0+v1)/2; inset=(v1-v0)*0.24
    for (va,ha,vb,hb) in [(v0-0.45,eave-0.12,v0+inset,mid),(v1+0.45,eave-0.12,v1-inset,mid),
                          (v0+inset,mid,vm,ridge),(v1-inset,mid,vm,ridge)]:
        s.B.roof_quad("roof",(s.T(u0-0.4,va),ha),(s.T(u1+0.4,va),ha),(s.T(u1+0.4,vb),hb),(s.T(u0-0.4,vb),hb))
    for u in (u0,u1): _gable_profile(s,'u',u,v0,v1,eave,mid,ridge,gable)
def gambrel_v(s,u0,u1,v0,v1,eave,mid,ridge,gable='roof'):
    um=(u0+u1)/2; inset=(u1-u0)*0.24
    for (ua,ha,ub,hb) in [(u0-0.45,eave-0.12,u0+inset,mid),(u1+0.45,eave-0.12,u1-inset,mid),
                          (u0+inset,mid,um,ridge),(u1-inset,mid,um,ridge)]:
        s.B.roof_quad("roof",(s.T(ua,v0-0.4),ha),(s.T(ub,v0-0.4),hb),(s.T(ub,v1+0.4),hb),(s.T(ua,v1+0.4),ha))
    for v in (v0,v1): _gable_profile(s,'v',v,u0,u1,eave,mid,ridge,gable)
def shed_dormer(s,u,v,sgn,w=1.9,base=3.0,pair=False,mat='trim',h=1.55):
    v1=v-sgn*1.7
    s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),base,base+h,mat=mat)
    s.roof_shed_v(u-w/2,u+w/2,min(v,v1),max(v,v1),
                  base+h if sgn<0 else base+h+0.5,base+h+0.5 if sgn<0 else base+h,over=0.15)
    if pair:
        for du in (-w*0.23,w*0.23): op(s,u+du,v,w*0.34,base+0.25,base+h-0.2,0,sgn,lintel=False)
    else:
        op(s,u,v,w*0.72,base+0.25,base+h-0.2,0,sgn,lintel=False)
def shed_dormer_u(s,v,u,sgn,w=2.6,base=3.0,pair=True,mat='trim',h=1.55):
    u1=u-sgn*1.7
    s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,base,base+h,mat=mat)
    s.roof_shed_u(min(u,u1),max(u,u1),v-w/2,v+w/2,
                  base+h if sgn<0 else base+h+0.5,base+h+0.5 if sgn<0 else base+h,over=0.15)
    if pair:
        for dv in (-w*0.23,w*0.23): op(s,u,v+dv,w*0.34,base+0.25,base+h-0.2,sgn,0,lintel=False)
    else:
        op(s,u,v,w*0.72,base+0.25,base+h-0.2,sgn,0,lintel=False)
def dormer_eave(s,u,v,sgn,base=5.0):
    v1=v-sgn*1.5
    s.walls(u-0.65,u+0.65,min(v,v1),max(v,v1),base,base+1.5,mat='wall')
    s.roof_gable(u-0.65,u+0.65,min(v,v1),max(v,v1),base+1.5,base+2.25,axis='v',over=0.15,gable='wall')
    op(s,u,v,0.8,base+0.2,base+1.3,0,sgn,lintel=False)
def pointed(s,u,v,w,h0,h1,nx,ny,mat="accent"):
    # Pointed-arch glazing built from vertical strips (pale frame behind,
    # plain centre mullion; no stacked rectangles, no invented grid).
    du,dv=-ny,nx
    def strips(off,ww,hh0,hh1,m):
        n=max(3,math.ceil(ww/0.16)); spr=hh1-ww*0.62
        for i in range(n):
            x0=-ww/2+ww*i/n; x1=-ww/2+ww*(i+1)/n; xm=(x0+x1)/2
            t=abs(xm)/(ww/2); top=spr+(hh1-spr)*(1-t**1.7)
            pts=[(u+du*x0+nx*off,v+dv*x0+ny*off,hh0),(u+du*x1+nx*off,v+dv*x1+ny*off,hh0),
                 (u+du*x1+nx*off,v+dv*x1+ny*off,top),(u+du*x0+nx*off,v+dv*x0+ny*off,top)]
            s.B.g.quad(m,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    strips(0.055,w+0.28,h0-0.08,h1+0.14,"trim")
    strips(0.075,w,h0,h1,mat)
    spr=h1-w*0.62; top=spr+(h1-spr)*0.72
    pts=[(u-du*0.035+nx*0.09,v-dv*0.035+ny*0.09,h0),(u+du*0.035+nx*0.09,v+dv*0.035+ny*0.09,h0),
         (u+du*0.035+nx*0.09,v+dv*0.035+ny*0.09,top),(u-du*0.035+nx*0.09,v-dv*0.035+ny*0.09,top)]
    s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def tri_pointed(s,u,v,nx,ny,h0=1.3,scale=1.0):
    du,dv=-ny,nx
    pointed(s,u,v,0.85*scale,h0,h0+3.7*scale,nx,ny)
    for sh in (-0.88*scale,0.88*scale):
        pointed(s,u+du*sh,v+dv*sh,0.6*scale,h0,h0+3.0*scale,nx,ny)
def arch_band(s,u,v,w,h_spring,h_peak,nx,ny,mat="trim",off=0.09,thick=0.3):
    # Segmental-arch band from vertical strips.
    du,dv=-ny,nx; n=max(5,math.ceil(w/0.2))
    for i in range(n):
        x0=-w/2+w*i/n; x1=-w/2+w*(i+1)/n; xm=(x0+x1)/2
        t=min(abs(xm)/(w/2),1.0); top=h_spring+(h_peak-h_spring)*math.sqrt(max(0.0,1-t*t))
        pts=[(u+du*x0+nx*off,v+dv*x0+ny*off,top-thick),(u+du*x1+nx*off,v+dv*x1+ny*off,top-thick),
             (u+du*x1+nx*off,v+dv*x1+ny*off,top),(u+du*x0+nx*off,v+dv*x0+ny*off,top)]
        s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def panelize(s):
    # Split every wall/roof/quad/triangle plane to <=1.25 m panels so
    # centroid-sorted renderers keep openings and features in front.
    B=s.B; ow=B.wall; oq=B.g.quad; ot=B.g.triangle
    def wall(a,b,h,mat="wall",h0=0.0,off=0.0):
        L=math.hypot(b[0]-a[0],b[1]-a[1])
        n=max(1,math.ceil(L/1.25)); m=max(1,math.ceil(abs(h-h0)/1.25))
        for i in range(n):
            aa=[a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n]
            bb=[a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n]
            for j in range(m):
                ow(aa,bb,h0+(h-h0)*(j+1)/m,mat,h0+(h-h0)*j/m,off)
    B.wall=wall
    def quad(mat,a,b,c,d,u=1,v=1,normal=None):
        L=max(math.dist(a,b),math.dist(d,c)); W=max(math.dist(a,d),math.dist(b,c))
        n=max(1,math.ceil(L/1.25)); m=max(1,math.ceil(W/1.25))
        if n==1 and m==1: return oq(mat,a,b,c,d,u=u,v=v,normal=normal)
        def mix(i,j):
            p=[a[k]*(1-i)*(1-j)+b[k]*i*(1-j)+c[k]*i*j+d[k]*(1-i)*j for k in range(3)]
            return p
        for i in range(n):
            for j in range(m):
                oq(mat,mix(i/n,j/m),mix((i+1)/n,j/m),mix((i+1)/n,(j+1)/m),mix(i/n,(j+1)/m),
                   u=u/n,v=v/m,normal=normal)
    B.g.quad=quad
    def tri(mat,a,b,c,uv_a=(0,0),uv_b=(1,0),uv_c=(1,1),normal=None):
        L=max(math.dist(a,b),math.dist(b,c),math.dist(c,a))
        n=max(1,math.ceil(L/1.8))  # 1.25m panel diagonal; quad panels pass through
        if n==1: return ot(mat,a,b,c,uv_a,uv_b,uv_c,normal)
        def mix(i,j):
            return [(a[k]*(n-i-j)+b[k]*i+c[k]*j)/n for k in range(3)]
        def mixuv(i,j):
            return ((uv_a[0]*(n-i-j)+uv_b[0]*i+uv_c[0]*j)/n,
                    (uv_a[1]*(n-i-j)+uv_b[1]*i+uv_c[1]*j)/n)
        for i in range(n):
            for j in range(n-i):
                ot(mat,mix(i,j),mix(i+1,j),mix(i,j+1),mixuv(i,j),mixuv(i+1,j),mixuv(i,j+1),normal)
                if i+j<n-1:
                    ot(mat,mix(i+1,j),mix(i+1,j+1),mix(i,j+1),mixuv(i+1,j),mixuv(i+1,j+1),mixuv(i,j+1),normal)
    B.g.triangle=tri



def massing(s):
    plinth(s); s.walls(-4.7,4.7,-4.9,4.9,0,3.1); s.roof_gable(-4.7,4.7,-4.9,4.9,3.1,6.0,axis='u',over=0.4,gable='roof'); s.walls(-6.9,-4.7,-3.2,0.2,0,1.1); s.pyramid(-5.8,-1.5,1.35,1.95,2.6,3.9)
def openings(s):
    door(s,0,-4.9,1.1,0,-1); op(s,-2.8,-4.9,1.0,1.1,2.6,0,-1); op(s,2.8,-4.9,1.0,1.1,2.6,0,-1)
    op(s,-4.7,2.5,0.9,1.1,2.5,-1,0); op(s,4.7,-2.0,0.9,1.1,2.5,1,0); op(s,4.7,2.0,0.9,1.1,2.5,1,0)
    op(s,-1.8,4.9,0.9,1.1,2.5,0,1); op(s,1.8,4.9,0.9,1.1,2.5,0,1)
    # documented pair centred in EACH gable end, seated in the gable triangle
    for u,nx in ((-4.7,-1),(4.7,1)):
        for v in (-0.75,0.75): op(s,u,v,0.8,3.9,5.0,nx,0,lintel=False)
    # screen-enclosed offset porch panels
    op(s,-6.9,-1.5,2.4,1.25,2.5,-1,0,lintel=False); op(s,-5.8,-3.2,1.7,1.25,2.5,0,-1,lintel=False)
def details(s):
    s.box(-1.1,1.1,-6.7,-4.9,0,0.45,mat='trim'); s.box(-6.9,-4.7,-3.2,0.2,1.1,1.25,mat='trim')
    for (u,v) in ((-6.7,-3.0),(-6.7,0.0),(-4.9,-3.0),(-4.9,0.0)): s.column(u,v,1.1,2.6,r=0.11,mat='trim')
    for u in (-1.25,1.25): s.box(u-0.22,u+0.22,-6.7,-6.25,0.45,1.05,mat='wall')
    shed_dormer(s,0,4.9,1,w=2.7,base=3.05,pair=True,mat='roof'); s.chimney(2.5,0,5.2,6.55,w=0.7,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 6.0m from documented dimensions, documented wall heights where given, and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
