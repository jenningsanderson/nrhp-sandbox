#!/usr/bin/env python3
"""Smith, Nathan, House (83000258), Broadway and Targhee, Boise
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-33). one-and-a-half-story shingled colonial, large laterally oriented gable roof covering enclosed space except large porch-dormer front centre and rear sleeping porch, gables/dormer shaped shingles lower story cobblestones, double pent eaves on scroll modillions, dimple windows with curved hoods, one-story beveled side bays under pent extensions, diamond attic lights, dormer open porch broad segmental-arched opening on squared Tuscan posts with oval side openings and balustrade, inset front porch cobble battered supports, two later brick chimneys. Photo view from southeast. Fire-damaged with demolition permit sought in recent reporting; footprint still present in Overture 2026-12-16, modelled as extant at footprint date.
MATCH: Chosen 630c5376 dist2.9 area234m2 19.1x14.2m with rear porch notch; northern candidates rejected as across Targhee. Hence none.
Anchor = footprint ring vertex-mean (-116.19429099999999, 43.5821245), never NRHP point (-116.19437895199997, 43.582173054000066). Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default. Stage-5 fix: open porch-dormer with segmental arch, Tuscan posts, balustrade and oval side lights; inset porch with cobble battered supports; cream cobblestone lower, beveled bays, diamond/dimple lights, modillions, seated chimneys."""
import math, sys
from pathlib import Path
REF="83000258"; NAME='Smith, Nathan, House'; GERS="630c5376-9913-4e6e-943a-776753188cd3"
ANG=0; EAVE=4.2; TOTAL=9.8
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.46, 0.42, 0.38, 1]; ACCENT=[0.20, 0.28, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-116.19429099999999, 43.5821245)
FOOTPRINTS=[{'gersId': '630c5376-9913-4e6e-943a-776753188cd3', 'version': 2, 'outline': [[-116.194402, 43.582039], [-116.194166, 43.582039], [-116.194166, 43.582145], [-116.194274, 43.582145], [-116.194274, 43.582167], [-116.194322, 43.582167], [-116.194322, 43.582147], [-116.194402, 43.582147], [-116.194402, 43.582039]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000ba111615710c5dc08fff024180ca4540b0ff3a376d0c5dc08fff024180ca4540b0ff3a376d0c5dc0d44334ba83ca4540a31d37fc6e0c5dc0d44334ba83ca4540a31d37fc6e0c5dc0bce7c07284ca45402cb98ac56f0c5dc0bce7c07284ca45402cb98ac56f0c5dc0753bfbca83ca4540ba111615710c5dc0753bfbca83ca4540ba111615710c5dc08fff024180ca4540",-116.19429099999999,43.5821245)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    du,dv=-ny,nx; o=0.07
    _fw=w+0.2; _fo=0.045
    _fp=[(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,max(0.02,h0-0.1)),(u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,max(0.02,h0-0.1)),
         (u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h1+0.1),(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h1+0.1)]
    s.B.g.quad('trim',*[P(s.T(a,b),h) for a,b,h in _fp],normal=[nx,0,-ny])
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if mat=="accent" and w>=0.85 and h0>=0.7:  # sash bars (stage-5)
        for _fx in ((-0.25,0.25) if w>1.8 else (0.0,)):
            _cx,_cy=u+du*w*_fx,v+dv*w*_fx
            _bp=[(_cx-du*0.035+nx*0.09,_cy-dv*0.035+ny*0.09,h0),(_cx+du*0.035+nx*0.09,_cy+dv*0.035+ny*0.09,h0),
                 (_cx+du*0.035+nx*0.09,_cy+dv*0.035+ny*0.09,h1),(_cx-du*0.035+nx*0.09,_cy-dv*0.035+ny*0.09,h1)]
            s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in _bp],normal=[nx,0,-ny])
        if h1-h0<=3.2:
            _hm=(h0+h1)/2
            _bp=[(u-du*w/2+nx*0.09,v-dv*w/2+ny*0.09,_hm-0.035),(u+du*w/2+nx*0.09,v+dv*w/2+ny*0.09,_hm-0.035),
                 (u+du*w/2+nx*0.09,v+dv*w/2+ny*0.09,_hm+0.035),(u-du*w/2+nx*0.09,v-dv*w/2+ny*0.09,_hm+0.035)]
            s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in _bp],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),
             (u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.3):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof",lintel=True)
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])
def plinth(s):
    # Demoted merged-footprint remainder: quiet ground-tone slab, 0.35 m,
    # no cream/parapet read; sides and cap panelized to <=1.2 m grid.
    _fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    pts=[]
    for i in range(len(_fp)):
        a,b=_fp[i],_fp[(i+1)%len(_fp)]; n=max(1,math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/1.2))
        for j in range(n): pts.append((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n))
    s.prism(pts,0,0.35,mat='roof')
    def inside(x,y):
        c=False
        for i in range(len(_fp)):
            a,b=_fp[i],_fp[(i+1)%len(_fp)]
            if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
        return c
    x0,x1=min(p[0] for p in _fp),max(p[0] for p in _fp)
    y0,y1=min(p[1] for p in _fp),max(p[1] for p in _fp)
    nx=max(1,math.ceil((x1-x0)/1.2)); ny=max(1,math.ceil((y1-y0)/1.2))
    for i in range(nx):
        for j in range(ny):
            xa,xb=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx
            ya,yb=y0+(y1-y0)*j/ny,y0+(y1-y0)*(j+1)/ny
            if inside((xa+xb)/2,(ya+yb)/2) or any(xa<=p[0]<=xb and ya<=p[1]<=yb for p in _fp):
                s.B.g.quad('roof',P(s.T(xa,ya),0.35),P(s.T(xb,ya),0.35),P(s.T(xb,yb),0.35),P(s.T(xa,yb),0.35),normal=[0,1,0])
