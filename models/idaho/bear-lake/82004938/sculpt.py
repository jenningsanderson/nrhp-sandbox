#!/usr/bin/env python3
"""Arthur Pendrey Cottage (82004938), 193 Main St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-26).
Queen Anne cottage facing east at Main/West Second North; front entry porch right-hand intersection of crossing wings, front/side ells gabled, rear hip, small secondary porch right rear, bungaloid garage; tent-and-ridge porch open bay on slender fluted columns, front gable over broad bracketed square bay window four panes/double Queen Anne lights, sunburst above, fishscale gable vs shiplap body, vertically bisected circular gable light; one interior corbelled brick chimney. Photo from northeast.
MATCH: Point-in 2c37e34e v2 score90 dist0 area128m2 bbox13.3x9.6; cottage inset east/center, west remainder (garage/rear fabric) plinth. Southern candidate is Shepherd bungalow, rejected.
Anchor = footprint ring vertex-mean (-111.4014315, 42.230904499999994), never the NRHP point. Frame u=east, v=north (rotated 0 deg where noted).
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82004938"; NAME='Arthur Pendrey Cottage'; GERS="2c37e34e-a32d-407d-bdd5-60e14f9ec446"
ANG=0; EAVE=3.6; TOTAL=7.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.28, 0.25, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-111.4014315,42.230904499999994)
FOOTPRINTS=[{'gersId': '2c37e34e-a32d-407d-bdd5-60e14f9ec446', 'version': 2, 'outline': [[-111.401351, 42.230861], [-111.401351, 42.230948], [-111.401512, 42.230948], [-111.401512, 42.230861], [-111.401351, 42.230861]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e2cd1abcafd95bc0ff756eda8c1d4540e2cd1abcafd95bc0ce893db48f1d4540e63c635fb2d95bc0ce893db48f1d4540e63c635fb2d95bc0ff756eda8c1d4540e2cd1abcafd95bc0ff756eda8c1d4540",-111.4014315,42.230904499999994)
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
    wallsP(s,1.0,6.5,-4.7,0.5,0,3.6); gable(s,1.0,6.5,-4.7,0.5,3.6,6.8,axis="u")  # fishscale gable in wall material
    wallsP(s,-2.0,4.0,0.5,4.7,0,3.6); gable(s,-2.0,4.0,0.5,4.7,3.6,6.4,axis="v")
    wallsP(s,-6.0,-2.0,-3.0,3.0,0,3.2); hip(s,-6.0,-2.0,-3.0,3.0,3.2,5.0,inset=2.6)
    wallsP(s,5.7,6.6,-3.6,-0.6,0,3.0); hip(s,5.6,6.7,-3.7,-0.5,3.0,3.9,inset=0.45,over=0.1)
    s.box(4.0,6.5,0.5,4.0,0,0.45,mat="trim")
    s.pyramid(5.25,2.25,1.45,1.95,3.35,4.7,mat="roof")


def openings(s):
    op(s,6.6,-2.1,1.7,1.0,2.8,1,0); discwin(s,6.5,-2.1,0.42,5.0,1,0)
    door(s,4.0,2.25,1.05,1,0,h0=0.45,h1=2.7)
    op(s,1.0,4.7,1.1,1.0,2.8,0,1); op(s,3.5,-4.7,1.1,1.0,2.8,0,-1)
    op(s,-4.0,-3.0,1.0,1.0,2.7,0,-1); op(s,-2.0,2.6,0.9,4.3,5.4,-1,0)
    op(s,-6.0,0.0,0.95,1.0,2.7,-1,0); op(s,1.0,2.6,0.95,1.0,2.8,0,1); door(s,-4.0,3.0,1.0,0,1,h0=0.05,h1=2.6)
    op(s,5.7,-4.7,0.9,1.0,2.8,0,-1)


def details(s):
    cols(s,[(6.25,0.8),(6.25,2.25),(6.25,3.7),(4.3,3.7)],0.45,3.35,r=0.13)
    s.box(6.02,6.48,0.5,4.0,3.08,3.35,mat="trim")  # porch beam, east
    s.box(4.0,6.5,3.72,4.02,3.08,3.35,mat="trim")  # porch beam, north
    for v in (-3.3,-2.1,-0.9): s.box(6.3,6.72,v-0.11,v+0.11,2.45,2.95,mat="trim")  # bay brackets
    s.box(6.55,6.72,-3.0,-1.2,2.9,3.35,mat="trim")
    chim(s,0.5,0.5,5.0,7.0,0.55,mat="roof")


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
