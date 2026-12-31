#!/usr/bin/env python3
"""Immaculate Heart of Mary (93000742), 909 E. Washington St., Phoenix.
Evidence (NPS nomination Section 7 read, Photos PDF viewed): 1928 Second Renaissance/North Italian, stucco-sheathed brick, 150x50ft, gable roof, twin stepped 5-story domed bell towers with crosses framing recessed 3-story gable, arcaded balcony, large rose window, arched vestibule, tall arched sanctuary windows infilled stucco between pilasters, 6 bays. Photos 1-3 viewed.
Match: point-in-footprint + name-sim 0.75; nave shrunk to documented 15.6m width between towers within 24.0x40.9m footprint. GERS 6466c7fe-f4f1-4e0f-bb78-c0aa20ca39f0 v3 score 108.8 dist 0.0m area 885.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=east, v=north (Phoenix grid), ranges/openings explicit metres about anchor.
Openings are flat dark strip-panels proud of modelled wall planes with pale trim backing, sub-panels <=1.1m; infilled openings pale trim panels.
Walls/roofs panelized ~1.6m. No invented chimneys/dormers/signage; sign panels blank pale where documented. Accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="93000742"; NAME='Immaculate Heart of Mary'; GERS="6466c7fe-f4f1-4e0f-bb78-c0aa20ca39f0"
ANG=0; EAVE=9.6; TOTAL=19.7
WALL=[0.87, 0.82, 0.72, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stucco"
ANCHOR=(-112.06185351,33.44804564)
FOOTPRINTS=[{'gersId':"6466c7fe-f4f1-4e0f-bb78-c0aa20ca39f0",'version':3,'outline':[[-112.061955, 33.4477667], [-112.061715, 33.4477676], [-112.0617168, 33.4480921], [-112.0617068, 33.4480922], [-112.061707, 33.4481363], [-112.061768, 33.4481361], [-112.0617678, 33.4481147], [-112.0618409, 33.4481144], [-112.0619133, 33.4481141], [-112.0619135, 33.4481357], [-112.0619569, 33.4481355], [-112.061965, 33.4481355], [-112.0619648, 33.4480885], [-112.0619568, 33.4480885], [-112.061955, 33.4477667]]}]
RANGES=[(-6.2, 9.4, -30.6, 7.4, 9.6, ('gable_v', 13.2)), (-10.0, -6.2, 5.2, 9.7, 15.5, ('flat',)), (9.4, 13.2, 5.2, 9.7, 15.5, ('flat',))]
OPENINGS=[(0, 'E', 6, 1.4, 3.0, 8.0, 'arch_trim', ()), (0, 'E', 6, 0.9, 0.9, 2.4, 'rect', ()), (0, 'W', 6, 1.4, 3.0, 8.0, 'arch_trim', ()), (0, 'W', 6, 0.9, 0.9, 2.4, 'rect', ()), (0, 'N', [0.5], 1.8, 0.2, 3.6, 'arch', ()), (0, 'N', [0.18, 0.82], 1.0, 1.0, 3.2, 'arch', ()), (0, 'S', 3, 1.1, 1.2, 4.2, 'arch', ()), (0, 'S', [0.5], 1.2, 5.2, 8.2, 'arch', ()), (1, 'N', [0.5], 1.0, 1.0, 3.4, 'arch', ()), (1, 'N', [0.5], 1.0, 5.2, 7.8, 'arch', ()), (1, 'N', [0.5], 1.0, 9.4, 12.0, 'arch', ()), (1, 'N', [0.5], 0.9, 13.2, 15.0, 'arch', ()), (1, 'W', [0.5], 1.0, 5.2, 7.8, 'arch', ()), (1, 'W', [0.5], 1.0, 9.4, 12.0, 'arch', ()), (2, 'N', [0.5], 1.0, 1.0, 3.4, 'arch', ()), (2, 'N', [0.5], 1.0, 5.2, 7.8, 'arch', ()), (2, 'N', [0.5], 1.0, 9.4, 12.0, 'arch', ()), (2, 'N', [0.5], 0.9, 13.2, 15.0, 'arch', ()), (2, 'E', [0.5], 1.0, 5.2, 7.8, 'arch', ()), (2, 'E', [0.5], 1.0, 9.4, 12.0, 'arch', ())]
EXTRAS=[('band', 0, 8.9, 9.6, 'trim'), ('disc_n', 1.6, 7.4, 7.0, 1.7), ('arcade_n', -6.2, 9.4, 9.55, 5, 0.2, 4.85), ('box', -6.2, 9.4, 7.4, 9.7, 4.6, 4.85, 'trim'), ('steps_n', 1.6, 9.7, 3.4, 0.45), ('box', -9.799999999999999, -6.3999999999999995, 5.75, 9.15, 15.5, 16.1, 'wall'), ('box', -9.4, -6.8, 6.15, 8.75, 16.1, 16.7, 'wall'), ('cyl', -8.1, 7.45, 1.25, 16.7, 17.7, 'wall', 12), ('cone', -8.1, 7.45, 1.45, 17.7, 18.9, 'roof', 12), ('cross', -8.1, 7.45, 18.9, 19.7), ('box', 9.600000000000001, 13.0, 5.75, 9.15, 15.5, 16.1, 'wall'), ('box', 10.0, 12.600000000000001, 6.15, 8.75, 16.1, 16.7, 'wall'), ('cyl', 11.3, 7.45, 1.25, 16.7, 17.7, 'wall', 12), ('cone', 11.3, 7.45, 1.45, 17.7, 18.9, 'roof', 12), ('cross', 11.3, 7.45, 18.9, 19.7), ('cross', 1.6, 7.4, 13.2, 14.1), ('box', -6.48, -6.18, -24.580000000000002, -24.02, 0.8, 8.8, 'trim'), ('box', 9.18, 9.48, -24.580000000000002, -24.02, 0.8, 8.8, 'trim'), ('box', -6.48, -6.18, -18.28, -17.72, 0.8, 8.8, 'trim'), ('box', 9.18, 9.48, -18.28, -17.72, 0.8, 8.8, 'trim'), ('box', -6.48, -6.18, -11.879999999999999, -11.32, 0.8, 8.8, 'trim'), ('box', 9.18, 9.48, -11.879999999999999, -11.32, 0.8, 8.8, 'trim'), ('box', -6.48, -6.18, -5.58, -5.02, 0.8, 8.8, 'trim'), ('box', 9.18, 9.48, -5.58, -5.02, 0.8, 8.8, 'trim'), ('box', -6.48, -6.18, 0.72, 1.28, 0.8, 8.8, 'trim'), ('box', 9.18, 9.48, 0.72, 1.28, 0.8, 8.8, 'trim'), ('box', -10.16, -6.04, 5.04, 9.86, 3.7, 3.98, 'trim'), ('box', -10.16, -6.04, 5.04, 9.86, 8.1, 8.38, 'trim'), ('box', -10.16, -6.04, 5.04, 9.86, 12.3, 12.58, 'trim'), ('box', -10.16, -6.04, 5.04, 9.86, 15.2, 15.48, 'trim'), ('box', -10.17, -9.83, 9.52, 9.88, 0.0, 15.5, 'trim'), ('box', -6.37, -6.03, 9.52, 9.88, 0.0, 15.5, 'trim'), ('box', -10.18, -9.98, 7.28, 7.62, 0.0, 15.5, 'trim'), ('box', 9.24, 13.36, 5.04, 9.86, 3.7, 3.98, 'trim'), ('box', 9.24, 13.36, 5.04, 9.86, 8.1, 8.38, 'trim'), ('box', 9.24, 13.36, 5.04, 9.86, 12.3, 12.58, 'trim'), ('box', 9.24, 13.36, 5.04, 9.86, 15.2, 15.48, 'trim'), ('box', 9.23, 9.57, 9.52, 9.88, 0.0, 15.5, 'trim'), ('box', 13.03, 13.37, 9.52, 9.88, 0.0, 15.5, 'trim'), ('box', 13.18, 13.38, 7.28, 7.62, 0.0, 15.5, 'trim'), ('box', 3.321, 3.661, 7.38, 7.66, 7.163, 7.503, 'trim'), ('box', 3.093, 3.433, 7.38, 7.66, 7.79, 8.13, 'trim'), ('box', 2.664, 3.004, 7.38, 7.66, 8.301, 8.641, 'trim'), ('box', 2.087, 2.427, 7.38, 7.66, 8.634, 8.974, 'trim'), ('box', 1.43, 1.77, 7.38, 7.66, 8.75, 9.09, 'trim'), ('box', 0.773, 1.113, 7.38, 7.66, 8.634, 8.974, 'trim'), ('box', 0.196, 0.536, 7.38, 7.66, 8.301, 8.641, 'trim'), ('box', -0.233, 0.107, 7.38, 7.66, 7.79, 8.13, 'trim'), ('box', -0.461, -0.121, 7.38, 7.66, 7.163, 7.503, 'trim'), ('box', 0.893, 1.333, 7.36, 7.62, 12.815, 13.135, 'trim'), ('box', -0.082, 0.358, 7.36, 7.62, 12.365, 12.685, 'trim'), ('box', -1.057, -0.617, 7.36, 7.62, 11.915, 12.235, 'trim'), ('box', -2.033, -1.593, 7.36, 7.62, 11.465, 11.785, 'trim'), ('box', -3.008, -2.567, 7.36, 7.62, 11.015, 11.335, 'trim'), ('box', -3.982, -3.542, 7.36, 7.62, 10.565, 10.885, 'trim'), ('box', -4.957, -4.517, 7.36, 7.62, 10.115, 10.435, 'trim'), ('box', -5.933, -5.493, 7.36, 7.62, 9.665, 9.985, 'trim'), ('box', 1.867, 2.308, 7.36, 7.62, 12.815, 13.135, 'trim'), ('box', 2.842, 3.283, 7.36, 7.62, 12.365, 12.685, 'trim'), ('box', 3.817, 4.257, 7.36, 7.62, 11.915, 12.235, 'trim'), ('box', 4.793, 5.232, 7.36, 7.62, 11.465, 11.785, 'trim'), ('box', 5.768, 6.208, 7.36, 7.62, 11.015, 11.335, 'trim'), ('box', 6.743, 7.183, 7.36, 7.62, 10.565, 10.885, 'trim'), ('box', 7.718, 8.158, 7.36, 7.62, 10.115, 10.435, 'trim'), ('box', 8.692, 9.133, 7.36, 7.62, 9.665, 9.985, 'trim'), ('box', -6.2, 9.4, 8.85, 9.88, 4.85, 5.06, 'trim'), ('box', -6.2, 9.4, 9.68, 9.84, 5.72, 5.88, 'trim'), ('box', -5.938, -5.838, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', -5.314, -5.214, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', -4.69, -4.59, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', -4.066, -3.966, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', -3.442, -3.342, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', -2.818, -2.718, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', -2.194, -2.094, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', -1.57, -1.47, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', -0.946, -0.846, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', -0.322, -0.222, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 0.302, 0.402, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 0.926, 1.026, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 1.55, 1.65, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 2.174, 2.274, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 2.798, 2.898, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 3.422, 3.522, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 4.046, 4.146, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 4.67, 4.77, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 5.294, 5.394, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 5.918, 6.018, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 6.542, 6.642, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 7.166, 7.266, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 7.79, 7.89, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 8.414, 8.514, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 9.038, 9.138, 9.7, 9.82, 5.06, 5.72, 'trim'), ('box', 0.08, 0.48, 7.36, 7.68, 0.0, 4.6, 'trim'), ('box', 0.0, 0.56, 7.36, 7.72, 4.6, 4.85, 'trim'), ('box', 2.72, 3.12, 7.36, 7.68, 0.0, 4.6, 'trim'), ('box', 2.64, 3.2, 7.36, 7.72, 4.6, 4.85, 'trim')]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000b7b41a12f7035cc0725e526b50b940400dab7823f3035cc0ad1adf7250b940404867052bf3035cc0488cf9145bb9404036fc1301f3035cc0dd4bd0155bb94040cbbbea01f3035cc04253c0875cb940401efcc401f4035cc018d412865cb94040893cee00f4035cc0adad8ed25bb9404089c38833f5035cc0ef6e0ad05bb94040ffab3363f6035cc0303086cd5bb94040946b0a64f6035cc0c5d5b7825cb94040bdd0121af7035cc09b560a815cb94040c91f0c3cf7035cc09b560a815cb940403460353bf7035cc05a9bc6f65ab94040f370a719f7035cc05a9bc6f65ab94040b7b41a12f7035cc0725e526b50b94040",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def nrm(pts):
    a=[T(p[0],p[1])+[p[2]] for p in pts]
    u=[a[1][i]-a[0][i] for i in range(3)]; v=[a[2][i]-a[0][i] for i in range(3)]
    c=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
    L=math.sqrt(sum(x*x for x in c)) or 1; c=[x/L for x in c]
    return [c[0],c[2],-c[1]]
def quad(s,mat,pts):
    nu=max(1,math.ceil(max(math.dist(pts[0],pts[1]),math.dist(pts[3],pts[2]))/1.6))
    nv=max(1,math.ceil(max(math.dist(pts[1],pts[2]),math.dist(pts[0],pts[3]))/1.6))
    def mix(i,j):
        a,b=i/nu,j/nv
        return tuple(pts[0][q]*(1-a)*(1-b)+pts[1][q]*a*(1-b)+pts[2][q]*a*b+pts[3][q]*(1-a)*b for q in range(3))
    for i in range(nu):
        for j in range(nv):
            p=[mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1)]
            s.B.g.quad(mat,*[P(T(q[0],q[1]),q[2]) for q in p],u=1,v=1,normal=nrm(p))
def tri(s,mat,a,b,c):
    n=max(1,math.ceil(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/1.6))
    def mix(i,j):
        k=n-i-j; return tuple((a[q]*k+b[q]*i+c[q]*j)/n for q in range(3))
    for i in range(n):
        for j in range(n-i):
            p=[mix(i,j),mix(i+1,j),mix(i,j+1)]
            s.B.g.triangle(mat,*[P(T(q[0],q[1]),q[2]) for q in p],normal=nrm(p))
            if i+j<n-1:
                p=[mix(i+1,j),mix(i+1,j+1),mix(i,j+1)]
                s.B.g.triangle(mat,*[P(T(q[0],q[1]),q[2]) for q in p],normal=nrm(p))
def face_seg(r,face):
    u0,u1,v0,v1=r[:4]
    return {"S":((u0,v0),(u1,v0)),"N":((u1,v1),(u0,v1)),"E":((u1,v0),(u1,v1)),"W":((u0,v1),(u0,v0))}[face]
def wall_seg(s,a,b,h0,h1,mat="wall",off=0.0):
    d=(b[0]-a[0],b[1]-a[1]); L=math.hypot(*d) or 1; o=(d[1]/L,-d[0]/L)
    a2=(a[0]+o[0]*off,a[1]+o[1]*off); b2=(b[0]+o[0]*off,b[1]+o[1]*off)
    quad(s,mat,[(a2[0],a2[1],h0),(b2[0],b2[1],h0),(b2[0],b2[1],h1),(a2[0],a2[1],h1)])
def roof_range(s,r):
    u0,u1,v0,v1,e,roof=r; kind=roof[0]; ov=0.22
    if kind=="flat":
        quad(s,"roof",[(u0+0.35,v0+0.35,e-0.45),(u1-0.35,v0+0.35,e-0.45),(u1-0.35,v1-0.35,e-0.45),(u0+0.35,v1-0.35,e-0.45)])
    elif kind=="gable_u":
        ridge=roof[1]; vm=(v0+v1)/2
        quad(s,"roof",[(u0-ov,v0-ov,e),(u1+ov,v0-ov,e),(u1+ov,vm,ridge),(u0-ov,vm,ridge)])
        quad(s,"roof",[(u1+ov,v1+ov,e),(u0-ov,v1+ov,e),(u0-ov,vm,ridge),(u1+ov,vm,ridge)])
        tri(s,"wall",(u0,v1,e),(u0,v0,e),(u0,vm,ridge)); tri(s,"wall",(u1,v0,e),(u1,v1,e),(u1,vm,ridge))
    elif kind=="gable_v":
        ridge=roof[1]; um=(u0+u1)/2
        quad(s,"roof",[(u1+ov,v0-ov,e),(u1+ov,v1+ov,e),(um,v1+ov,ridge),(um,v0-ov,ridge)])
        quad(s,"roof",[(u0-ov,v1+ov,e),(u0-ov,v0-ov,e),(um,v0-ov,ridge),(um,v1+ov,ridge)])
        tri(s,"wall",(u0,v0,e),(u1,v0,e),(um,v0,ridge)); tri(s,"wall",(u1,v1,e),(u0,v1,e),(um,v1,ridge))
    elif kind=="hip":
        ridge,inset=roof[1],roof[2]; a,b,c,dd=u0-ov,u1+ov,v0-ov,v1+ov
        if (b-a)>=(dd-c):
            vm=(c+dd)/2; x0,x1=a+inset,b-inset
            quad(s,"roof",[(a,c,e),(b,c,e),(x1,vm,ridge),(x0,vm,ridge)])
            quad(s,"roof",[(b,dd,e),(a,dd,e),(x0,vm,ridge),(x1,vm,ridge)])
            tri(s,"roof",(b,c,e),(b,dd,e),(x1,vm,ridge)); tri(s,"roof",(a,dd,e),(a,c,e),(x0,vm,ridge))
        else:
            um=(a+b)/2; y0,y1=c+inset,dd-inset
            quad(s,"roof",[(b,c,e),(b,dd,e),(um,y1,ridge),(um,y0,ridge)])
            quad(s,"roof",[(a,dd,e),(a,c,e),(um,y0,ridge),(um,y1,ridge)])
            tri(s,"roof",(a,dd,e),(b,dd,e),(um,y1,ridge)); tri(s,"roof",(b,c,e),(a,c,e),(um,y0,ridge))
    elif kind=="shed_v":
        quad(s,"roof",[(u0-ov,v0-ov,roof[1]),(u1+ov,v0-ov,roof[1]),(u1+ov,v1+ov,roof[2]),(u0-ov,v1+ov,roof[2])])
        tri(s,"wall",(u0,v0,roof[1]),(u0,v1,roof[2]),(u0,v1,roof[1])); tri(s,"wall",(u1,v1,roof[2]),(u1,v0,roof[1]),(u1,v1,roof[1]))
    elif kind=="shed_u":
        quad(s,"roof",[(u0-ov,v1+ov,roof[1]),(u0-ov,v0-ov,roof[1]),(u1+ov,v0-ov,roof[2]),(u1+ov,v1+ov,roof[2])])
        tri(s,"wall",(u0,v0,roof[1]),(u1,v0,roof[2]),(u1,v0,roof[1])); tri(s,"wall",(u1,v1,roof[2]),(u0,v1,roof[1]),(u1,v1,roof[1]))
def massing(s):
    for r in RANGES:
        for face in "SNWE":
            a,b=face_seg(r,face); wall_seg(s,a,b,0,r[4])
        roof_range(s,r)
def panel(s,a,b,t,w,h0,h1,kind="rect"):
    mat="accent"
    if kind.endswith("_trim"): kind=kind[:-5]; mat="trim"
    if w>1.1 and kind in ("rect","door"):
        n=math.ceil(w/1.05)
        for i in range(n):
            panel(s,a,b,t+((i+0.5)/n-0.5)*w/math.hypot(b[0]-a[0],b[1]-a[1]),w/n-0.07,h0,h1,kind if mat=="accent" else kind+"_trim")
        return
    d=(b[0]-a[0],b[1]-a[1]); L=math.hypot(*d) or 1; dirv=(d[0]/L,d[1]/L); o=(dirv[1],-dirv[0])
    cx=a[0]+d[0]*t; cy=a[1]+d[1]*t
    def pt(along,h,off): return (cx+dirv[0]*along+o[0]*off,cy+dirv[1]*along+o[1]*off,h)
    def outline(wid,hh0,hh1):
        if kind=="arch":
            r=wid/2; spring=hh1-r; pts=[(-wid/2,hh0),(wid/2,hh0),(wid/2,spring)]
            for i in range(1,8):
                ang=math.pi*i/8; pts.append((r*math.cos(ang),spring+r*math.sin(ang)))
            pts.append((-wid/2,spring)); return pts
        if kind=="gothic":
            spring=hh0+(hh1-hh0)*0.68
            return [(-wid/2,hh0),(wid/2,hh0),(wid/2,spring),(wid*0.30,hh0+(hh1-hh0)*0.88),(0,hh1),(-wid*0.30,hh0+(hh1-hh0)*0.88),(-wid/2,spring)]
        if kind=="disc":
            r=wid/2; hc=(hh0+hh1)/2
            return [(r*math.cos(2*math.pi*i/14),hc+r*math.sin(2*math.pi*i/14)) for i in range(14)]
        return [(-wid/2,hh0),(wid/2,hh0),(wid/2,hh1),(-wid/2,hh1)]
    for wid,hh0,hh1,off,m in [(w+0.18,h0-0.07,h1+0.07,0.055,"trim" if mat=="accent" else "wall"),(w,h0,h1,0.09,mat)]:
        pts=[pt(x,h,off) for x,h in outline(wid,hh0,hh1)]
        cen=tuple(sum(p[q] for p in pts)/len(pts) for q in range(3))
        for i in range(len(pts)):
            p=[cen,pts[i],pts[(i+1)%len(pts)]]
            s.B.g.triangle(m,*[P(T(q[0],q[1]),q[2]) for q in p],normal=nrm(p))
    if kind in ("rect","door") and mat=="accent":
        quad(s,"trim",[pt(-0.035,h0,0.11),pt(0.035,h0,0.11),pt(0.035,h1,0.11),pt(-0.035,h1,0.11)])
        hm=(h0+h1)/2
        quad(s,"trim",[pt(-w/2,hm-0.035,0.11),pt(w/2,hm-0.035,0.11),pt(w/2,hm+0.035,0.11),pt(-w/2,hm+0.035,0.11)])
def openings(s):
    for ri,face,ts,w,h0,h1,kind,skip in OPENINGS:
        a,b=face_seg(RANGES[ri],face)
        if isinstance(ts,int): ts=[(i+0.5)/ts for i in range(ts) if i not in skip]
        for t in ts: panel(s,a,b,t,w,h0,h1,kind)
def band(s,r,h0,h1,mat):
    for face in "SNWE":
        a,b=face_seg(r,face); wall_seg(s,a,b,h0,h1,mat,off=0.07)
def porch(s,u0,u1,v0,v1,deck,top,edge,ncols,roofkind):
    s.box(u0,u1,v0,v1,0,deck,mat="trim")
    if edge=="S": pts=[(u0+(u1-u0)*i/(ncols-1),v0+0.18) for i in range(ncols)]; beam=(u0,u1,v0,v0+0.3)
    elif edge=="N": pts=[(u0+(u1-u0)*i/(ncols-1),v1-0.18) for i in range(ncols)]; beam=(u0,u1,v1-0.3,v1)
    elif edge=="E": pts=[(u1-0.18,v0+(v1-v0)*i/(ncols-1)) for i in range(ncols)]; beam=(u1-0.3,u1,v0,v1)
    else: pts=[(u0+0.18,v0+(v1-v0)*i/(ncols-1)) for i in range(ncols)]; beam=(u0,u0+0.3,v0,v1)
    for u,v in pts: s.column(u,v,deck,top-0.18,0.13,mat="trim")
    s.box(beam[0],beam[1],beam[2],beam[3],top-0.38,top-0.14,mat="trim")
    if roofkind=="flat": s.box(u0-0.2,u1+0.2,v0-0.2,v1+0.2,top-0.14,top+0.08,mat="roof")
    elif roofkind=="hip": roof_range(s,(u0,u1,v0,v1,top-0.15,("hip",top+0.7,1.1)))
    elif roofkind=="gable_v": roof_range(s,(u0,u1,v0,v1,top-0.15,("gable_v",top+0.75)))
    elif roofkind=="shed_v": roof_range(s,(u0,u1,v0,v1,top,("shed_v",top-0.35,top+0.25)))
    elif roofkind=="shed_u": roof_range(s,(u0,u1,v0,v1,top,("shed_u",top+0.25,top-0.35)))
    else: roof_range(s,(u0,u1,v0,v1,top-0.15,("gable_u",top+0.75)))
def arcade(s,a,b,n,h0,top):
    d=(b[0]-a[0],b[1]-a[1]); L=math.hypot(*d); dirv=(d[0]/L,d[1]/L); o=(dirv[1],-dirv[0])
    spring=top-1.15
    wall_seg(s,a,b,spring+0.5,top,"wall",off=0.02)
    for i in range(n+1):
        t=i/n; cx=a[0]+d[0]*t; cy=a[1]+d[1]*t
        s.box(cx-0.26,cx+0.26,cy-0.26,cy+0.26,h0,spring+0.5,mat="wall")
    for i in range(n):
        cx=a[0]+d[0]*(i+0.5)/n; cy=a[1]+d[1]*(i+0.5)/n; r=L/n/2-0.26
        for k in range(7):
            ang=math.pi*(k+0.5)/7; px=cx+dirv[0]*r*math.cos(ang)+o[0]*0.05; py=cy+dirv[1]*r*math.cos(ang)+o[1]*0.05
            s.box(px-0.15,px+0.15,py-0.15,py+0.15,spring+r*math.sin(ang)-0.15,spring+r*math.sin(ang)+0.15,mat="trim")
def dormer(s,u,v,face,hb):
    w,h,dep=1.05,1.35,1.55
    if face in "SN":
        sgn=1 if face=="S" else -1; v1=v+sgn*dep; lo,hi=min(v,v1),max(v,v1)
        for f in ("E","W",face):
            a,b=face_seg((u-w/2,u+w/2,lo,hi),f); wall_seg(s,a,b,hb,hb+h)
        roof_range(s,(u-w/2,u+w/2,lo,hi,hb+h,("gable_v",hb+h+0.55)))
        seg=((u-w/2,v),(u+w/2,v)) if face=="S" else ((u+w/2,v),(u-w/2,v))
    else:
        sgn=1 if face=="W" else -1; u1=u+sgn*dep; lo,hi=min(u,u1),max(u,u1)
        for f in ("N","S",face):
            a,b=face_seg((lo,hi,v-w/2,v+w/2),f); wall_seg(s,a,b,hb,hb+h)
        roof_range(s,(lo,hi,v-w/2,v+w/2,hb+h,("gable_u",hb+h+0.55)))
        seg=((u,v-w/2),(u,v+w/2)) if face=="E" else ((u,v+w/2),(u,v-w/2))
    panel(s,seg[0],seg[1],0.5,w*0.62,hb+0.22,hb+h-0.14,"rect")
def refinement(s):
    for ex in EXTRAS:
        k=ex[0]
        if k=="band": band(s,RANGES[ex[1]],ex[2],ex[3],ex[4])
        elif k=="box": s.box(ex[1],ex[2],ex[3],ex[4],ex[5],ex[6],mat=ex[7])
        elif k=="cyl": s.cyl(ex[1],ex[2],ex[3],ex[4],ex[5],mat=ex[6],seg=ex[7])
        elif k=="cone": s.cone(ex[1],ex[2],ex[3],ex[4],ex[5],mat=ex[6],seg=ex[7])
        elif k=="chimney": s.chimney(ex[1],ex[2],ex[3],ex[4],ex[5],mat="wall")
        elif k=="porch": porch(s,*ex[1:])
        elif k=="cross":
            s.box(ex[1]-0.07,ex[1]+0.07,ex[2]-0.07,ex[2]+0.07,ex[3],ex[4],mat="trim")
            s.box(ex[1]-0.38,ex[1]+0.38,ex[2]-0.07,ex[2]+0.07,ex[4]-0.42,ex[4]-0.28,mat="trim")
        elif k=="crenel":
            r=RANGES[ex[1]]
            for face in "SNWE":
                a,b=face_seg(r,face); L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(2,int(L/0.85))
                for i in range(n):
                    t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
                    s.box(u-0.24,u+0.24,v-0.24,v+0.24,r[4],r[4]+0.5,mat="wall")
        elif k.startswith("sign_"):
            f=k[-1]
            seg={"s":((ex[1]+ex[4]/2,ex[2]),(ex[1]-ex[4]/2,ex[2])),"n":((ex[1]-ex[4]/2,ex[2]),(ex[1]+ex[4]/2,ex[2])),
                  "e":((ex[1],ex[2]-ex[4]/2),(ex[1],ex[2]+ex[4]/2)),"w":((ex[1],ex[2]+ex[4]/2),(ex[1],ex[2]-ex[4]/2))}[f]
            wall_seg(s,seg[0],seg[1],ex[3]-ex[5]/2,ex[3]+ex[5]/2,"trim",off=0.10)
        elif k.startswith("steps_"):
            f=k[-1]
            for i in range(3):
                if f=="s": s.box(ex[1]-ex[3]/2,ex[1]+ex[3]/2,ex[2]-0.95+i*0.32,ex[2]-0.63+i*0.32,0,ex[4]*(i+1)/3,mat="trim")
                elif f=="n": s.box(ex[1]-ex[3]/2,ex[1]+ex[3]/2,ex[2]+0.63-i*0.32,ex[2]+0.95-i*0.32,0,ex[4]*(i+1)/3,mat="trim")
                elif f=="e": s.box(ex[1]+0.63-i*0.32,ex[1]+0.95-i*0.32,ex[2]-ex[3]/2,ex[2]+ex[3]/2,0,ex[4]*(i+1)/3,mat="trim")
                else: s.box(ex[1]-0.95+i*0.32,ex[1]-0.63+i*0.32,ex[2]-ex[3]/2,ex[2]+ex[3]/2,0,ex[4]*(i+1)/3,mat="trim")
        elif k.startswith("disc_"):
            f=k[-1]
            seg={"s":((ex[1]+1,ex[2]),(ex[1]-1,ex[2])),"n":((ex[1]-1,ex[2]),(ex[1]+1,ex[2])),
                  "e":((ex[1],ex[2]-1),(ex[1],ex[2]+1)),"w":((ex[1],ex[2]+1),(ex[1],ex[2]-1))}[f]
            panel(s,seg[0],seg[1],0.5,ex[4]*2,ex[3]-ex[4],ex[3]+ex[4],"disc")
        elif k=="win_at":
            u,v,face,w,h0,h1,kind=ex[1],ex[2],ex[3],ex[4],ex[5],ex[6],ex[7]
            seg={"S":((u-1,v),(u+1,v)),"N":((u+1,v),(u-1,v)),"E":((u,v-1),(u,v+1)),"W":((u,v+1),(u,v-1))}[face]
            panel(s,seg[0],seg[1],0.5,w,h0,h1,kind)
        elif k.startswith("dormer_"): dormer(s,ex[1],ex[2],k[-1].upper(),ex[3])
        elif k.startswith("arcade_"):
            f=k[-1]
            if f=="n": arcade(s,(ex[2],ex[3]),(ex[1],ex[3]),ex[4],ex[5],ex[6])
            elif f=="s": arcade(s,(ex[1],ex[3]),(ex[2],ex[3]),ex[4],ex[5],ex[6])
            elif f=="e": arcade(s,(ex[1],ex[2]),(ex[1],ex[3]),ex[4],ex[5],ex[6])
            else: arcade(s,(ex[1],ex[3]),(ex[1],ex[2]),ex[4],ex[5],ex[6])
        elif k.startswith("buttress_"):
            f=k[-1]; u,v,h=ex[1],ex[2],ex[3]
            if f=="n": s.box(u-0.45,u+0.45,v,v+0.75,0,h,mat="wall")
            elif f=="s": s.box(u-0.45,u+0.45,v-0.75,v,0,h,mat="wall")
            elif f=="e": s.box(u,u+0.75,v-0.45,v+0.45,0,h,mat="wall")
            else: s.box(u-0.75,u,v-0.45,v+0.45,0,h,mat="wall")
        elif k.startswith("balcony_"):
            f=k[-1]; c,plane,w,deck,top=ex[1],ex[2],ex[3],ex[4],ex[5]
            if f=="s":
                s.box(c-w/2,c+w/2,plane-1.05,plane,deck-0.16,deck,mat="trim")
                s.box(c-w/2,c+w/2,plane-1.05,plane-0.95,deck+0.75,deck+0.9,mat="trim")
                for i in range(9):
                    u=c-w/2+w*(i+0.5)/9; s.box(u-0.04,u+0.04,plane-1.03,plane-0.97,deck,deck+0.85,mat="trim")
            elif f=="e":  # ex order: plane_u, centre_v, w, deck, top
                s.box(c,c+1.05,plane-w/2,plane+w/2,deck-0.16,deck,mat="trim")
                s.box(c+0.95,c+1.05,plane-w/2,plane+w/2,deck+0.75,deck+0.9,mat="trim")
                for i in range(9):
                    v=plane-w/2+w*(i+0.5)/9; s.box(c+0.97,c+1.03,v-0.04,v+0.04,deck,deck+0.85,mat="trim")
            else:  # west: plane is u of wall, balcony projects -u; ex=(k,plane,centre_v,w,deck,top) handled by caller order below
                s.box(c-1.05,c,plane-w/2,plane+w/2,deck-0.16,deck,mat="trim")
                s.box(c-1.05,c-0.95,plane-w/2,plane+w/2,deck+0.75,deck+0.9,mat="trim")
                for i in range(9):
                    v=plane-w/2+w*(i+0.5)/9; s.box(c-1.03,c-0.97,v-0.04,v+0.04,deck,deck+0.85,mat="trim")
        elif k=="oriel_e":
            s.box(ex[1],ex[1]+0.75,ex[2]-ex[3]/2,ex[2]+ex[3]/2,ex[4],ex[5],mat="wall")
            panel(s,(ex[1]+0.75,ex[2]-ex[3]/2),(ex[1]+0.75,ex[2]+ex[3]/2),0.5,ex[3]*0.7,ex[4]+0.25,ex[5]-0.2,"rect")
            roof_range(s,(ex[1],ex[1]+0.85,ex[2]-ex[3]/2,ex[2]+ex[3]/2,ex[5],("hip",ex[5]+0.55,0.4)))
        else: raise ValueError(k)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