def gambrel_u(s,u0,u1,v0,v1,eave,mid,ridge,gable='wall',clip=0.0):
    # True two-slope gambrel; gable face is the full closed pentagon/hexagon.
    vm=(v0+v1)/2; inset=(v1-v0)*0.26
    for (va,ha,vb,hb) in [(v0-0.4,eave,v0+inset,mid),(v1+0.4,eave,v1-inset,mid),
                          (v0+inset,mid,vm-clip,ridge),(v1-inset,mid,vm+clip,ridge)]:
        s.B.roof_quad("roof",(s.T(u0-0.4,va),ha),(s.T(u1+0.4,va),ha),(s.T(u1+0.4,vb),hb),(s.T(u0-0.4,vb),hb))
    if clip>0:
        s.B.roof_quad("roof",(s.T(u0-0.4,vm-clip),ridge),(s.T(u1+0.4,vm-clip),ridge),(s.T(u1+0.4,vm+clip),ridge),(s.T(u0-0.4,vm+clip),ridge))
    pts=[(v0,eave),(v0+inset,mid),(vm-clip,ridge),(vm+clip,ridge),(v1-inset,mid),(v1,eave)]
    cen=(vm,(eave+mid)/2)
    for u,sgn in ((u0,-1),(u1,1)):
        for i in range(len(pts)):
            a,b=pts[i],pts[(i+1)%len(pts)]
            s.B.g.triangle(gable,P(s.T(u,cen[0]),cen[1]),P(s.T(u,a[0]),a[1]),P(s.T(u,b[0]),b[1]),normal=[sgn,0,0])
