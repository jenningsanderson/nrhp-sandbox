#!/usr/bin/env python3
"""Hazelton Presbyterian Church (91000459), 310 Park Ave., Hazelton, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-23). One-story Gothic church 1916 facing north, cross-gabled original block sanctuary cross-axis entrance oriented west, bell tower northeast corner primary entrance in tower, slight gabled west altar projection, additions south under cross-gabled H form slightly lower same pitch, clapboard walls cedar/asphalt shingle roofs concrete foundation, north tripartite peaked-head window, three peaked windows east, small peaked pair west projection, addition windows east/south/west, peaked tripartite second-floor south, cross-bracing under eaves exposed rafters, belfry steep hipped/pent roof louvered openings. Photos north, southwest, northeast.
MATCH: Chosen 388m2 H-shaped outline at 10.2m contains original church plus 1940s/1989 additions; whole complex modelled simplified, so complex. Chosen GERS 1279a9fd-e6ba-4b18-bd96-08f6db5fa64b v4, score 29.8, dist 10.2 m, area 388.4 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.1357609, 42.5949540), never NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="91000459"; NAME='Hazelton Presbyterian Church'; GERS="1279a9fd-e6ba-4b18-bd96-08f6db5fa64b"
ANG=0; EAVE=4.4; TOTAL=8.6
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.1357608750,42.5949540000)
FOOTPRINTS=[{'gersId': '1279a9fd-e6ba-4b18-bd96-08f6db5fa64b', 'version': 4, 'outline': [[-114.135665, 42.594828], [-114.135668, 42.595107], [-114.13577, 42.595107], [-114.13577, 42.595044], [-114.135839, 42.595043], [-114.135837, 42.594837], [-114.135769, 42.594838], [-114.135769, 42.594828], [-114.135665, 42.594828]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000008f8d40bcae885cc05f5feb52234c454047c7d5c8ae885cc0724f57772c4c4540c971a774b0885cc0724f57772c4c4540c971a774b0885cc02cd7db662a4c45405ea10f96b1885cc05b5b785e2a4c45408d25ac8db1885cc0b2b96a9e234c4540e1b37570b0885cc08335cea6234c4540e1b37570b0885cc05f5feb52234c45408f8d40bcae885cc05f5feb52234c4540",-114.1357608750,42.5949540000)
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
    s.box(-6.0,2.0,-13.5,-11.0,0,0.4,mat='roof')
    s.walls(-6.0,6.0,5.0,16.5,0,4.4); s.roof_gable(-6.0,6.0,5.0,16.5,4.4,8.6,axis='v',over=0.4,gable='wall')
    s.walls(3.6,7.6,12.5,16.9,0,7.2); s.pyramid(5.6,14.7,2.3,2.5,7.2,9.8)
    s.walls(-6.0,2.0,-11.0,5.0,0,3.9); s.roof_gable(-6.0,2.0,-11.0,5.0,3.9,7.4,axis='v',over=0.4,gable='wall')
    s.walls(-7.2,-6.0,8.0,13.0,0,3.8); s.roof_gable(-7.2,-6.0,8.0,13.0,3.8,5.2,axis='u',over=0.25,gable='wall')
def openings(s):
    door(s,5.6,16.9,1.7,0,1,h0=0.3,h1=3.0)
    tri_pointed(s,0,16.5,0,1,h0=1.3,scale=1.0)
    pointed(s,5.6,16.9,0.9,5.3,7.0,0,1); pointed(s,7.6,14.7,0.9,5.3,7.0,1,0)
    for v in (7.0,9.5,12.0): pointed(s,6.0,v,0.95,1.4,4.05,1,0)
    for v in (9.8,11.2): pointed(s,-7.2,v,0.55,1.6,3.25,-1,0)
    for v in (-8.5,-5.0,-1.5,2.0):
        op(s,2.0,v,1.1,1.2,3.2,1,0); op(s,-6.0,v,1.1,1.2,3.2,-1,0)
    tri_pointed(s,-2.0,-11.0,0,-1,h0=1.2,scale=0.92)
def details(s):
    s.box(4.4,6.8,16.9,18.1,0,0.4,mat='trim'); s.band(3.6,7.6,12.5,16.9,6.85,7.2,mat='trim',off=0.08)
    # louver slats over belfry panels, north and east
    for i in range(4):
        s.box(5.22,5.98,16.92,17.02,5.55+i*0.34,5.66+i*0.34,mat='trim')
        s.box(7.62,7.72,14.32,15.08,5.55+i*0.34,5.66+i*0.34,mat='trim')
    # eave brackets (exposed-rafter rhythm) east and west sanctuary walls
    for v in (6.0,8.25,10.5,12.75,15.0):
        s.box(5.95,6.35,v-0.09,v+0.09,3.95,4.4,mat='trim')
        s.box(-6.35,-5.95,v-0.09,v+0.09,3.95,4.4,mat='trim')
    s.band(-6.0,6.0,5.0,16.5,0,0.55,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th); panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 8.6m from documented dimensions, documented wall heights where given, and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
