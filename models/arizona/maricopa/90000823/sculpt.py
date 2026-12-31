#!/usr/bin/env python3
"""Webster Auditorium (90000823), 1201 N. Galvin Pkwy., Phoenix.
Evidence: Webster Auditorium, Desert Botanical Garden: single-story Pueblo Revival adobe/stucco, irregular plan, rectangular auditorium plus former guest quarters, flat asphalt roof behind stepped parapets, battered buttresses, wood vigas at roof height, steel casements with wood headers, French doors, one chimney between auditorium and guest wing. Photos 1-3 viewed.
Match: nearest 10.6m2 shed rejected; chosen Webster Center footprint 221m from NRHP point by name/successor use; identity_held, additions shrunk out, model within footprint bbox
Frame: u at 24deg from east, ranges/openings explicit below in metres about footprint vertex-mean anchor.
Openings are flat dark strip-panels proud of modelled wall planes with pale trim backing, sub-panels <=1.1m.
Walls/roofs panelized ~1.6m. No invented chimneys/dormers/signage; sign panels blank pale where documented.
"""
import math, sys
from pathlib import Path
REF="90000823"; NAME='Webster Auditorium'; GERS="fe5b81c5-89e2-4e41-b422-0588f6358fe3"
ANG=24; EAVE=5.2; TOTAL=5.9
WALL=[0.84, 0.74, 0.6, 1]; ROOF=[0.32, 0.28, 0.24, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stucco"
ANCHOR=(-111.94479709,33.46001572)
FOOTPRINTS=[{'gersId':"fe5b81c5-89e2-4e41-b422-0588f6358fe3",'version':2,'outline':[[-111.9447143, 33.4601326], [-111.9447358, 33.4601715], [-111.9449221, 33.4600998], [-111.9449003, 33.4600604], [-111.9449947, 33.4600241], [-111.944964, 33.4599686], [-111.9449036, 33.4599918], [-111.9448964, 33.4599787], [-111.9449335, 33.4599644], [-111.9449303, 33.4599585], [-111.9449503, 33.4599508], [-111.9449577, 33.4599368], [-111.944937, 33.4598939], [-111.9449174, 33.4599004], [-111.944896, 33.4599021], [-111.944843, 33.4598828], [-111.9448233, 33.4598899], [-111.9448114, 33.4598679], [-111.944767, 33.4598849], [-111.9447359, 33.4598968], [-111.9448205, 33.4600513], [-111.944741, 33.4600814], [-111.9447334, 33.4600643], [-111.9447147, 33.4600739], [-111.9447029, 33.4600725], [-111.9447053, 33.4600608], [-111.9446772, 33.4600565], [-111.9446795, 33.46004], [-111.9446219, 33.4600287], [-111.9446024, 33.4600959], [-111.9446476, 33.4601047], [-111.944649, 33.4601008], [-111.9446795, 33.4601048], [-111.9446751, 33.4601253], [-111.9447143, 33.4601326]]}]
RANGES=[(-15.5, -0.5, -7.0, 4.4, 5.2, ('flat',)), (-0.5, 12.0, 0.5, 13.2, 4.4, ('flat',)), (-15.5, -8.0, -11.5, -7.0, 3.6, ('flat',))]
OPENINGS=[(0, 'S', 5, 1.0, 0.15, 3.0, 'door', (0, 2, 4)), (0, 'S', 5, 0.95, 1.2, 3.0, 'rect', (1, 3)), (0, 'N', 6, 0.95, 1.4, 3.6, 'rect', ()), (0, 'W', 3, 0.95, 1.4, 3.6, 'rect', ()), (1, 'E', 4, 0.95, 1.2, 3.2, 'rect', ()), (1, 'N', 5, 0.95, 1.2, 3.2, 'rect', ()), (1, 'S', 4, 0.95, 1.2, 3.2, 'rect', (1,)), (1, 'S', [0.38], 1.0, 0.1, 2.9, 'door', ()), (2, 'S', 3, 0.9, 1.1, 2.7, 'rect', ())]
EXTRAS=[('vigas_s', -15.0, -1.0, -7.0, 4.55, 9), ('vigas_s', 0.0, 11.5, 0.5, 3.85, 7), ('buttress', -15.5, -7.0, 4.6), ('buttress', -11.0, -7.0, 4.6), ('buttress', -4.5, -7.0, 4.6), ('buttress', -0.5, -7.0, 4.6), ('chimney', -0.5, 2.5, 4.8, 5.9, 0.75), ('step_parapet', -15.5, -7.0), ('band', 0, 4.85, 5.28, 'trim'), ('band', 1, 4.05, 4.48, 'trim'), ('band', 2, 3.25, 3.68, 'trim'), ('box', 11.3, 12.7, 12.5, 13.9, 4.4, 5.0, 'wall'), ('box', 11.55, 12.45, 12.75, 13.65, 5.0, 5.45, 'wall'), ('box', -16.2, -14.8, 3.7, 5.1, 5.2, 5.75, 'wall'), ('box', -1.2, 0.2, -7.7, -6.3, 5.2, 5.75, 'wall'), ('box', -14.13, -13.87, 4.15, 5.2, 4.42, 4.68, 'roof'), ('box', -12.13, -11.87, 4.15, 5.2, 4.42, 4.68, 'roof'), ('box', -10.13, -9.87, 4.15, 5.2, 4.42, 4.68, 'roof'), ('box', -8.13, -7.87, 4.15, 5.2, 4.42, 4.68, 'roof'), ('box', -6.13, -5.87, 4.15, 5.2, 4.42, 4.68, 'roof'), ('box', -4.13, -3.87, 4.15, 5.2, 4.42, 4.68, 'roof'), ('box', -2.13, -1.87, 4.15, 5.2, 4.42, 4.68, 'roof'), ('box', -16.5, -15.25, -5.63, -5.37, 4.42, 4.68, 'roof'), ('box', -16.5, -15.25, -3.63, -3.37, 4.42, 4.68, 'roof'), ('box', -16.5, -15.25, -1.63, -1.37, 4.42, 4.68, 'roof'), ('box', -16.5, -15.25, 0.37, 0.63, 4.42, 4.68, 'roof'), ('box', -16.5, -15.25, 2.37, 2.63, 4.42, 4.68, 'roof')]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002300000011a4f73276fc5bc0676902a0e5ba40401117258d76fc5bc0908653e6e6ba404021318b9a79fc5bc0b5f2dc8ce4ba4040c29e1b3f79fc5bc0a4175a42e3ba40402cd90ccb7afc5bc0986fd811e2ba40406ef9484a7afc5bc0ed174740e0ba4040daf7f24c79fc5bc0ceb6e402e1ba4040ec06c02e79fc5bc0a5ad0095e0ba404045d95bca79fc5bc081a90b1de0ba4040f7dfefbc79fc5bc034828debdfba40401bb6d2107afc5bc070e2f5aadfba40409e66dc2f7afc5bc00b1d8535dfba4040f1f109d979fc5bc0a010a6cdddba4040f79ad48679fc5bc06bb52c04deba4040c287122d79fc5bc04d6e6f12deba4040b136c64e78fc5bc018ff8870ddba4040ec7f25fc77fc5bc05f2118acddba4040d5f83bca77fc5bc0777d8bf3dcba4040c3d5011077fc5bc04db62682ddba4040db76908d76fc5bc07dc4f9e5ddba4040c90567f077fc5bc0bcfd03f6e2ba40402e8cf4a276fc5bc0bb3f83f2e3ba4040171c148376fc5bc050471163e3ba40403b23a53476fc5bc0201f99b3e3ba4040edfb260376fc5bc0fda4daa7e3ba4040e7f6370d76fc5bc0f715b545e3ba4040b8d15b9775fc5bc0f7e7a221e3ba4040e86c01a175fc5bc0096d3997e2ba404077e569af74fc5bc057dc6e38e2ba404047ee9f5d74fc5bc008c3256ce4ba4040ac0f351b75fc5bc0329ef7b5e4ba4040be4c142175fc5bc0856e4095e4ba4040e86c01a175fc5bc0c75dceb6e4ba40401df68c8e75fc5bc0f6c7c562e5ba404011a4f73276fc5bc0676902a0e5ba4040",ANCHOR[0],ANCHOR[1])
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