def gambrel_v(s,u0,u1,v0,v1,eave,mid,ridge,gable='wall',clip=0.0):
    um=(u0+u1)/2; inset=(u1-u0)*0.26
    for (ua,ha,ub,hb) in [(u0-0.4,eave,u0+inset,mid),(u1+0.4,eave,u1-inset,mid),
                          (u0+inset,mid,um-clip,ridge),(u1-inset,mid,um+clip,ridge)]:
        s.B.roof_quad("roof",(s.T(ua,v0-0.4),ha),(s.T(ub,v0-0.4),ha),(s.T(ub,v1+0.4),hb),(s.T(ua,v1+0.4),hb))
    if clip>0:
        s.B.roof_quad("roof",(s.T(um-clip,v0-0.4),ridge),(s.T(um+clip,v0-0.4),ridge),(s.T(um+clip,v1+0.4),ridge),(s.T(um-clip,v1+0.4),ridge))
    pts=[(u0,eave),(u0+inset,mid),(um-clip,ridge),(um+clip,ridge),(u1-inset,mid),(u1,eave)]
    cen=(um,(eave+mid)/2)
    for v,sgn in ((v0,-1),(v1,1)):
        for i in range(len(pts)):
            a,b=pts[i],pts[(i+1)%len(pts)]
            s.B.g.triangle(gable,P(s.T(cen[0],v),cen[1]),P(s.T(a[0],v),a[1]),P(s.T(b[0],v),b[1]),normal=[0,0,-sgn])

def jerkin_u(s,u0,u1,v0,v1,eave,ridge,clip=0.9,gable='wall'):
    # Clipped (jerkin-head) gable, ridge along u: gable wall rises to a
    # truncated top edge, small roof clip plane back to the ridge end.
    vm=(v0+v1)/2; hc=eave+0.62*(ridge-eave); k=0.62*(v1-v0)/2
    s.B.roof_quad("roof",(s.T(u0-0.35,v0-0.35),eave),(s.T(u1+0.35,v0-0.35),eave),(s.T(u1-clip,vm),ridge),(s.T(u0+clip,vm),ridge))
    s.B.roof_quad("roof",(s.T(u1+0.35,v1+0.35),eave),(s.T(u0-0.35,v1+0.35),eave),(s.T(u0+clip,vm),ridge),(s.T(u1-clip,vm),ridge))
    for u,sgn in ((u0,-1),(u1,1)):
        pts=[(v0,eave),(v1,eave),(v1-k,hc),(v0+k,hc)]
        cen=(vm,(eave+hc)/2)
        for i in range(4):
            a,b=pts[i],pts[(i+1)%4]
            s.B.g.triangle(gable,P(s.T(u,cen[0]),cen[1]),P(s.T(u,a[0]),a[1]),P(s.T(u,b[0]),b[1]),normal=[sgn,0,0])
        s.B.g.triangle("roof",P(s.T(u,v0+k),hc),P(s.T(u,v1-k),hc),P(s.T(u-sgn*clip,vm),ridge))
        s.B.g.triangle("roof",P(s.T(u,v0),eave),P(s.T(u,v0+k),hc),P(s.T(u-sgn*clip,vm),ridge))
        s.B.g.triangle("roof",P(s.T(u,v1),eave),P(s.T(u-sgn*clip,vm),ridge),P(s.T(u,v1-k),hc))
def jerkin_v(s,u0,u1,v0,v1,eave,ridge,clip=0.9,gable='wall'):
    um=(u0+u1)/2; hc=eave+0.62*(ridge-eave); k=0.62*(u1-u0)/2
    s.B.roof_quad("roof",(s.T(u1+0.35,v0-0.35),eave),(s.T(u1+0.35,v1+0.35),eave),(s.T(um,v1-clip),ridge),(s.T(um,v0+clip),ridge))
    s.B.roof_quad("roof",(s.T(u0-0.35,v1+0.35),eave),(s.T(u0-0.35,v0-0.35),eave),(s.T(um,v0+clip),ridge),(s.T(um,v1-clip),ridge))
    for v,sgn in ((v0,-1),(v1,1)):
        pts=[(u0,eave),(u1,eave),(u1-k,hc),(u0+k,hc)]
        cen=(um,(eave+hc)/2)
        for i in range(4):
            a,b=pts[i],pts[(i+1)%4]
            s.B.g.triangle(gable,P(s.T(cen[0],v),cen[1]),P(s.T(a[0],v),a[1]),P(s.T(b[0],v),b[1]),normal=[0,0,-sgn])
        s.B.g.triangle("roof",P(s.T(u0+k,v),hc),P(s.T(u1-k,v),hc),P(s.T(um,v-sgn*clip),ridge))
        s.B.g.triangle("roof",P(s.T(u0,v),eave),P(s.T(u0+k,v),hc),P(s.T(um,v-sgn*clip),ridge))
        s.B.g.triangle("roof",P(s.T(u1,v),eave),P(s.T(um,v-sgn*clip),ridge),P(s.T(u1-k,v),hc))
