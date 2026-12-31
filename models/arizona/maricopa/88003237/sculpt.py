#!/usr/bin/env python3
"""Maricopa County Courthouse (88003237), 125 W. Washington St., Phoenix.
Evidence: 1929 Maricopa County Courthouse/Phoenix City Hall: approx 130x230ft, six-story central block seven bays, projecting four-story three-bay east/west wings linked by single-bay connectors, poured concrete with terra-cotta panels, clay tile roof, steel casement windows in tall arched bays upper floors, arched formal entrances. Photos 1-3 viewed.
Match: nearest candidate 14.3m named Historic City Hall (same combined city-county building), score 25.7; identity_held assumptive by address/name/size convergence, footprint is the documented 70x40m block
Frame: u at 0deg from east, ranges/openings explicit below in metres about footprint vertex-mean anchor.
Openings are flat dark strip-panels proud of modelled wall planes with pale trim backing, sub-panels <=1.1m.
Walls/roofs panelized ~1.6m. No invented chimneys/dormers/signage; sign panels blank pale where documented.
"""
import math, sys
from pathlib import Path
REF="88003237"; NAME='Maricopa County Courthouse'; GERS="18cde516-fb9a-4802-9bff-e4d2f22085c7"
ANG=0; EAVE=24.0; TOTAL=27.0
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.6, 0.3, 0.2, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="ashlar"
ANCHOR=(-112.07581931,33.44774965)
FOOTPRINTS=[{'gersId':"18cde516-fb9a-4802-9bff-e4d2f22085c7",'version':2,'outline':[[-112.0759649, 33.4479304], [-112.0761203, 33.4479306], [-112.0761204, 33.4478821], [-112.076132, 33.4478821], [-112.076132, 33.4477727], [-112.076158, 33.4477727], [-112.076158, 33.4477448], [-112.0761581, 33.4477094], [-112.076132, 33.4477094], [-112.0761321, 33.4476056], [-112.0761178, 33.4476056], [-112.0761178, 33.4475613], [-112.076118, 33.4474857], [-112.0759644, 33.4474855], [-112.0759633, 33.4475613], [-112.0759633, 33.4476395], [-112.0758561, 33.4476392], [-112.075755, 33.4476392], [-112.0756494, 33.4476392], [-112.0755443, 33.4476391], [-112.0755443, 33.4475619], [-112.0753909, 33.4475619], [-112.0753909, 33.4476114], [-112.0753791, 33.4476114], [-112.075379, 33.447749], [-112.075379, 33.4478875], [-112.075391, 33.4478875], [-112.075391, 33.4479328], [-112.0755483, 33.4479329], [-112.0755484, 33.4478853], [-112.0757039, 33.4478853], [-112.0757039, 33.4478971], [-112.0757575, 33.4478971], [-112.0758101, 33.4478971], [-112.0758101, 33.4478865], [-112.075965, 33.4478866], [-112.0759649, 33.4479304]]}]
RANGES=[(-28.5, -13.5, -18.0, 15.0, 16.5, ('flat',)), (-13.5, 25.5, -12.0, 15.0, 24.0, ('flat',)), (25.5, 40.5, -18.0, 15.0, 16.5, ('flat',))]
OPENINGS=[(1, 'S', 7, 1.4, 1.1, 3.7, 'rect', (3,)), (1, 'S', 7, 2.3, 5.0, 13.9, 'arch', ()), (1, 'S', 7, 1.7, 15.3, 18.3, 'arch', ()), (1, 'S', 7, 1.5, 19.6, 22.5, 'rect', ()), (1, 'N', 7, 1.4, 1.1, 3.7, 'rect', (3,)), (1, 'N', 7, 2.3, 5.0, 13.9, 'arch', ()), (1, 'N', 7, 1.7, 15.3, 18.3, 'arch', ()), (1, 'N', 7, 1.5, 19.6, 22.5, 'rect', ()), (0, 'S', 3, 1.3, 1.1, 3.7, 'rect', ()), (0, 'S', 3, 1.7, 5.0, 13.9, 'arch', ()), (0, 'S', 3, 1.2, 14.5, 15.8, 'rect', ()), (2, 'S', 3, 1.3, 1.1, 3.7, 'rect', ()), (2, 'S', 3, 1.7, 5.0, 13.9, 'arch', ()), (2, 'S', 3, 1.2, 14.5, 15.8, 'rect', ()), (0, 'N', 3, 1.3, 1.1, 3.7, 'rect', ()), (0, 'N', 3, 1.7, 5.0, 13.9, 'arch', ()), (0, 'N', 3, 1.2, 14.5, 15.8, 'rect', ()), (2, 'N', 3, 1.3, 1.1, 3.7, 'rect', ()), (2, 'N', 3, 1.7, 5.0, 13.9, 'arch', ()), (2, 'N', 3, 1.2, 14.5, 15.8, 'rect', ()), (0, 'W', 8, 1.3, 1.1, 3.7, 'rect', ()), (0, 'W', 8, 1.6, 5.0, 13.9, 'arch', ()), (2, 'E', 8, 1.3, 1.1, 3.7, 'rect', ()), (2, 'E', 8, 1.6, 5.0, 13.9, 'arch', ())]
EXTRAS=[('band', 1, 4.35, 4.8, 'trim'), ('band', 1, 14.35, 14.8, 'trim'), ('band', 1, 23.25, 23.7, 'trim'), ('band', 0, 4.35, 4.8, 'trim'), ('band', 2, 4.35, 4.8, 'trim'), ('band', 0, 14.05, 14.45, 'trim'), ('band', 2, 14.05, 14.45, 'trim'), ('steps_s', 6.0, -12.0, 5.2, 0.5), ('steps_n', 6.0, 15.0, 5.2, 0.5)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000250000003649e29bdc045cc02d7189c855b94040f3c3ad27df045cc057f036ca55b94040bd231928df045cc05efb5d3354b94040768bc058df045cc05efb5d3354b94040768bc058df045cc05445a79d50b940400bd5cdc5df045cc05445a79d50b940400bd5cdc5df045cc01f7a9cb34fb94040d53439c6df045cc04f8ea78a4eb94040768bc058df045cc04f8ea78a4eb9404040eb2b59df045cc0d4c0ea234bb940402f69311ddf045cc0d4c0ea234bb940402f69311ddf045cc0453a4db049b94040c328081edf045cc0be761f3647b94040426ac999dc045cc094f7713447b940408f4c2c95dc045cc0453a4db049b940408f4c2c95dc045cc0eb724a404cb94040ef2c8bd3da045cc02c34c63d4cb940408be07f2bd9045cc02c34c63d4cb9404092bd9470d7045cc02c34c63d4cb940408d79c2b7d5045cc09874ef3c4cb940408d79c2b7d5045cc0c2b755b549b94040a07a5a34d3045cc0c2b755b549b94040a07a5a34d3045cc08c2892544bb940405353dc02d3045cc08c2892544bb9404088f37002d3045cc08ae8d7d64fb9404088f37002d3045cc0c364aa6054b940406adac534d3045cc0c364aa6054b940406adac534d3045cc02167abdc55b940402d7189c8d5045cc0b62682dd55b94040f8d0f4c8d5045cc0f9ed354e54b940407fab2b55d8045cc0f9ed354e54b940407fab2b55d8045cc0933c32b154b940404f3bfc35d9045cc0933c32b154b94040370d9b12da045cc0933c32b154b94040370d9b12da045cc0f3e8465854b9404000a94d9cdc045cc087a81d5954b940403649e29bdc045cc02d7189c855b94040",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def nrm(pts):
    a=[T(p[0],p[1])+[p[2]] for p in pts]  # x,y,h plan
    u=[a[1][i]-a[0][i] for i in range(3)]; v=[a[2][i]-a[0][i] for i in range(3)]
    c=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
    L=math.sqrt(sum(x*x for x in c)) or 1; c=[x/L for x in c]
    return [c[0],c[2],-c[1]]
def quad(s,mat,pts):
    # pts uvh, panelized grid <=1.6m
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
    u0,u1,v0,v1,e,roof=r; kind=roof[0]; ov=0.32
    if kind=="flat":
        n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            a=u0+0.35+(u1-u0-0.7)*i/n; b=u0+0.35+(u1-u0-0.7)*(i+1)/n
            p=[(a,v0+0.35,e-0.45),(b,v0+0.35,e-0.45),(b,v1-0.35,e-0.45),(a,v1-0.35,e-0.45)]
            s.B.g.quad("trim",*[P(T(q[0],q[1]),q[2]) for q in p],u=1,v=1,normal=nrm(p))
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
    d=(b[0]-a[0],b[1]-a[1]); L=math.hypot(*d) or 1; dirv=(d[0]/L,d[1]/L); o=(dirv[1],-dirv[0])
    cx=a[0]+d[0]*t; cy=a[1]+d[1]*t
    def pt(along,h,off): return (cx+dirv[0]*along+o[0]*off,cy+dirv[1]*along+o[1]*off,h)
    def one_quad(wid,hh0,hh1,off,mat):
        p=[pt(-wid/2,hh0,off),pt(wid/2,hh0,off),pt(wid/2,hh1,off),pt(-wid/2,hh1,off)]
        s.B.g.quad(mat,*[P(T(q[0],q[1]),q[2]) for q in p],u=1,v=1,normal=nrm(p))
    def fan(wid,spring,off,mat):
        r=wid/2; cen=pt(0,spring,off); pts=[]
        for i in range(9):
            ang=math.pi*i/8; pts.append(pt(r*math.cos(ang),spring+r*math.sin(ang),off))
        for i in range(8):
            p=[cen,pts[i],pts[i+1]]
            s.B.g.triangle(mat,*[P(T(q[0],q[1]),q[2]) for q in p],normal=nrm(p))
    if kind=="disc":
        for wid,off,mat in [(w+0.18,0.055,"trim"),(w,0.09,"accent")]:
            r=wid/2; hc=(h0+h1)/2; cen=pt(0,hc,off)
            pts=[pt(r*math.cos(2*math.pi*i/14),hc+r*math.sin(2*math.pi*i/14),off) for i in range(14)]
            for i in range(14):
                p=[cen,pts[i],pts[(i+1)%14]]
                s.B.g.triangle(mat,*[P(T(q[0],q[1]),q[2]) for q in p],normal=nrm(p))
    elif kind=="arch":
        spring=h1-w/2
        one_quad(w+0.18,h0-0.07,spring,0.055,"trim"); fan(w+0.18,spring,0.055,"trim")
        one_quad(w,h0,spring,0.09,"accent"); fan(w,spring,0.09,"accent")
    else:
        one_quad(w+0.18,h0-0.07,h1+0.07,0.055,"trim")
        one_quad(w,h0,h1,0.09,"accent")
    if kind=="arch":
        for along in (-w/6,w/6):
            p=[pt(along-0.035,h0,0.11),pt(along+0.035,h0,0.11),pt(along+0.035,spring,0.11),pt(along-0.035,spring,0.11)]
            s.B.g.quad("trim",*[P(T(q[0],q[1]),q[2]) for q in p],u=1,v=1,normal=nrm(p))
        for frac in (0.34,0.67):
            hm=h0+(spring-h0)*frac
            p=[pt(-w/2,hm-0.035,0.11),pt(w/2,hm-0.035,0.11),pt(w/2,hm+0.035,0.11),pt(-w/2,hm+0.035,0.11)]
            s.B.g.quad("trim",*[P(T(q[0],q[1]),q[2]) for q in p],u=1,v=1,normal=nrm(p))
    if kind in ("rect","door"):
        for along in ([0.0] if w<=1.05 else [-w/4,w/4]):
            p=[pt(along-0.035,h0,0.11),pt(along+0.035,h0,0.11),pt(along+0.035,h1,0.11),pt(along-0.035,h1,0.11)]
            s.B.g.quad("trim",*[P(T(q[0],q[1]),q[2]) for q in p],u=1,v=1,normal=nrm(p))
        hm=(h0+h1)/2
        p=[pt(-w/2,hm-0.035,0.11),pt(w/2,hm-0.035,0.11),pt(w/2,hm+0.035,0.11),pt(-w/2,hm+0.035,0.11)]
        s.B.g.quad("trim",*[P(T(q[0],q[1]),q[2]) for q in p],u=1,v=1,normal=nrm(p))
def openings(s):
    for ri,face,ts,w,h0,h1,kind,skip in OPENINGS:
        a,b=face_seg(RANGES[ri],face)
        if isinstance(ts,int):
            ts=[(i+0.5)/ts for i in range(ts) if i not in skip]
        for t in ts: panel(s,a,b,t,w,h0,h1,kind)
def band(s,r,h0,h1,mat):
    for face in "SNWE":
        a,b=face_seg(r,face); wall_seg(s,a,b,h0,h1,mat,off=0.07)
def porch(s,u0,u1,v0,v1,deck,top,edge,ncols,roofkind):
    s.box(u0,u1,v0,v1,0,deck,mat="trim")
    # open colonnade: columns on outer edge + side returns, roof slab/gable/hip, beam; no walls
    if edge=="S": pts=[(u0+(u1-u0)*i/(ncols-1),v0+0.18) for i in range(ncols)]; beam=(u0,u1,v0,v0+0.3)
    elif edge=="N": pts=[(u0+(u1-u0)*i/(ncols-1),v1-0.18) for i in range(ncols)]; beam=(u0,u1,v1-0.3,v1)
    elif edge=="E": pts=[(u1-0.18,v0+(v1-v0)*i/(ncols-1)) for i in range(ncols)]; beam=(u1-0.3,u1,v0,v1)
    else: pts=[(u0+0.18,v0+(v1-v0)*i/(ncols-1)) for i in range(ncols)]; beam=(u0,u0+0.3,v0,v1)
    for u,v in pts: s.column(u,v,deck,top-0.18,0.13,mat="trim")
    s.box(beam[0],beam[1],beam[2],beam[3],top-0.38,top-0.14,mat="trim")
    if roofkind=="flat": s.box(u0-0.25,u1+0.25,v0-0.25,v1+0.25,top-0.14,top+0.08,mat="roof")
    elif roofkind=="shed": roof_range(s,(u0,u1,v0,v1,top,("shed_v",top-0.35,top+0.25)))
    elif roofkind=="hip": roof_range(s,(u0,u1,v0,v1,top-0.15,("hip",top+0.75,1.2)))
    else: roof_range(s,(u0,u1,v0,v1,top-0.15,("gable_u",top+0.8)))
def arcade(s,a,b,n,spring,top,depth_out=0.0):
    # open arcade on plane a->b: piers, spandrel band, arch voussoir boxes; openings stay open
    d=(b[0]-a[0],b[1]-a[1]); L=math.hypot(*d); dirv=(d[0]/L,d[1]/L); o=(dirv[1],-dirv[0])
    wall_seg(s,a,b,spring+0.55,top,"wall",off=0.02)
    for i in range(n+1):
        t=i/n; cx=a[0]+d[0]*t; cy=a[1]+d[1]*t
        s.box(cx-0.28,cx+0.28,cy-0.28,cy+0.28,0,spring+0.55,mat="wall")
    for i in range(n):
        cx=a[0]+d[0]*(i+0.5)/n; cy=a[1]+d[1]*(i+0.5)/n; r=L/n/2-0.28
        for k in range(7):
            ang=math.pi*(k+0.5)/7; px=cx+dirv[0]*r*math.cos(ang)+o[0]*0.05; py=cy+dirv[1]*r*math.cos(ang)+o[1]*0.05
            s.box(px-0.16,px+0.16,py-0.16,py+0.16,spring+r*math.sin(ang)-0.16,spring+r*math.sin(ang)+0.16,mat="trim")
def refinement(s):
    for ex in EXTRAS:
        k=ex[0]
        if k=="band": band(s,RANGES[ex[1]],ex[2],ex[3],ex[4])
        elif k=="box": s.box(ex[1],ex[2],ex[3],ex[4],ex[5],ex[6],mat=ex[7])
        elif k=="cyl": s.cyl(ex[1],ex[2],ex[3],ex[4],ex[5],mat=ex[6],seg=ex[7])
        elif k=="cone": s.cone(ex[1],ex[2],ex[3],ex[4],ex[5],mat=ex[6],seg=ex[7])
        elif k=="chimney": s.chimney(ex[1],ex[2],ex[3],ex[4],ex[5],mat="wall")
        elif k=="porch": porch(s,*ex[1:])
        elif k=="sign_s": wall_seg(s,(ex[1]+ex[4]/2,ex[2]),(ex[1]-ex[4]/2,ex[2]),ex[3]-ex[5]/2,ex[3]+ex[5]/2,"trim",off=0.10)
        elif k=="sign_e": wall_seg(s,(ex[1],ex[2]-ex[4]/2),(ex[1],ex[2]+ex[4]/2),ex[3]-ex[5]/2,ex[3]+ex[5]/2,"trim",off=0.10)
        elif k=="sign_w": wall_seg(s,(ex[1],ex[2]+ex[4]/2),(ex[1],ex[2]-ex[4]/2),ex[3]-ex[5]/2,ex[3]+ex[5]/2,"trim",off=0.10)
        elif k=="steps_s":
            for i in range(3): s.box(ex[1]-ex[3]/2,ex[1]+ex[3]/2,ex[2]-0.95+i*0.32,ex[2]-0.63+i*0.32,0,ex[4]*(i+1)/3,mat="trim")
        elif k=="steps_n":
            for i in range(3): s.box(ex[1]-ex[3]/2,ex[1]+ex[3]/2,ex[2]+0.63-i*0.32,ex[2]+0.95-i*0.32,0,ex[4]*(i+1)/3,mat="trim")
        elif k=="steps_e":
            for i in range(3): s.box(ex[1]+0.63-i*0.32,ex[1]+0.95-i*0.32,ex[2]-ex[3]/2,ex[2]+ex[3]/2,0,ex[4]*(i+1)/3,mat="trim")
        elif k=="steps_w":
            for i in range(3): s.box(ex[1]-0.95+i*0.32,ex[1]-0.63+i*0.32,ex[2]-ex[3]/2,ex[2]+ex[3]/2,0,ex[4]*(i+1)/3,mat="trim")
        elif k=="disc_s": panel(s,(ex[1]-1,ex[2]),(ex[1]+1,ex[2]),0.5,ex[4]*2,ex[3]-ex[4],ex[3]+ex[4],"disc")
        elif k=="disc_e": panel(s,(ex[1],ex[2]-1),(ex[1],ex[2]+1),0.5,ex[4]*2,ex[3]-ex[4],ex[3]+ex[4],"disc")
        elif k=="win_at":
            u,v,face,w,h0,h1,kind=ex[1],ex[2],ex[3],ex[4],ex[5],ex[6],ex[7]
            seg={"S":((u-1,v),(u+1,v)),"N":((u+1,v),(u-1,v)),"E":((u,v-1),(u,v+1)),"W":((u,v+1),(u,v-1))}[face]
            panel(s,seg[0],seg[1],0.5,w,h0,h1,kind)
        elif k=="balcony_s":
            s.box(ex[1]-ex[3]/2,ex[1]+ex[3]/2,ex[2]-1.05,ex[2],ex[4]-0.16,ex[4],mat="trim")
            s.box(ex[1]-ex[3]/2,ex[1]+ex[3]/2,ex[2]-1.05,ex[2]-0.95,ex[4],ex[4]+0.85,mat="trim")
            for i in range(9):
                u=ex[1]-ex[3]/2+ex[3]*(i+0.5)/9; s.box(u-0.04,u+0.04,ex[2]-1.03,ex[2]-0.97,ex[4],ex[4]+0.85,mat="trim")
        elif k=="loggia_n":
            for i in range(ex[5]):
                u=ex[1]-ex[4]/2+ex[4]*i/(ex[5]-1); s.column(u,ex[2]-0.2,ex[3],ex[3]+2.5,0.14,mat="trim")
            s.box(ex[1]-ex[4]/2-0.3,ex[1]+ex[4]/2+0.3,ex[2]-0.45,ex[2]+0.05,ex[3]+2.5,ex[3]+2.78,mat="roof")
        elif k=="sleeping_porch_n":
            # open upper porch: deck, columns, rail on front plane, roof is main gable above
            s.box(ex[1]-3.4,ex[1]+3.4,ex[2],ex[2]+1.9,ex[3]-0.16,ex[3],mat="trim")
            for i in range(5):
                u=ex[1]-3.2+1.6*i; s.column(u,ex[2]+1.72,ex[3],ex[5],0.12,mat="trim")
            s.box(ex[1]-3.4,ex[1]+3.4,ex[2]+1.78,ex[2]+1.9,ex[3]+0.8,ex[3]+0.92,mat="trim")
            panel(s,(ex[1]-3.4,ex[2]),(ex[1]+3.4,ex[2]),0.3,0.95,ex[3]+0.15,ex[5]-0.25,"rect")
            panel(s,(ex[1]-3.4,ex[2]),(ex[1]+3.4,ex[2]),0.7,0.95,ex[3]+0.15,ex[5]-0.25,"rect")
        elif k=="dormer_s": s.dormer(ex[1],ex[2],"S",ex[3],w=1.05,h=1.35,depth=1.5)
        elif k=="dormer_e": s.dormer(ex[1],ex[2],"E",ex[3],w=1.05,h=1.3,depth=1.6)
        elif k=="dormer_w": s.dormer(ex[1],ex[2],"W",ex[3],w=1.05,h=1.3,depth=1.6)
        elif k=="bay_w":
            s.box(ex[1]-0.85,ex[1],ex[2]-1.5,ex[2]+1.5,0,ex[4],mat="wall")
            roof_range(s,(ex[1]-0.85,ex[1]+0.1,ex[2]-1.5,ex[2]+1.5,ex[4],("hip",ex[4]+0.65,0.45)))
            panel(s,(ex[1]-0.85,ex[2]+1.5),(ex[1]-0.85,ex[2]-1.5),0.5,0.95,1.0,2.7,"rect")
        elif k=="vigas_s":
            for i in range(ex[5]):
                u=ex[1]+(ex[2]-ex[1])*(i+0.5)/ex[5]
                s.box(u-0.11,u+0.11,ex[3]-0.75,ex[3]+0.25,ex[4]-0.11,ex[4]+0.11,mat="roof")
        elif k=="buttress": s.box(ex[1]-0.55,ex[1]+0.55,ex[2]-0.85,ex[2]+0.1,0,ex[3],mat="wall")
        elif k=="step_parapet":
            s.box(ex[1]-0.7,ex[1]+0.7,ex[2]-0.7,ex[2]+0.7,4.9,5.55,mat="wall")
            s.box(ex[1]-0.45,ex[1]+0.45,ex[2]-0.45,ex[2]+0.45,5.55,5.95,mat="wall")
        elif k=="arcade_e":
            # porch depth ex[1]..ex[2], along v ex[3]..ex[4], n arches, top ex[6]
            s.box(ex[1],ex[2],ex[3],ex[4],0,0.28,mat="trim")
            s.box(ex[1],ex[2],ex[3],ex[4],ex[6]-0.18,ex[6],mat="roof")
            arcade(s,(ex[2],ex[3]),(ex[2],ex[4]),ex[5],ex[6]-1.35,ex[6]-0.18)
            arcade(s,(ex[2],ex[4]),(ex[1],ex[4]),1,ex[6]-1.35,ex[6]-0.18)
            arcade(s,(ex[1],ex[3]),(ex[2],ex[3]),1,ex[6]-1.35,ex[6]-0.18)
        elif k=="arcade_s":
            s.box(ex[1],ex[2],ex[4],ex[3],0,0.28,mat="trim")
            s.box(ex[1],ex[2],ex[4],ex[3],ex[6]+0.75,ex[6]+0.95,mat="roof")
            arcade(s,(ex[2],ex[4]),(ex[1],ex[4]),ex[5],ex[6]-0.55,ex[6]+0.75)
        elif k=="mission_gable_e":
            for i,w in enumerate([3.6,2.6,1.6]):
                s.box(ex[1]-0.22,ex[1]+0.22,ex[2]-w/2,ex[2]+w/2,ex[3]+i*0.5,ex[3]+(i+1)*0.5,mat="wall")
        elif k=="pediment_s":
            tri(s,"wall",(ex[1]-2.6,ex[2],ex[3]),(ex[1]+2.6,ex[2],ex[3]),(ex[1],ex[2],ex[4]))
            wall_seg(s,(ex[1]+1.5,ex[2]),(ex[1]-1.5,ex[2]),ex[3]+0.18,ex[3]+0.72,"trim",off=0.09)
        elif k=="rail_n":
            s.box(ex[1],ex[2],ex[3],ex[3]+0.1,ex[4]+0.8,ex[4]+0.92,mat="trim")
            for i in range(13):
                u=ex[1]+(ex[2]-ex[1])*(i+0.5)/13; s.box(u-0.04,u+0.04,ex[3],ex[3]+0.08,ex[4],ex[4]+0.85,mat="trim")
        else: raise ValueError(k)
def stage6_features(s):
    # Documented identity: raised piers with console brackets between bays (centre+wings, S+N),
    # piers projecting above centre roofline, terra-cotta coping blocks on flat wing parapets,
    # low clay-tile hip inset behind centre parapet, arched formal portals S+N with bronze grille.
    centre_div=[-13.5+39.0*k/7 for k in range(1,7)]
    wing_div=[-23.5,-18.5,30.5,35.5]
    for u in centre_div:
        for v0,v1 in [(-12.30,-12.0),(15.0,15.30)]:
            s.box(u-0.30,u+0.30,v0,v1,4.8,23.25,mat="trim")
            s.box(u-0.45,u+0.45,v0-0.12 if v0<0 else v0,v1 if v0<0 else v1+0.12,13.55,14.35,mat="roof")  # console bracket
            s.box(u-0.34,u+0.34,v0,v1,23.7,25.05,mat="trim")  # pier above roofline, console motif
            s.box(u-0.48,u+0.48,v0-0.10 if v0<0 else v0,v1 if v0<0 else v1+0.10,24.75,25.05,mat="roof")
    for u in wing_div:
        for v0,v1 in [(-18.30,-18.0),(15.0,15.30)]:
            s.box(u-0.28,u+0.28,v0,v1,4.8,15.9,mat="trim")
            s.box(u-0.44,u+0.44,v0-0.12 if v0<0 else v0,v1 if v0<0 else v1+0.12,13.55,14.05,mat="roof")
    # stepped cornice/parapet caps proud of every range
    for (u0,u1,v0,v1,top) in [(-13.5,25.5,-12.0,15.0,24.0),(-28.5,-13.5,-18.0,15.0,16.5),(25.5,40.5,-18.0,15.0,16.5)]:
        s.box(u0-0.35,u1+0.35,v0-0.35,v0+0.05,top-0.45,top+0.05,mat="trim")
        s.box(u0-0.35,u1+0.35,v1-0.05,v1+0.35,top-0.45,top+0.05,mat="trim")
        s.box(u0-0.35,u0+0.05,v0,v1,top-0.45,top+0.05,mat="trim")
        s.box(u1-0.05,u1+0.35,v0,v1,top-0.45,top+0.05,mat="trim")
    # wing flat roofs inset (pale, not red caps) + terra-cotta coping blocks at regular intervals
    for (u0,u1) in [(-28.5,-13.5),(25.5,40.5)]:
        s.box(u0+1.1,u1-1.1,-16.9,13.9,16.5,16.68,mat="trim")
        u=u0+1.4
        while u<u1-0.6:
            s.box(u-0.26,u+0.26,-18.32,-17.92,16.55,17.02,mat="roof")
            s.box(u-0.26,u+0.26,14.92,15.32,16.55,17.02,mat="roof")
            u+=2.5
        v=-16.0
        while v<14.0:
            for uu in (u0, u1):
                s.box(uu-0.20,uu+0.20,v-0.26,v+0.26,16.55,17.02,mat="roof")
            v+=2.75
    # centre low hipped clay-tile roof inset behind parapet (documented), ridge along u
    quad(s,"roof",[(-11.0,-9.5,24.0),(23.0,-9.5,24.0),(12.0,1.5,26.3),(0.0,1.5,26.3)])
    quad(s,"roof",[(23.0,12.5,24.0),(-11.0,12.5,24.0),(0.0,1.5,26.3),(12.0,1.5,26.3)])
    tri(s,"roof",(23.0,-9.5,24.0),(23.0,12.5,24.0),(12.0,1.5,26.3))
    tri(s,"roof",(-11.0,12.5,24.0),(-11.0,-9.5,24.0),(0.0,1.5,26.3))
    # formal arched portals, both fronts: tall arch, flanking piers, entablature, grille bars
    panel(s,(5.0,-12.0),(7.0,-12.0),0.5,3.4,0.1,5.6,"arch")
    panel(s,(7.0,15.0),(5.0,15.0),0.5,3.4,0.1,5.6,"arch")
    for (v0,v1) in [(-12.70,-12.0),(15.0,15.70)]:
        s.box(3.55,4.25,v0,v1,0,5.9,mat="trim"); s.box(7.75,8.45,v0,v1,0,5.9,mat="trim")
        s.box(3.35,8.65,v0-0.08 if v0<0 else v0,v1 if v0<0 else v1+0.08,5.55,6.05,mat="trim")
        s.box(3.35,8.65,v0-0.08 if v0<0 else v0,v1 if v0<0 else v1+0.08,6.05,6.28,mat="roof")
        for u in (5.15,6.0,6.85):
            s.box(u-0.05,u+0.05,v0+0.55 if v0<0 else v0,v1-0.55 if v0>0 else v1,0.15,4.6,mat="trim")

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); stage6_features(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/form and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
