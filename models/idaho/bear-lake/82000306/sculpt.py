#!/usr/bin/env python3
"""Les and Hazel Shepherd Bungalow (82000306), 185 Main St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-26).
One-story rectangular brick bungalow, narrow end east on Main, low proportions, wide filled eaves, Prairie suggestion; hipped roof, large gabled dormers front and right side; entry porch ell-shaped inset left front on massive brick piers/low brick wall; large horizontal window right facade; buff brick, concrete sills/porch coping, wide board band below eave with toothed molding, shiplap dormers, exposed rafters. Photo from east. Small frame barn to rear probably unrelated.
MATCH: Point-in 60a1b864 v2 score90 dist0 area196m2 bbox20.6x9.5; east 11.7m is bungalow, west remainder (rear barn/lot fabric) demoted to plinth. Southern candidate is Pendrey Cottage, rejected.
Anchor = footprint ring vertex-mean (-111.40147300000001, 42.230731), never the NRHP point. Frame u=east, v=north (rotated 0 deg where noted).
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82000306"; NAME='Les and Hazel Shepherd Bungalow'; GERS="60a1b864-b965-49a6-bd47-1d379fbaf90e"
ANG=0; EAVE=3.4; TOTAL=6.5
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.32, 0.28, 0.25, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-111.40147300000001,42.230731)
FOOTPRINTS=[{'gersId': '60a1b864-b965-49a6-bd47-1d379fbaf90e', 'version': 2, 'outline': [[-111.401598, 42.230774], [-111.401598, 42.230688], [-111.401348, 42.230688], [-111.401348, 42.230774], [-111.401598, 42.230774]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e60819c8b3d95bc030629f008a1d4540e60819c8b3d95bc032ca332f871d4540299485afafd95bc032ca332f871d4540299485afafd95bc030629f008a1d4540e60819c8b3d95bc030629f008a1d4540",-111.40147300000001,42.230731)
T,_th=uv_transform(ANG)
def quadP(s,pts,mat):
    nu=max(1,math.ceil(max(math.dist(pts[0],pts[1]),math.dist(pts[3],pts[2]))/1.25))
    nv=max(1,math.ceil(max(math.dist(pts[1],pts[2]),math.dist(pts[0],pts[3]))/1.25))
    def mix(i,j):
        a,b=i/nu,j/nv
        return tuple(pts[0][q]*(1-a)*(1-b)+pts[1][q]*a*(1-b)+pts[2][q]*a*b+pts[3][q]*(1-a)*b for q in range(3))
    for i in range(nu):
        for j in range(nv):
            q=[mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1)]
            s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in q])
def triP(s,a,b,c,mat):
    n=max(1,math.ceil(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/1.25))
    def mix(i,j):
        k=n-i-j; return tuple((a[q]*k+b[q]*i+c[q]*j)/n for q in range(3))
    for i in range(n):
        for j in range(n-i):
            s.B.g.triangle(mat,*[P(s.T(p[0],p[1]),p[2]) for p in (mix(i,j),mix(i+1,j),mix(i,j+1))])
            if i+j<n-1:
                s.B.g.triangle(mat,*[P(s.T(p[0],p[1]),p[2]) for p in (mix(i+1,j),mix(i+1,j+1),mix(i,j+1))])
def wallsP(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    segs=[]
    if "N" in sides: segs.append(((u0,v1),(u1,v1)))
    if "S" in sides: segs.append(((u1,v0),(u0,v0)))
    if "E" in sides: segs.append(((u1,v0),(u1,v1)))
    if "W" in sides: segs.append(((u0,v1),(u0,v0)))
    for p,q in segs:
        n=max(1,math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/1.25)); m=max(1,math.ceil(abs(h1-h0)/1.25))
        for i in range(n):
            a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
            for j in range(m): s.seg(a,b,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
def _rect(s,u,v,w,h0,h1,nx,ny,off,mat):
    du,dv=-ny,nx
    pts=[(u-du*w/2+nx*off,v-dv*w/2+ny*off,h0),(u+du*w/2+nx*off,v+dv*w/2+ny*off,h0),
         (u+du*w/2+nx*off,v+dv*w/2+ny*off,h1),(u-du*w/2+nx*off,v-dv*w/2+ny*off,h1)]
    quadP(s,pts,mat)
def op(s,u,v,w,h0,h1,nx,ny,mat="accent",frame=True):
    if frame: _rect(s,u,v,w+0.20,h0-0.07,h1+0.07,nx,ny,0.055,"trim")
    _rect(s,u,v,w,h0,h1,nx,ny,0.075,mat)  # plain sash, pale frame only (fix round)
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.3,mat="roof",frame=True):
    op(s,u,v,w,h0,h1,nx,ny,mat=mat,frame=frame)
def archwin(s,u,v,w,h0,h1,nx,ny):
    spring=h1-w/2; op(s,u,v,w,h0,spring,nx,ny)
    du,dv=-ny,nx
    for mat,off,rr in (("trim",0.055,w/2+0.10),("accent",0.075,w/2)):
        cen=(u+nx*off,v+ny*off,spring)
        for i in range(8):
            a1=math.pi*i/8; a2=math.pi*(i+1)/8
            p1=(u+du*rr*math.cos(a1)+nx*off,v+dv*rr*math.cos(a1)+ny*off,spring+rr*math.sin(a1))
            p2=(u+du*rr*math.cos(a2)+nx*off,v+dv*rr*math.cos(a2)+ny*off,spring+rr*math.sin(a2))
            s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),P(s.T(p1[0],p1[1]),p1[2]),P(s.T(p2[0],p2[1]),p2[2]))
def discwin(s,u,v,r,hc,nx,ny):
    du,dv=-ny,nx
    for mat,off,rr in (("trim",0.055,r+0.12),("accent",0.075,r)):
        cen=(u+nx*off,v+ny*off,hc)
        for i in range(16):
            a1=2*math.pi*i/16; a2=2*math.pi*(i+1)/16
            p1=(u+du*rr*math.cos(a1)+nx*off,v+dv*rr*math.cos(a1)+ny*off,hc+rr*math.sin(a1))
            p2=(u+du*rr*math.cos(a2)+nx*off,v+dv*rr*math.cos(a2)+ny*off,hc+rr*math.sin(a2))
            s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),P(s.T(p1[0],p1[1]),p1[2]),P(s.T(p2[0],p2[1]),p2[2]))
def gable(s,u0,u1,v0,v1,eave,ridge,axis="u",gmat="wall",over=0.35,mat="roof"):
    if axis=="u":
        vm=(v0+v1)/2
        quadP(s,[(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge)],mat)
        quadP(s,[(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge)],mat)
        triP(s,(u0,v0,eave),(u0,v1,eave),(u0,vm,ridge),gmat)
        triP(s,(u1,v1,eave),(u1,v0,eave),(u1,vm,ridge),gmat)
    else:
        um=(u0+u1)/2
        quadP(s,[(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v1+over,ridge),(um,v0-over,ridge)],mat)
        quadP(s,[(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v0-over,ridge),(um,v1+over,ridge)],mat)
        triP(s,(u0,v0,eave),(u1,v0,eave),(um,v0,ridge),gmat)
        triP(s,(u1,v1,eave),(u0,v1,eave),(um,v1,ridge),gmat)
def hip(s,u0,u1,v0,v1,eave,ridge,inset=None,over=0.35,mat="roof"):
    u0-=over;u1+=over;v0-=over;v1+=over
    if inset is None: inset=min(u1-u0,v1-v0)/2*0.92
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2;a,b=u0+inset,u1-inset
        quadP(s,[(u0,v0,eave),(u1,v0,eave),(b,vm,ridge),(a,vm,ridge)],mat)
        quadP(s,[(u1,v1,eave),(u0,v1,eave),(a,vm,ridge),(b,vm,ridge)],mat)
        triP(s,(u1,v0,eave),(u1,v1,eave),(b,vm,ridge),mat)
        triP(s,(u0,v1,eave),(u0,v0,eave),(a,vm,ridge),mat)
    else:
        um=(u0+u1)/2;a,b=v0+inset,v1-inset
        quadP(s,[(u1,v0,eave),(u1,v1,eave),(um,b,ridge),(um,a,ridge)],mat)
        quadP(s,[(u0,v1,eave),(u0,v0,eave),(um,a,ridge),(um,b,ridge)],mat)
        triP(s,(u0,v1,eave),(u1,v1,eave),(um,b,ridge),mat)
        triP(s,(u1,v0,eave),(u0,v0,eave),(um,a,ridge),mat)
def mansard(s,u0,u1,v0,v1,eave,shoulder,top,axis="u"):
    ins=1.05
    quadP(s,[(u0-0.3,v0-0.3,eave),(u1+0.3,v0-0.3,eave),(u1-ins,v0+ins,shoulder),(u0+ins,v0+ins,shoulder)],"roof")
    quadP(s,[(u1+0.3,v1+0.3,eave),(u0-0.3,v1+0.3,eave),(u0+ins,v1-ins,shoulder),(u1-ins,v1-ins,shoulder)],"roof")
    quadP(s,[(u1+0.3,v0-0.3,eave),(u1+0.3,v1+0.3,eave),(u1-ins,v1-ins,shoulder),(u1-ins,v0+ins,shoulder)],"roof")
    quadP(s,[(u0-0.3,v1+0.3,eave),(u0-0.3,v0-0.3,eave),(u0+ins,v0+ins,shoulder),(u0+ins,v1-ins,shoulder)],"roof")
    if axis=="u": gable(s,u0+ins,u1-ins,v0+ins,v1-ins,shoulder,top,axis="u",gmat="roof",over=0.05)
    else: gable(s,u0+ins,u1-ins,v0+ins,v1-ins,shoulder,top,axis="v",gmat="roof",over=0.05)
def shed(s,u0,u1,v0,v1,h0,h1,axis="v",over=0.25,mat="roof"):
    if axis=="v":
        quadP(s,[(u0-over,v0-over,h0),(u1+over,v0-over,h0),(u1+over,v1+over,h1),(u0-over,v1+over,h1)],mat)
        triP(s,(u0,v0,h0),(u0,v1,h1),(u0,v1,h0),"wall"); triP(s,(u1,v1,h1),(u1,v0,h0),(u1,v1,h0),"wall")
    else:
        quadP(s,[(u0-over,v1+over,h0),(u0-over,v0-over,h0),(u1+over,v0-over,h1),(u1+over,v1+over,h1)],mat)
        triP(s,(u0,v0,h0),(u1,v0,h1),(u1,v0,h0),"wall"); triP(s,(u1,v1,h1),(u0,v1,h0),(u1,v1,h0),"wall")
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    quadP(s,[(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h)],mat)
def flat(s,u0,u1,v0,v1,h,par=0.6):
    cap(s,u0,u1,v0,v1,h); wallsP(s,u0,u1,v0,v1,h,h+par,mat="wall")
    s.band(u0,u1,v0,v1,h+par-0.18,h+par,mat="trim",off=0.07)
def plinth(s,h=0.35):
    pts=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    for i in range(len(pts)):
        p,q=pts[i],pts[(i+1)%len(pts)]; n=max(1,math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/1.25))
        for k in range(n):
            a=(p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n); b=(p[0]+(q[0]-p[0])*(k+1)/n,p[1]+(q[1]-p[1])*(k+1)/n)
            s.seg(a,b,0,h,"roof")  # quiet earth-tone plinth (fix round)
    # ear-clip cap (outline may be concave; centroid fan would spill outside)
    idx=list(range(len(pts)))
    area=sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
    if area<0: idx.reverse()
    def cross(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def inside(p,a,b,c):
        return cross(a,b,p)>1e-9 and cross(b,c,p)>1e-9 and cross(c,a,p)>1e-9
    guard=0
    while len(idx)>3 and guard<500:
        guard+=1; done=False
        for k in range(len(idx)):
            a,b,c=[pts[idx[(k+j)%len(idx)]] for j in (-1,0,1)]
            if cross(a,b,c)<=1e-9: continue
            if any(inside(pts[j],a,b,c) for j in idx if pts[j] not in (a,b,c)): continue
            triP(s,(a[0],a[1],h),(b[0],b[1],h),(c[0],c[1],h),"roof")
            del idx[k]; done=True; break
        if not done: break
    if len(idx)==3:
        a,b,c=[pts[j] for j in idx]
        triP(s,(a[0],a[1],h),(b[0],b[1],h),(c[0],c[1],h),"roof")
def dormer(s,u,v,nx,ny,base,w=1.1,h=1.35,depth=1.25,arch=False):
    if ny==-1:
        wallsP(s,u-w/2,u+w/2,v,v+depth,base,base+h,mat="trim",sides="SEW")
        gable(s,u-w/2,u+w/2,v,v+depth,base+h,base+h+w*0.55,axis="v",gmat="trim",over=0.12)
    elif ny==1:
        wallsP(s,u-w/2,u+w/2,v-depth,v,base,base+h,mat="trim",sides="NEW")
        gable(s,u-w/2,u+w/2,v-depth,v,base+h,base+h+w*0.55,axis="v",gmat="trim",over=0.12)
    elif nx==1:
        wallsP(s,u-depth,u,v-w/2,v+w/2,base,base+h,mat="trim",sides="ENS")
        gable(s,u-depth,u,v-w/2,v+w/2,base+h,base+h+w*0.55,axis="u",gmat="trim",over=0.12)
    else:
        wallsP(s,u,u+depth,v-w/2,v+w/2,base,base+h,mat="trim",sides="WNS")
        gable(s,u,u+depth,v-w/2,v+w/2,base+h,base+h+w*0.55,axis="u",gmat="trim",over=0.12)
    if arch: archwin(s,u,v,w*0.62,base+0.2,base+h-0.05,nx,ny)
    else: op(s,u,v,w*0.62,base+0.25,base+h-0.15,nx,ny)
def chim(s,u,v,h0,h1,w=0.7,mat="wall"):
    s.chimney(u,v,h0,h1,w,mat)
def cols(s,pts,h0,h1,r=0.11):
    for u,v in pts: s.column(u,v,h0,h1,r)
def rail(s,u0,u1,v,h):
    s.box(u0,u1,v-0.05,v+0.05,h-0.08,h,mat="trim")
    n=max(2,int((u1-u0)/0.35))
    for i in range(n+1):
        u=u0+(u1-u0)*i/n; s.box(u-0.035,u+0.035,v-0.035,v+0.035,h-0.85,h,mat="trim")

def massing(s):
    plinth(s,0.35)
    wallsP(s,-1.5,10.2,-4.7,4.7,0,3.4,sides="SW")
    wallsP(s,-1.5,7.0,-4.7,4.7,0,3.4,sides="N")  # north wall stops at inset porch
    wallsP(s,-1.5,10.2,-4.7,2.0,0,3.4,sides="E")  # east front south of porch
    wallsP(s,7.0,10.2,2.0,4.7,0,3.4,sides="SW")  # porch back walls (door wall + sidewall)
    hip(s,-1.5,10.2,-4.7,4.7,3.4,5.7,inset=3.4,over=0.7)
    s.box(7.0,10.2,2.0,4.7,0,0.5,mat="wall")
    shed(s,7.0,10.4,1.9,4.9,3.45,3.15,axis="u")


def openings(s):
    dormer(s,9.4,0.6,1,0,3.55,w=2.0,h=1.5,depth=1.6)
    dormer(s,3.0,-4.7,0,-1,3.55,w=1.7,h=1.25,depth=1.5)
    door(s,7.0,3.35,1.05,1,0,h0=0.5,h1=2.75)
    op(s,10.2,-2.2,2.3,1.05,2.65,1,0)  # plate-glass window right of porch
    op(s,3.0,-4.7,1.6,1.0,2.6,0,-1); op(s,3.0,4.7,1.4,1.0,2.6,0,1)
    op(s,8.6,2.0,0.9,1.1,2.6,0,-1)  # porch sidewall window
    op(s,-1.5,0.0,1.0,1.1,2.6,-1,0); op(s,6.5,-4.7,1.2,1.1,2.6,0,-1)


def details(s):
    s.box(-1.5,10.2,-4.78,-4.62,2.85,3.4,mat="trim"); s.box(-1.58,-1.42,-4.7,4.7,2.85,3.4,mat="trim")  # board band, not across porch
    s.box(-1.5,7.0,4.62,4.78,2.85,3.4,mat="trim"); s.box(10.12,10.28,-4.7,2.0,2.85,3.4,mat="trim")
    for v in (2.25,4.45): s.box(9.62,10.25,v-0.31,v+0.31,0.5,3.15,mat="wall")  # massive brick piers
    s.box(9.85,10.28,2.0,4.7,2.88,3.18,mat="trim")  # concrete-coped porch beam on piers
    s.box(9.9,10.28,2.0,4.7,0.5,1.12,mat="wall"); s.box(9.85,10.32,2.0,4.7,1.12,1.24,mat="trim")  # low brick porch wall + coping
    s.box(7.0,10.2,4.45,4.75,0.5,1.15,mat="wall")


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