def poly_face(s,u,v,pts,nx,ny,mat,off=0.07):
    # Flat polygon on a wall plane; pts are (along-wall offset, height).
    du,dv=-ny,nx
    pp=[(u+du*a+nx*off,v+dv*a+ny*off,h) for a,h in pts]
    cen=(sum(p[0] for p in pp)/len(pp),sum(p[1] for p in pp)/len(pp),sum(p[2] for p in pp)/len(pp))
    for i in range(len(pp)):
        a,b=pp[i],pp[(i+1)%len(pp)]
        s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),normal=[nx,0,-ny])
def half_arch(s,u,v,r,hbase,nx,ny):
    # Semicircular blind arch: pale outline, wall-material infill (not glass).
    for rr,mat,off in ((r+0.13,'trim',0.055),(r,'wall',0.075)):
        pts=[(-rr+2*rr*i/10,hbase+rr*math.sin(math.pi*i/10)) for i in range(11)]
        poly_face(s,u,v,pts,nx,ny,mat,off=off)
def _panelize(s):
    # Split every quad/triangle to <=1.25 m panels (renderer sorting/read).
    g=s.B.g; _tri=g.triangle; _quad=g.quad
    def tri(mat,a,b,c,uv_a=(0,0),uv_b=(1,0),uv_c=(1,1),normal=None):
        if max(math.dist(a,b),math.dist(b,c),math.dist(c,a))<=1.25:
            return _tri(mat,a,b,c,uv_a,uv_b,uv_c,normal)
        def mid(p,q): return [(p[i]+q[i])/2 for i in range(3)]
        def miduv(p,q): return ((p[0]+q[0])/2,(p[1]+q[1])/2)
        ab,bc,ca=mid(a,b),mid(b,c),mid(c,a)
        uab,ubc,uca=miduv(uv_a,uv_b),miduv(uv_b,uv_c),miduv(uv_c,uv_a)
        tri(mat,a,ab,ca,uv_a,uab,uca,normal); tri(mat,ab,b,bc,uab,uv_b,ubc,normal)
        tri(mat,ca,bc,c,uca,ubc,uv_c,normal); tri(mat,ab,bc,ca,uab,ubc,uca,normal)
    def quad(mat,a,b,c,d,u=1,v=1,normal=None):
        n=max(1,math.ceil(max(math.dist(a,b),math.dist(d,c))/1.2))
        m=max(1,math.ceil(max(math.dist(b,c),math.dist(a,d))/1.2))
        def pt(i,j):
            t,w=i/n,j/m
            return [(a[k]*(1-t)+b[k]*t)*(1-w)+(d[k]*(1-t)+c[k]*t)*w for k in range(3)]
        g.triangle=_tri  # quad panels are already <=1.25 m; no tri recursion
        try:
            for i in range(n):
                for j in range(m):
                    _quad(mat,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),u/n,v/m,normal)
        finally:
            g.triangle=tri
    g.triangle=tri; g.quad=quad
    _win=s.win
    def win(seg,t,w,h0,h1,kind="rect",mat="accent"):
        # Plain framed sash only: no invented cross/grid mullions.
        if kind!="rect": return _win(seg,t,w,h0,h1,kind,mat)
        a,b=seg; cu=a[0]+(b[0]-a[0])*t; cv=a[1]+(b[1]-a[1])*t
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1; nx,ny=dy/L,-dx/L
        if cu*nx+cv*ny<0: nx,ny=-nx,-ny
        op(s,cu,cv,w,h0,h1,nx,ny,mat=mat)
    s.win=win
    def shed_v(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        # Shed roof with correctly closed end triangles (either fall direction).
        s.B.roof_quad(mat,(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h0),(s.T(u1+over,v1+over),h1),(s.T(u0-over,v1+over),h1))
        for u in (u0,u1):
            s.B.g.triangle("wall",P(s.T(u,v0),h0),P(s.T(u,v1),h1),P(s.T(u,v1 if h1>h0 else v0),min(h0,h1)))
    def shed_u(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v1+over),h0),(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h1),(s.T(u1+over,v1+over),h1))
        for v in (v0,v1):
            s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h1),P(s.T(u1 if h1>h0 else u0,v),min(h0,h1)))
    s.roof_shed_v=shed_v; s.roof_shed_u=shed_u



