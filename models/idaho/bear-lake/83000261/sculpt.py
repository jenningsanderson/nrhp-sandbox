#!/usr/bin/env python3
"""Russell Clayton Bungalow (83000261), 147 E. Center St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-26).
Small frame bungalow side-facing gables, hipped rear section; outset centered gabled porch on lean trebled posts on squared rough-stuccoed concrete pillars continuous with foundation, figure-four brackets/exposed rafters; clapboard body/gable; front door centered under porch, paired four-light-upper windows either side, tripled set west end-wall, shed box bay east, east entry hipped rear; two interior brick chimneys centered/left behind ridge, plain concrete caps. Photo from southwest.
MATCH: Nearest 16c9ffb9 v1 dist2.8m area139m2 bbox8.8x15.8; main plus rear hip inset, far north remainder plinth. Eastern 237m2 candidate rejected as neighbour/merged. Note same NRHP point is erroneously also assigned to Sheidigger (82000303, S of Paris); address/UTM here (147 E Center, 467310/4674865) fit this footprint.
Anchor = footprint ring vertex-mean (-111.3969735, 42.227138499999995), never the NRHP point. Frame u=east, v=north (rotated 0 deg where noted).
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="83000261"; NAME='Russell Clayton Bungalow'; GERS="16c9ffb9-3f49-44f7-ab37-09110762e3e8"
ANG=0; EAVE=3.6; TOTAL=6.4
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.28, 0.25, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-111.3969735,42.227138499999995)
FOOTPRINTS=[{'gersId': '16c9ffb9-3f49-44f7-ab37-09110762e3e8', 'version': 1, 'outline': [[-111.39692, 42.227067], [-111.39692, 42.22721], [-111.397027, 42.22721], [-111.397027, 42.227067], [-111.39692, 42.227067]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000036c8242367d95bc01b800d88101d454036c8242367d95bc07ea99f37151d45404128efe368d95bc07ea99f37151d45404128efe368d95bc01b800d88101d454036c8242367d95bc01b800d88101d4540",-111.3969735,42.227138499999995)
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
        wallsP(s,u-w/2,u+w/2,v,v+depth,base,base+h,sides="SEW")
        gable(s,u-w/2,u+w/2,v,v+depth,base+h,base+h+w*0.55,axis="v",over=0.12)
    elif ny==1:
        wallsP(s,u-w/2,u+w/2,v-depth,v,base,base+h,sides="NEW")
        gable(s,u-w/2,u+w/2,v-depth,v,base+h,base+h+w*0.55,axis="v",over=0.12)
    elif nx==1:
        wallsP(s,u-depth,u,v-w/2,v+w/2,base,base+h,sides="ENS")
        gable(s,u-depth,u,v-w/2,v+w/2,base+h,base+h+w*0.55,axis="u",over=0.12)
    else:
        wallsP(s,u,u+depth,v-w/2,v+w/2,base,base+h,sides="WNS")
        gable(s,u,u+depth,v-w/2,v+w/2,base+h,base+h+w*0.55,axis="u",over=0.12)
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
    wallsP(s,-4.3,4.3,-6.1,0.7,0,3.6); gable(s,-4.3,4.3,-6.1,0.7,3.6,6.2,axis="u",over=0.55)  # inset north, porch room south
    wallsP(s,-3.5,3.5,0.7,6.7,0,3.4); hip(s,-3.5,3.5,0.7,6.7,3.4,5.6,inset=3.0)
    s.box(-2.2,2.2,-7.85,-6.1,0,0.5,mat="trim")  # outset porch deck
    gable(s,-2.2,2.2,-7.7,-6.0,3.2,4.55,axis="v",over=0.1)  # outset gabled porch roof
    wallsP(s,3.9,4.45,-3.9,-1.7,0.8,3.0); shed(s,3.85,4.5,-4.0,-1.6,3.35,3.05,axis="u",over=0.08)


def openings(s):
    door(s,0.0,-6.1,1.1,0,-1,h0=0.5,h1=2.75)  # front door under porch
    for u in (-3.15,-2.25,2.25,3.15): op(s,u,-6.1,0.75,1.15,2.75,0,-1)
    for v in (-3.9,-2.7,-1.5): op(s,-4.3,v,0.85,1.15,2.75,-1,0)
    op(s,4.45,-2.8,1.2,1.15,2.75,1,0)
    door(s,3.5,3.7,1.0,1,0,h0=0.1,h1=2.6)
    op(s,0.0,6.7,0.95,1.1,2.7,0,1); op(s,-3.5,3.7,0.9,1.1,2.7,-1,0)
    op(s,-4.3,-2.7,0.85,4.2,5.3,-1,0)


def details(s):
    for u in (-1.95,1.95):
        for du in (-0.16,0.0,0.16): s.column(u+du,-7.5,0.5,3.2,0.08)  # trebled porch posts
        s.box(u-0.3,u+0.3,-7.85,-7.15,0,0.5,mat="wall")  # stuccoed pillar
    s.box(-2.2,2.2,-7.88,-7.58,2.92,3.2,mat="trim")  # porch beam, front
    s.box(-2.35,-2.05,-7.7,-6.1,2.92,3.2,mat="trim"); s.box(2.05,2.35,-7.7,-6.1,2.92,3.2,mat="trim")  # porch beams, sides
    chim(s,0.0,-0.9,4.6,6.4,0.6,mat="roof"); chim(s,-2.2,-0.9,4.6,6.4,0.6,mat="roof")


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
