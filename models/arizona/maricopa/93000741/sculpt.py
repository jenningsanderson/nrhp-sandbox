#!/usr/bin/env python3
"""Whittier, John G., School (93000741), 2004 N. 16th St., Phoenix.
Evidence: John G. Whittier School: symmetrical two-story brick, rectangular 150x60ft, hip roof rolled asphalt with gabled ventilator dormers, central frontispiece rusticated cast stone, arched entry, second-story colonnade band of five windows, tapestry brick diamond pattern, cast-stone cornice/bust tabernacles (blank trim panels). Photos 1-3 viewed.
Match: score 110.3 point-in/name Whittier School but 5073m2 merged campus; identity_held merged, model shrunk to documented 45.7x18.3m block in east leg toward NRHP point
Frame: u at 0deg from east, ranges/openings explicit below in metres about footprint vertex-mean anchor.
Openings are flat dark strip-panels proud of modelled wall planes with pale trim backing, sub-panels <=1.1m.
Walls/roofs panelized ~1.6m. No invented chimneys/dormers/signage; sign panels blank pale where documented.
"""
import math, sys
from pathlib import Path
REF="93000741"; NAME='Whittier, John G., School'; GERS="acbe2289-f649-4877-9e68-531d06aef809"
ANG=0; EAVE=8.4; TOTAL=11.0
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.46, 0.43, 0.4, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.04862269,33.46987461)
FOOTPRINTS=[{'gersId':"acbe2289-f649-4877-9e68-531d06aef809",'version':2,'outline':[[-112.0489676, 33.4697593], [-112.049124, 33.4697589], [-112.0491233, 33.4695926], [-112.0489679, 33.469593], [-112.0489678, 33.4695582], [-112.0488044, 33.4695587], [-112.0487859, 33.4695588], [-112.048786, 33.4695823], [-112.0486965, 33.4695825], [-112.0486964, 33.4695588], [-112.0484749, 33.4695595], [-112.0484752, 33.4696131], [-112.0482754, 33.4696137], [-112.0482754, 33.4696093], [-112.0482036, 33.4696095], [-112.0481077, 33.4696098], [-112.0481079, 33.4696391], [-112.0480302, 33.4696393], [-112.048031, 33.4698306], [-112.0480149, 33.4698307], [-112.0480154, 33.4699566], [-112.0480154, 33.4699718], [-112.0480279, 33.4699718], [-112.0480286, 33.4701344], [-112.0480287, 33.4701577], [-112.04811, 33.4701574], [-112.0481102, 33.4701936], [-112.0488688, 33.4701915], [-112.0488689, 33.4702318], [-112.0488912, 33.4702318], [-112.0488915, 33.4702984], [-112.0490454, 33.470298], [-112.0490454, 33.4702915], [-112.0491249, 33.4702912], [-112.0491248, 33.4702527], [-112.0493605, 33.470252], [-112.0493603, 33.4701875], [-112.0493596, 33.4700275], [-112.0491556, 33.4700281], [-112.0488712, 33.4700289], [-112.0488712, 33.4700501], [-112.0487792, 33.4700504], [-112.0487695, 33.4700504], [-112.0482557, 33.4700519], [-112.0482546, 33.4697966], [-112.0482916, 33.4697965], [-112.0482915, 33.4697603], [-112.0482631, 33.4697604], [-112.0482631, 33.4697442], [-112.0485097, 33.4697435], [-112.0485098, 33.4697788], [-112.0487329, 33.4697781], [-112.0487326, 33.4697273], [-112.0487753, 33.4697271], [-112.0487756, 33.4697805], [-112.0488849, 33.4697802], [-112.0489676, 33.4697799], [-112.0489676, 33.4697593]]}]
RANGES=[(36.5, 54.8, -14.0, 31.7, 8.4, ('hip', 11.0, 6.0))]
OPENINGS=[(0, 'E', 13, 0.95, 1.4, 3.8, 'rect', (6,)), (0, 'E', [0.5], 1.1, 0.15, 3.9, 'arch', ()), (0, 'E', 13, 0.95, 5.0, 7.6, 'rect', ()), (0, 'W', 13, 0.95, 1.4, 3.8, 'rect', ()), (0, 'W', 13, 0.95, 5.0, 7.6, 'rect', ()), (0, 'S', 5, 0.95, 1.4, 3.8, 'rect', ()), (0, 'S', 5, 0.95, 5.0, 7.6, 'rect', ()), (0, 'N', 5, 0.95, 1.4, 3.8, 'rect', ()), (0, 'N', 5, 0.95, 5.0, 7.6, 'rect', ())]
EXTRAS=[('band', 0, 4.45, 4.8, 'trim'), ('band', 0, 8.0, 8.4, 'trim'), ('box', 54.8, 55.65, 5.1, 12.6, 0, 9.25, 'wall'), ('box', 54.8, 55.75, 4.9, 12.8, 8.95, 9.4, 'trim'), ('win_at', 55.68, 8.85, 'E', 1.25, 0.15, 3.9, 'arch'), ('steps_e', 55.65, 8.85, 3.2, 0.45), ('dormer_e', 54.0, 0.0, 8.7), ('dormer_e', 54.0, 17.7, 8.7), ('dormer_w', 37.3, 0.0, 8.7), ('dormer_w', 37.3, 17.7, 8.7), ('box', 54.8, 55.72, 3.7, 4.7, 5.6, 7.9, 'trim'), ('box', 54.8, 55.72, 13.0, 14.0, 5.6, 7.9, 'trim'), ('win_at', 55.68, 6.3, 'E', 0.82, 5.0, 7.6, 'rect'), ('win_at', 55.68, 7.55, 'E', 0.82, 5.0, 7.6, 'rect'), ('win_at', 55.68, 8.85, 'E', 0.82, 5.0, 7.6, 'rect'), ('win_at', 55.68, 10.15, 'E', 0.82, 5.0, 7.6, 'rect'), ('win_at', 55.68, 11.4, 'E', 0.82, 5.0, 7.6, 'rect'), ('box', 55.55, 55.78, 5.54, 5.76, 4.85, 7.75, 'trim'), ('box', 55.55, 55.78, 6.81, 7.03, 4.85, 7.75, 'trim'), ('box', 55.55, 55.78, 8.09, 8.31, 4.85, 7.75, 'trim'), ('box', 55.55, 55.78, 9.39, 9.61, 4.85, 7.75, 'trim'), ('box', 55.55, 55.78, 10.67, 10.89, 4.85, 7.75, 'trim'), ('box', 55.55, 55.78, 11.94, 12.16, 4.85, 7.75, 'trim'), ('box', 55.58, 55.72, 5.1, 12.6, 1.1, 1.2400000000000002, 'trim'), ('box', 55.58, 55.72, 5.1, 12.6, 2.1, 2.24, 'trim'), ('box', 55.58, 55.72, 5.1, 12.6, 3.1, 3.24, 'trim'), ('box', 55.58, 55.72, 5.1, 12.6, 4.1, 4.239999999999999, 'trim'), ('disc_e', 54.8, -11, 4.62, 0.34), ('disc_e', 54.8, -7, 4.62, 0.34), ('disc_e', 54.8, -3, 4.62, 0.34), ('disc_e', 54.8, 1, 4.62, 0.34), ('disc_e', 54.8, 16.7, 4.62, 0.34), ('disc_e', 54.8, 20.7, 4.62, 0.34), ('disc_e', 54.8, 24.7, 4.62, 0.34), ('disc_e', 54.8, 28.7, 4.62, 0.34)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000003a0000001224004922035cc0f53e9f1221bc4040b85cfdd824035cc0a240440f21bc40402fbe0dd624035cc0c8b83d9c1bbc40407143424a22035cc01cb7989f1bbc4040a7e3d64922035cc0c948ac7b1abc4040a8797d9c1f035cc0b106de7f1abc40406140e54e1f035cc046c6b4801abc40402ca0504f1f035cc0e6a3d6451bbc404080bbecd71d035cc0102384471bbc4040b55b81d71d035cc046c6b4801abc4040528b77361a035cc0580394861abc4040b1aab9371a035cc0f72235481cbc4040e20cb4f116035cc074a03d4d1cbc4040e20cb4f116035cc0e0b254281cbc40402a638dc415035cc00932022a1cbc4040e48b513214035cc0c870862c1cbc4040794b283314035cc021b64f221dbc40401a8e42ed12035cc04a35fd231dbc40406d8c9df012035cc07dd4ba6823bc4040204e16ad12035cc01294916923bc4040142d2faf12035cc00ac5b18927bc4040142d2faf12035cc06985330928bc4040eaf29ce312035cc06985330928bc404073918ce612035cc0bf5c305d2dbc40403ef1f7e612035cc036bba4202ebc40401327f73b14035cc0777c201e2ebc4040a8e6cd3c14035cc0ee64cb4d2fbc4040dd729aaa20035cc0b8ad2d3c2fbc4040a8d205ab20035cc005453d8e30bc4040fb438e0821035cc005453d8e30bc40405a63d00921035cc039aeebbc32bc40403b41518f23035cc0e6af90b932bc40403b41518f23035cc01c0b0a8332bc4040d5bac3dc24035cc05dcc858032bc40400b5b58dc24035cc088ad8f3d31bc4040b64df1b828035cc07670b03731bc4040218e1ab828035cc077be9f1a2fbc404098ef2ab528035cc03e5c72dc29bc4040949a875d25035cc0bbd97ae129bc4040d76dabb420035cc062d630e829bc4040d76dabb420035cc0a37d079a2abc4040672ecb321f035cc061bc8b9c2abc4040b5e21b0a1f035cc061bc8b9c2abc40401e56139f16035cc01af620a92abc40406c38769a16035cc0d162844b22bc4040faaaa63517035cc03ca3ad4a22bc4040304b3b3517035cc0c5ba021b21bc4040a1061dbe16035cc05a7ad91b21bc4040a1061dbe16035cc02b3ef49320bc40407bc26dc81a035cc01901158e20bc40404622d9c81a035cc0542d33b621bc404050ef98701e035cc042f053b021bc4040f0cf566f1e035cc0eac42f0620bc404091966f221f035cc0c045820420bc4040f0b5b1231f035cc036e675c421bc40402bb121ee20035cc078a7f1c121bc40401224004922035cc0b9686dbf21bc40401224004922035cc0f53e9f1221bc4040",ANCHOR[0],ANCHOR[1])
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
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/form and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