def rail_u(s,u0,u1,v,h0):
    s.box(u0,u1,v-0.05,v+0.05,h0+0.72,h0+0.86,mat='trim')
    n=max(3,int((u1-u0)/0.45))
    for i in range(n+1):
        u=u0+(u1-u0)*i/n; s.box(u-0.035,u+0.035,v-0.035,v+0.035,h0,h0+0.72,mat='trim')
def group_u(s,cu,v,ny,n,w,h0,h1,gap=0.22):
    tot=n*w+(n-1)*gap
    for i in range(n): op(s,cu-tot/2+w/2+i*(w+gap),v,w,h0,h1,0,ny)
def arch_u(s,cu,v,ny,w,h0,h1,mat='accent'):
    r=w/2; spring=h1-r
    for ww,mm,off in ((w+0.26,'trim',0.05),(w,mat,0.075)):
        rr=ww/2; sp=h1-rr
        pts=[(-rr,h0),(rr,h0),(rr,sp)]+[(rr*math.cos(math.pi*i/8),sp+rr*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-rr,sp)]
        poly_face(s,cu,v,pts,0,ny,mm,off=off)
def disc_v(s,u,cv,nx,r,hc):
    for rr,mm,off in ((r+0.16,'trim',0.05),(r,'accent',0.075)):
        pts=[(rr*math.cos(2*math.pi*i/16),hc+rr*math.sin(2*math.pi*i/16)) for i in range(16)]
        poly_face(s,u,cv,pts,nx,0,mm,off=off)
    poly_face(s,u,cv,[(-0.04,hc-r),(0.04,hc-r),(0.04,hc+r),(-0.04,hc+r)],nx,0,'trim',off=0.09)
    poly_face(s,u,cv,[(-r,hc-0.04),(r,hc-0.04),(r,hc+0.04),(-r,hc+0.04)],nx,0,'trim',off=0.09)
def massing(s):
    # cobblestone lower = cream secondary, recessed behind inset porch;
    # shaped-shingle upper/gables = light wall
    s.walls(-8.8,9.9,-8.15,2.4,0,3.6,mat='trim')
    s.walls(-8.8,9.9,-9.3,2.4,3.6,4.2)
    s.roof_gable(-8.8,9.9,-9.3,2.4,4.2,9.8,axis='u',over=0.55)
    # open porch-dormer: cheeks + roof, recessed arched back wall
    s.walls(-3.4,3.4,-9.3,-5.5,4.2,7.4,sides='EW')
    s.walls(-3.4,3.4,-6.1,-5.5,4.2,7.4,sides='S')
    s.roof_gable(-3.4,3.4,-9.65,-4.9,7.4,9.55,axis='v',over=0.28)
    poly_face(s,0,-9.3,[(-3.4,7.4),(3.4,7.4),(0,9.45)],0,-1,'wall',off=0.02)
    # rear sleeping porch
    s.walls(-2.4,1.3,2.4,4.6,0,4.6)
    s.roof_shed_v(-2.4,1.3,2.4,4.6,5.2,4.6,over=0.18)
    # beveled side bays, proper depth, pent roofs
    for sgn in (-1,1):
        xw=-8.8 if sgn<0 else 9.9
        pts=[(xw,-5.6),(xw+sgn*0.95,-4.85),(xw+sgn*0.95,-2.15),(xw,-1.4)]
        s.prism(pts,0,3.6,mat='trim')
        cap_pts=[(xw-sgn*0.12,-5.8),(xw+sgn*1.12,-4.95),(xw+sgn*1.12,-2.05),(xw-sgn*0.12,-1.2)]
        s.prism(cap_pts,3.6,3.92,mat='roof',cap='roof')
