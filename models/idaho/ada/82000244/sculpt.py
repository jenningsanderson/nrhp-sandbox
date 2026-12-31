#!/usr/bin/env python3
"""St. Alphonsus' Hospital Nurses' Home and Heating Plant/Laundry (82000244), N. 4th St. between Washington and State Sts., Boise
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-33). red brick nurses' home four stories tall on a tall stone basement, 88ft8in-by-106ft2in minimally U-shaped plan, light well from east, outset one-story porch with square brick columns, paired double-hung sash, denticulated iron cornice, smooth-coped parapet; heating plant one-story, four bays wide on State, nine deep along Fourth, tall battered corbel-topped brick smokestack at northeast corner, tall multi-light shop windows. Photos: Building A view from north, Building B view from southwest.
MATCH: Point-in nurses' home c5ecc6f3 v2 score90 dist0 area846m2 (33.4x28.0m vs documented 32.3x27.0m, U-notch/light-well in outline); heating plant bdeb79ec area447m2 33.0x13.8m named Idaho Division of Public Works at 4th/State, rejected as anchor but modelled as second building. Hence one-of-several. Extant: both in state use (Commission for the Blind / Division of Public Works), photo 2019.
Anchor = footprint ring vertex-mean (-116.19504225, 43.6166645375), never NRHP point (-116.19515823299997, 43.61666447500005). Frame u at 54.9 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default. Stage-5 fix: paired sash all elevations/light well, open outset porch with square brick columns, cream stone basement, slimmer stepped stack, dentil cornice."""
import math, sys
from pathlib import Path
REF="82000244"; NAME="St. Alphonsus' Hospital Nurses' Home and Heating Plant/Laundry"; GERS="c5ecc6f3-6af5-4036-b72e-bda539d92320"
ANG=54.9; EAVE=14.6; TOTAL=19.5
WALL=[0.54, 0.3, 0.22, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.20, 0.28, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-116.19504225, 43.6166645375)
FOOTPRINTS=[{'gersId': 'c5ecc6f3-6af5-4036-b72e-bda539d92320', 'version': 2, 'outline': [[-116.1951003, 43.6168781], [-116.195337, 43.6166324], [-116.1950582, 43.6164917], [-116.1949611, 43.6165925], [-116.1950943, 43.6166597], [-116.1950561, 43.6166993], [-116.1949162, 43.6166287], [-116.1948148, 43.6167339], [-116.1951003, 43.6168781]]}, {'gersId': 'bdeb79ec-ed61-4932-a547-548a4dacd8ef', 'version': 2, 'outline': [[-116.1954103, 43.6165664], [-116.195646, 43.6163264], [-116.1955063, 43.6162554], [-116.1952703, 43.6164988], [-116.1954103, 43.6165664]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000025fcf7857c0c5dc02f8f90dcf5ce4540b8acc266800c5dc0b6d37bcfedce4540447463d57b0c5dc0b2e03433e9ce4540801f1f3e7a0c5dc0bd3ac780ecce4540b488cd6c7c0c5dc06e217eb4eece4540a99894cc7b0c5dc0a97bae00f0ce45407a1dcc81790c5dc0332372b0edce4540b7b17ed8770c5dc0d26aed22f1ce454025fcf7857c0c5dc02f8f90dcf5ce4540",-116.19504225,43.6166645375)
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
def group_v(s,u,cv,nx,n,w,h0,h1,gap=0.22):
    tot=n*w+(n-1)*gap
    for i in range(n): op(s,u,cv-tot/2+w/2+i*(w+gap),w,h0,h1,nx,0)
def arch_u(s,cu,v,ny,w,h0,h1,mat='accent'):
    r=w/2; spring=h1-r
    for ww,mm,off in ((w+0.26,'trim',0.05),(w,mat,0.075)):
        rr=ww/2; sp=h1-rr
        pts=[(-rr,h0),(rr,h0),(rr,sp)]+[(rr*math.cos(math.pi*i/8),sp+rr*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-rr,sp)]
        poly_face(s,cu,v,pts,0,ny,mm,off=off)
def massing(s):
    # Nurses' home U-plan; tall stone basement = cream secondary wall, not roof
    s.walls(-16.4,16.6,-10.4,17.2,0,1.6,mat='trim')
    s.walls(-16.4,16.6,3.0,17.2,1.6,14.6)
    s.walls(-16.4,-2.8,-10.4,3.0,1.6,14.6)
    s.walls(2.6,16.6,-10.4,3.0,1.6,8.2)
    cap(s,-16.4,16.6,3.0,17.2,14.6); cap(s,-16.4,-2.8,-10.4,3.0,14.6); cap(s,2.6,16.6,-10.4,3.0,8.2)
    s.band(-16.4,16.6,3.0,17.2,14.6,15.1,mat='wall',off=0.08)
    s.band(-16.4,-2.8,-10.4,3.0,14.6,15.1,mat='wall',off=0.08)
    s.band(-16.4,16.6,3.0,17.2,15.1,15.28,mat='trim',off=0.12)
    # Heating plant, one story, stone base cream
    s.walls(-58.4,-25.8,4.7,18.1,0,1.4,mat='trim')
    s.walls(-58.4,-25.8,4.7,18.1,1.4,6.4)
    cap(s,-58.4,-25.8,4.7,18.1,6.4)
    s.band(-58.4,-25.8,4.7,18.1,6.4,6.9,mat='wall',off=0.08)
    s.band(-58.4,-25.8,4.7,18.1,6.9,7.05,mat='trim',off=0.12)
    # battered smokestack: slimmer, stepped, corbel cap, height capped at total
    s.box(-28.3,-26.1,15.7,17.9,0,9.0,mat='wall')
    s.box(-28.15,-26.25,15.85,17.75,9.0,15.5,mat='wall')
    s.box(-28.0,-26.4,16.0,17.6,15.5,18.0,mat='wall')
    s.box(-28.35,-26.05,15.65,17.95,18.0,18.6,mat='trim')
    s.box(-28.1,-26.3,15.9,17.7,18.6,19.5,mat='wall')
def openings(s):
    # paired double-hung sash in every bay, all elevations incl. light well
    for h0,h1 in [(2.2,4.6),(5.4,7.8),(8.6,11.0),(11.8,14.0)]:
        for cu in (-13,-9.5,-6,6,9.5,13): group_u(s,cu,17.2,1,2,0.82,h0,h1,gap=0.18)
        for cv in (-6,0,6,12):
            group_v(s,-16.4,cv,-1,2,0.82,h0,h1,gap=0.18)
            group_v(s,16.6,cv,1,2,0.82,h0,h1,gap=0.18)
        if h1<=7.8:
            for cu in (-13,-9.5,-6,6,9.5,13): group_u(s,cu,-10.4,-1,2,0.82,h0,h1,gap=0.18)
        elif h1<=11.0:
            for cu in (-13,-9.5,-6): group_u(s,cu,-10.4,-1,2,0.82,h0,h1,gap=0.18)
        # light-well inner faces
        if h1<=11.0:
            group_v(s,-2.8,-3.5,1,2,0.82,h0,min(h1,10.2),gap=0.18)
            group_u(s,0,3.0,-1,2,0.82,h0,h1,gap=0.18)
        if h1<=7.8: group_v(s,2.6,-3.5,-1,2,0.82,h0,h1,gap=0.18)
    for cu in (-13,-9.5,-6,6,9.5,13): group_u(s,cu,17.2,1,2,0.82,0.3,1.4,gap=0.18)
    arch_u(s,0,17.2,1,1.8,1.7,4.6,mat='roof')
    # heating plant: tall multi-light shop windows, panelized sash, 8 bays
    for i in range(8):
        u=-55.2+i*3.7
        op(s,u,18.1,1.8,1.8,5.7,0,1); op(s,u,4.7,1.8,1.8,5.7,0,-1)
    for cv in (7.5,11.4,15.3):
        op(s,-58.4,cv,1.8,1.8,5.7,-1,0)
    op(s,-30.5,18.1,1.8,0.1,3.4,0,1,mat='roof')
    op(s,-58.4,11.4,1.6,0.1,3.2,-1,0,mat='roof')
def details(s):
    # outset porch: open, square brick columns on low walls, real roof slab
    s.box(-3.7,3.7,17.2,20.1,0,1.05,mat='trim')
    for i,w in enumerate((3.4,2.6,1.8)):
        s.box(-w/2,w/2,20.1+i*0.42,20.52+i*0.42,0,1.05-0.35*i,mat='trim')
    for u in (-3.25,-1.1,1.1,3.25):
        s.box(u-0.30,u+0.30,19.35,19.95,1.05,4.85,mat='wall')
        s.box(u-0.38,u+0.38,19.27,20.03,4.55,4.85,mat='trim')
    s.box(-3.7,-1.75,19.55,19.85,1.05,1.95,mat='wall')
    s.box(1.75,3.7,19.55,19.85,1.05,1.95,mat='wall')
    rail_u(s,-3.55,-1.85,19.7,1.95); rail_u(s,1.85,3.55,19.7,1.95)
    s.box(-4.0,4.0,16.95,20.35,4.85,5.22,mat='roof')
    s.box(-4.0,4.0,20.15,20.38,4.5,4.85,mat='trim')
    # denticulated cornice + string courses
    for i in range(27):
        u=-15.6+i*1.2; s.box(u-0.18,u+0.18,17.2,17.48,13.95,14.35,mat='trim')
    s.band(-16.4,16.6,3.0,17.2,11.45,11.7,mat='trim',off=0.07)
    s.band(-16.4,16.6,3.0,17.2,1.55,1.8,mat='trim',off=0.07)
    s.band(-58.4,-25.8,4.7,18.1,5.85,6.15,mat='trim',off=0.07)
    s.band(-58.4,-25.8,4.7,18.1,1.35,1.6,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.6m/total 19.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
