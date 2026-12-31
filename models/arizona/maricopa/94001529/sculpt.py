#!/usr/bin/env python3
"""Coe, H. M., House (94001529), 365 N. 4th Ave., Phoenix.
Evidence (NPS nomination Section 7 read, Photos PDF viewed): 1895 H.M. Coe House, L-shaped 1-story brick 25x35ft, hipped roof intersected by front gable over offset ell + hipped dormer, standing-seam metal roof, stone foundation, faces west, recessed entry veranda turned posts, segmental-arch 3/1+1/1 windows, off-centre entry side of ell, scalloped/diamond shingles + semi-circular multi-lite gable window, rear addition in footprint. Photo 1 viewed.
Match: nearest 6.5m score33.5 east of point consistent west-facing; identity_held assumptive (<34); note same GERS was 3rd candidate for removed Campbell 361 next door - Coe 365 is the extant match. GERS 8eba5a19-3e5c-497f-918f-8eb4c969f9b7 v2 score 33.5 dist 6.5m area 155.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=east, v=north (Phoenix grid), ranges/openings explicit metres about anchor.
Openings are flat dark strip-panels proud of modelled wall planes with pale trim backing, sub-panels <=1.1m; infilled openings pale trim panels.
Walls/roofs panelized ~1.6m. No invented chimneys/dormers/signage; sign panels blank pale where documented. Accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="94001529"; NAME='Coe, H. M., House'; GERS="8eba5a19-3e5c-497f-918f-8eb4c969f9b7"
ANG=0; EAVE=3.9; TOTAL=6.8
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.07868011,33.45372661)
FOOTPRINTS=[{'gersId':"8eba5a19-3e5c-497f-918f-8eb4c969f9b7",'version':2,'outline':[[-112.0787803, 33.4536845], [-112.0786198, 33.4536866], [-112.0786204, 33.4537171], [-112.0786117, 33.4537172], [-112.0786122, 33.4537429], [-112.0786062, 33.453743], [-112.0786068, 33.4537765], [-112.078782, 33.4537742], [-112.0787814, 33.4537396], [-112.0787803, 33.4536845]]}]
RANGES=[(-9, -3, -4.2, 5, 3.9, ('gable_u', 6.9)), (-3, 6.4, -4.2, 5, 3.9, ('hip', 6.3, 4.0))]
OPENINGS=[(0, 'W', [0.5], 1.35, 1.0, 3.4, 'arch', ()), (0, 'S', [0.5], 1.1, 0.2, 2.9, 'rect', ()), (0, 'N', 2, 1.0, 1.0, 3.2, 'arch', ()), (1, 'S', 4, 1.05, 1.0, 3.3, 'arch', (0,)), (1, 'N', 4, 1.05, 1.0, 3.3, 'arch', ()), (1, 'E', 3, 1.05, 1.0, 3.3, 'arch', ())]
EXTRAS=[('porch', -9, -3, -6.2, -4.2, 0.45, 3.2, 'S', 3, 'shed_v'), ('dormer_s', 2, -3.6, 3.8), ('disc_w', -9, 0.4, 5.0, 0.65), ('band', 0, 3.6, 3.9, 'trim'), ('band', 1, 3.6, 3.9, 'trim'), ('steps_s', -6, -6.2, 2.4, 0.45), ('box', -9.1, -8.96, -1.8, 2.6, 4.55, 4.6899999999999995, 'trim'), ('box', -9.1, -8.96, -1.8, 2.6, 5.15, 5.29, 'trim'), ('box', -9.1, -8.96, -1.8, 2.6, 5.75, 5.89, 'trim')]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a0000006c0487bc0a055cc0df196d5512ba40405b74571b08055cc014d10a6712ba40401ab3db1d08055cc06711e56613ba40404f255ef907055cc0fcd0bb6713ba4040430477fb07055cc06725523f14ba4040d2904ce207055cc0fce4284014ba404091cfd0e407055cc0bf982d5915ba4040dd60a8c30a055cc06062e24515ba40401e2224c10a055cc03773a32314ba40406c0487bc0a055cc0df196d5512ba4040",ANCHOR[0],ANCHOR[1])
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
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