def openings(s):
    for cu in (-6.5,-3.5,3.5,6.5):
        group_u(s,cu,-8.15,-1,2,0.85,1.2,3.3,gap=0.18)
    arch_u(s,0,-8.15,-1,1.55,0.05,3.35,mat='roof')
    # porch-dormer segmental arch opening, recessed glazing/door behind posts
    arch_u(s,0,-6.1,-1,3.7,4.55,7.25)
    for cu in (-6,-2,3,7): group_u(s,cu,2.4,1,2,0.82,1.2,3.2,gap=0.18)
    for cu in (-1.7,0.35): group_u(s,cu,4.6,1,2,0.72,1.25,3.6,gap=0.15)
    op(s,-2.4,3.5,1.0,1.25,3.6,-1,0); op(s,1.3,3.5,1.0,1.25,3.6,1,0)
    for sgn in (-1,1):
        xw=-8.8 if sgn<0 else 9.9
        op(s,xw+sgn*0.95,-3.5,1.55,1.2,3.25,sgn,0)
        op(s,xw+sgn*0.48,-5.22,0.85,1.2,3.25,sgn*0.62,-0.78)
        op(s,xw+sgn*0.48,-1.78,0.85,1.2,3.25,sgn*0.62,0.78)
        # diamond attic light + dimple window in gable ends
        poly_face(s,xw,-3.5,[(0,6.55),(0.42,6.05),(0,5.55),(-0.42,6.05)],sgn,0,'trim',off=0.06)
        poly_face(s,xw,-3.5,[(0,6.42),(0.3,6.05),(0,5.68),(-0.3,6.05)],sgn,0,'accent',off=0.085)
        disc_v(s,xw,-3.5,sgn,0.34,7.55)
def details(s):
    # inset front porch: deck, cobble battered supports, pent roof, rail
    s.box(-8.8,9.9,-9.45,-8.15,0,0.62,mat='trim')
    s.box(-8.95,10.05,-9.65,-8.05,3.72,4.02,mat='roof')
    s.box(-8.95,10.05,-9.68,-9.42,3.42,3.72,mat='trim')
    for u in (-8.35,-4.2,4.2,9.45):
        s.box(u-0.42,u+0.42,-9.5,-8.85,0.62,2.1,mat='trim')
        s.box(u-0.32,u+0.32,-9.42,-8.92,2.1,3.72,mat='trim')
    rail_u(s,-7.85,-4.75,-9.18,0.62); rail_u(s,4.75,8.95,-9.18,0.62)
    s.box(-0.95,0.95,-10.15,-9.45,0,0.38,mat='trim')
    # porch-dormer Tuscan posts, balustrade, oval side openings
    for u in (-3.15,-1.05,1.05,3.15):
        s.box(u-0.17,u+0.17,-9.48,-9.14,5.15,7.4,mat='trim')
    s.box(-3.45,3.45,-9.52,-9.1,7.12,7.42,mat='trim')
    rail_u(s,-3.3,3.3,-9.3,4.28)
    s.box(-3.45,3.45,-9.5,-9.08,4.08,4.3,mat='trim')
    for u,nx in ((-3.4,-1),(3.4,1)):
        disc_v(s,u,-7.4,nx,0.52,6.15)
    # double pent eaves on scroll modillions, front + sides
    for i in range(17):
        u=-8.4+i*1.12; s.box(u-0.1,u+0.1,-9.62,-9.25,3.95,4.32,mat='trim')
    s.band(-8.8,9.9,-9.3,2.4,3.52,3.78,mat='trim',off=0.07)
    # two brick chimneys seated in roof slope/ridge
    s.chimney(5.5,-1.2,7.2,9.8,w=0.8,mat='roof')
    s.chimney(-6.4,-0.6,6.8,9.25,w=0.8,mat='roof')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
