#!/usr/bin/env python3
"""Adams, W. E., House (94001524), 1014 S. 1st Ave., Phoenix.
Evidence (NPS nomination Section 7 read, Photos PDF viewed): W.E. Adams House, 1-story brick sheathed stucco, steep gable wood-shingle roof, stone foundation, faces east onto S.1st Ave, small shed entry porch square posts, symmetric segmental-arch windows (boarded in photo), central door, boxed eaves/frieze, corbelled brick chimney, round-arch attic ventilators each gable head, historic rear addition. Photo 1 viewed. Documented dims OCR 15x20ft inconsistent with photo/footprint, not used for shrinkage.
Match: REJECTED nearest east candidate across S.1st Ave (house faces east, so west side); chosen NW candidate 21.9m h6.4 steep-gable height + rear-addition outline over flatter west neighbours; identity_held reassignment. GERS c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8 v1 score 18.1 dist 21.9m area 117.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=east, v=north (Phoenix grid), ranges/openings explicit metres about anchor.
Openings are flat dark strip-panels proud of modelled wall planes with pale trim backing, sub-panels <=1.1m; infilled openings pale trim panels.
Walls/roofs panelized ~1.6m. No invented chimneys/dormers/signage; sign panels blank pale where documented. Accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="94001524"; NAME='Adams, W. E., House'; GERS="c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8"
ANG=0; EAVE=3.6; TOTAL=7.55
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.46, 0.38, 0.3, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stucco"
ANCHOR=(-112.07535475,33.43754949)
FOOTPRINTS=[{'gersId':"c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8",'version':1,'outline':[[-112.0752847, 33.4375656], [-112.0753022, 33.4375653], [-112.0753028, 33.4375938], [-112.0753715, 33.4375927], [-112.0753711, 33.4375786], [-112.0754084, 33.4375781], [-112.075408, 33.4375614], [-112.0754434, 33.4375609], [-112.0754425, 33.4375196], [-112.0754016, 33.4375202], [-112.0754011, 33.4374983], [-112.0753075, 33.4374997], [-112.075308, 33.4375211], [-112.0752837, 33.4375215], [-112.0752847, 33.4375656]]}]
RANGES=[(-4, 6.1, -5.2, 4.4, 3.6, ('gable_u', 6.8)), (-7.7, -4, -2.8, 2.7, 3.2, ('gable_u', 5.4))]
OPENINGS=[(0, 'E', [0.5], 1.15, 0.2, 2.9, 'arch', ()), (0, 'E', [0.18, 0.82], 0.95, 1.0, 3.0, 'arch_trim', ()), (0, 'S', 4, 0.95, 1.0, 3.0, 'arch_trim', (1,)), (0, 'S', [0.38], 1.05, 0.2, 2.9, 'arch', ()), (0, 'N', 4, 0.95, 1.0, 3.0, 'arch', ()), (1, 'W', 2, 0.9, 1.0, 2.8, 'arch', ()), (1, 'S', 2, 0.9, 1.0, 2.8, 'arch', ()), (1, 'N', 2, 0.9, 1.0, 2.8, 'arch', ())]
EXTRAS=[('porch', 6.1, 7.3, -2.2, 1.2, 0.35, 3.1, 'E', 2, 'shed_u'), ('chimney', 0, 0, 5.6, 7.4, 0.75), ('disc_e', 6.1, -0.4, 5.2, 0.5), ('disc_w', -7.7, -0.05, 4.3, 0.45), ('band', 0, 3.3, 3.6, 'trim'), ('steps_e', 7.3, -0.5, 2.2, 0.35), ('band', 0, 0, 0.75, 'roof'), ('band', 1, 0, 0.75, 'roof'), ('box', -0.58, 0.58, -0.58, 0.58, 6.95, 7.32, 'wall'), ('box', -0.45, 0.45, -0.45, 0.45, 7.32, 7.55, 'roof'), ('box', -4.18, 6.28, -5.48, -5.18, 3.22, 3.64, 'trim'), ('box', -4.18, 6.28, 4.38, 4.68, 3.22, 3.64, 'trim'), ('box', -7.85, -3.85, -3.05, -2.78, 2.82, 3.24, 'trim'), ('box', -7.85, -3.85, 2.68, 2.95, 2.82, 3.24, 'trim'), ('box', -4.14, 6.24, -5.34, -5.18, 0.72, 0.9, 'trim'), ('box', -4.14, 6.24, 4.38, 4.54, 0.72, 0.9, 'trim'), ('box', -4.14, -3.98, -5.2, 4.4, 0.72, 0.9, 'trim'), ('box', 6.08, 6.24, -5.2, 4.4, 0.72, 0.9, 'trim'), ('box', -7.84, -3.98, -2.94, -2.78, 0.72, 0.9, 'trim'), ('box', -7.84, -3.98, 2.68, 2.84, 0.72, 0.9, 'trim'), ('box', -7.84, -7.68, -2.8, 2.7, 0.72, 0.9, 'trim'), ('box', 6.08, 6.3, -3.058, -2.798, 2.644, 2.904, 'trim'), ('box', 6.08, 6.3, -3.28, -3.02, 2.896, 3.156, 'trim'), ('box', 6.08, 6.3, -3.602, -3.342, 2.99, 3.25, 'trim'), ('box', 6.08, 6.3, -3.924, -3.664, 2.896, 3.156, 'trim'), ('box', 6.08, 6.3, -4.146, -3.886, 2.644, 2.904, 'trim'), ('box', 6.08, 6.32, -4.092, -2.852, 0.86, 1.02, 'trim'), ('box', 6.08, 6.3, 3.086, 3.346, 2.644, 2.904, 'trim'), ('box', 6.08, 6.3, 2.864, 3.124, 2.896, 3.156, 'trim'), ('box', 6.08, 6.3, 2.542, 2.802, 2.99, 3.25, 'trim'), ('box', 6.08, 6.3, 2.22, 2.48, 2.896, 3.156, 'trim'), ('box', 6.08, 6.3, 1.998, 2.258, 2.644, 2.904, 'trim'), ('box', 6.08, 6.32, 2.052, 3.292, 0.86, 1.02, 'trim'), ('box', -2.324, -2.064, -5.4, -5.18, 2.644, 2.904, 'trim'), ('box', -2.546, -2.286, -5.4, -5.18, 2.896, 3.156, 'trim'), ('box', -2.868, -2.608, -5.4, -5.18, 2.99, 3.25, 'trim'), ('box', -3.19, -2.93, -5.4, -5.18, 2.896, 3.156, 'trim'), ('box', -3.412, -3.152, -5.4, -5.18, 2.644, 2.904, 'trim'), ('box', -3.358, -2.118, -5.42, -5.18, 0.86, 1.02, 'trim'), ('box', 2.727, 2.987, -5.4, -5.18, 2.644, 2.904, 'trim'), ('box', 2.505, 2.765, -5.4, -5.18, 2.896, 3.156, 'trim'), ('box', 2.183, 2.443, -5.4, -5.18, 2.99, 3.25, 'trim'), ('box', 1.861, 2.121, -5.4, -5.18, 2.896, 3.156, 'trim'), ('box', 1.639, 1.899, -5.4, -5.18, 2.644, 2.904, 'trim'), ('box', 1.693, 2.933, -5.42, -5.18, 0.86, 1.02, 'trim'), ('box', 5.252, 5.512, -5.4, -5.18, 2.644, 2.904, 'trim'), ('box', 5.03, 5.29, -5.4, -5.18, 2.896, 3.156, 'trim'), ('box', 4.708, 4.968, -5.4, -5.18, 2.99, 3.25, 'trim'), ('box', 4.386, 4.646, -5.4, -5.18, 2.896, 3.156, 'trim'), ('box', 4.164, 4.424, -5.4, -5.18, 2.644, 2.904, 'trim'), ('box', 4.218, 5.458, -5.42, -5.18, 0.86, 1.02, 'trim'), ('box', 5.252, 5.512, 4.38, 4.6, 2.644, 2.904, 'trim'), ('box', 5.03, 5.29, 4.38, 4.6, 2.896, 3.156, 'trim'), ('box', 4.708, 4.968, 4.38, 4.6, 2.99, 3.25, 'trim'), ('box', 4.386, 4.646, 4.38, 4.6, 2.896, 3.156, 'trim'), ('box', 4.164, 4.424, 4.38, 4.6, 2.644, 2.904, 'trim'), ('box', 4.218, 5.458, 4.38, 4.62, 0.86, 1.02, 'trim'), ('box', 2.727, 2.987, 4.38, 4.6, 2.644, 2.904, 'trim'), ('box', 2.505, 2.765, 4.38, 4.6, 2.896, 3.156, 'trim'), ('box', 2.183, 2.443, 4.38, 4.6, 2.99, 3.25, 'trim'), ('box', 1.861, 2.121, 4.38, 4.6, 2.896, 3.156, 'trim'), ('box', 1.639, 1.899, 4.38, 4.6, 2.644, 2.904, 'trim'), ('box', 1.693, 2.933, 4.38, 4.62, 0.86, 1.02, 'trim'), ('box', 0.201, 0.461, 4.38, 4.6, 2.644, 2.904, 'trim'), ('box', -0.021, 0.239, 4.38, 4.6, 2.896, 3.156, 'trim'), ('box', -0.343, -0.083, 4.38, 4.6, 2.99, 3.25, 'trim'), ('box', -0.665, -0.405, 4.38, 4.6, 2.896, 3.156, 'trim'), ('box', -0.887, -0.627, 4.38, 4.6, 2.644, 2.904, 'trim'), ('box', -0.833, 0.407, 4.38, 4.62, 0.86, 1.02, 'trim'), ('box', -2.324, -2.064, 4.38, 4.6, 2.644, 2.904, 'trim'), ('box', -2.546, -2.286, 4.38, 4.6, 2.896, 3.156, 'trim'), ('box', -2.868, -2.608, 4.38, 4.6, 2.99, 3.25, 'trim'), ('box', -3.19, -2.93, 4.38, 4.6, 2.896, 3.156, 'trim'), ('box', -3.412, -3.152, 4.38, 4.6, 2.644, 2.904, 'trim'), ('box', -3.358, -2.118, 4.38, 4.62, 0.86, 1.02, 'trim'), ('box', 6.1, 6.28, -0.747, -0.053, 4.795, 4.885, 'trim'), ('box', 6.1, 6.28, -0.866, 0.066, 4.975, 5.065, 'trim'), ('box', 6.1, 6.28, -0.9, 0.1, 5.155, 5.245, 'trim'), ('box', 6.1, 6.28, -0.866, 0.066, 5.335, 5.425, 'trim'), ('box', 6.1, 6.28, -0.747, -0.053, 5.515, 5.605, 'trim'), ('box', 6.1, 6.3, 0.06, 0.3, 5.35, 5.59, 'trim'), ('box', 6.1, 6.3, -0.176, 0.064, 5.62, 5.86, 'trim'), ('box', 6.1, 6.3, -0.52, -0.28, 5.72, 5.96, 'trim'), ('box', 6.1, 6.3, -0.864, -0.624, 5.62, 5.86, 'trim'), ('box', 6.1, 6.3, -1.1, -0.86, 5.35, 5.59, 'trim'), ('box', -7.88, -7.7, -0.362, 0.262, 3.931, 4.021, 'trim'), ('box', -7.88, -7.7, -0.47, 0.37, 4.093, 4.183, 'trim'), ('box', -7.88, -7.7, -0.5, 0.4, 4.255, 4.345, 'trim'), ('box', -7.88, -7.7, -0.47, 0.37, 4.417, 4.507, 'trim'), ('box', -7.88, -7.7, -0.362, 0.262, 4.579, 4.669, 'trim'), ('box', -7.9, -7.7, 0.365, 0.605, 4.429, 4.669, 'trim'), ('box', -7.9, -7.7, 0.147, 0.387, 4.678, 4.918, 'trim'), ('box', -7.9, -7.7, -0.17, 0.07, 4.77, 5.01, 'trim'), ('box', -7.9, -7.7, -0.487, -0.247, 4.678, 4.918, 'trim'), ('box', -7.9, -7.7, -0.705, -0.465, 4.429, 4.669, 'trim'), ('box', 7.0, 7.24, -2.14, -1.9, 0.35, 2.95, 'trim'), ('box', 7.0, 7.24, 0.9, 1.14, 0.35, 2.95, 'trim'), ('box', 7.02, 7.32, -2.2, 1.2, 2.72, 3.06, 'trim')]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000e818eb76d1045cc064ed4a2602b84040479451c0d1045cc0a6aec62302b8404006d3d5c2d1045cc058f7d91203b840403be3fbe2d2045cc0f3bb9f0903b8404011644ee1d2045cc0f936589302b84040fff5c07dd3045cc01179268f02b84040d576137cd3045cc0f97e0f0302b84040bdec8d10d4045cc011c1ddfe01b840409f8ec70cd4045cc0f4ad6aa400b840403b843b61d3045cc0712b73a900b8404046a5225fd3045cc01e47bdf1ffb740402f698cd6d1045cc041c17bfdffb740402448a5d8d1045cc0ace7ffb000b84040005bb972d1045cc000e65ab400b84040e818eb76d1045cc064ed4a2602b84040",ANCHOR[0],ANCHOR[1])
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
