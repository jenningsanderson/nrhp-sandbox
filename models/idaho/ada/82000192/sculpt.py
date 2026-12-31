#!/usr/bin/env python3
"""Dr. James Davies House (82000192), 1107 W. Washington St., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-30).
shingled colonial house, roof falls from lateral ridgebeam in broad unflared gambrel covering entire floor space except beneath large centered gabled dormer, cross-facade porch inset under roof with massive stone corner pillars and turned Tuscan columns, beveled side bay at right front, dormer with pediment-like gable and tripartite curved bay, large side gambrel gables flared at bases with pairs of sash windows and fanlights, shaped shingles (photo from northeast)
MATCH: Nearest outline 13.0x13.8 m converging with gambrel house plus inset porch; Washington Apartments candidate rejected as named neighbour.
Anchor = footprint ring vertex-mean (-116.203879625, 43.621225525), never NRHP point.
No procedural generator; explicit dimensions from evidence above. Plain dark
sash proud of walls; wall texture carries colour, baseColorFactor white/default."""
import math, sys
from pathlib import Path
REF="82000192"; NAME='Dr. James Davies House'; GERS="82b63f3e-190a-4db5-956c-c1b9140655d2"
ANG=-35; EAVE=3.6; TOTAL=8.8
WALL=[0.56, 0.47, 0.37, 1]; ROOF=[0.36, 0.31, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"  # stage-6: coursed grid reads shaped shingles, not horizontal siding
ANCHOR=(-116.203879625,43.621225525)
FOOTPRINTS=[{'gersId': '82b63f3e-190a-4db5-956c-c1b9140655d2', 'version': 2, 'outline': [[-116.2037719, 43.621246], [-116.203901, 43.6213047], [-116.2039876, 43.621205], [-116.203858, 43.6211464], [-116.2037719, 43.621246]], 'wkb_hex': '0103000000010000000500000001964b990a0d5dc0aa622afd84cf4540caa7c7b60c0d5dc0f1ac93e986cf454088b201220e0d5dc04c8e3ba583cf4540cac16c020c0d5dc09a03a9b981cf454001964b990a0d5dc0aa622afd84cf4540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000001964b990a0d5dc0aa622afd84cf4540caa7c7b60c0d5dc0f1ac93e986cf454088b201220e0d5dc04c8e3ba583cf4540cac16c020c0d5dc09a03a9b981cf454001964b990a0d5dc0aa622afd84cf4540",-116.203879625,43.621225525)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    du,dv=-ny,nx; o=0.07
    _fw=w+0.2; _fo=0.045
    _fp=[(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h0-0.1),(u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h0-0.1),
         (u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h1+0.1),(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h1+0.1)]
    s.B.g.quad('trim',*[P(s.T(a,b),h) for a,b,h in _fp],normal=[nx,0,-ny])
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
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
        s.B.roof_quad("roof",(s.T(ua,v0-0.4),ha),(s.T(ub,v0-0.4),hb),(s.T(ub,v1+0.4),hb),(s.T(ua,v1+0.4),ha))  # fix: heights on correct corners (was ha,ha,hb,hb = flying shards)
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


def massing(s):
    s.walls(-6,4,-6,6,0,3.6)
    gambrel_v(s,-6,4,-6,6,3.6,6.1,8.8,gable='wall')  # true closed two-slope gambrel, break at 6.1
    s.box(4,6.4,-6.4,6.4,0,0.75,mat='roof')  # stage-6: stone porch platform, not cream slab
    for v in (-2.0,2.0): s.column(6.1,v,0.75,3.6,r=0.20)  # turned Tuscan columns flanking steps bay
    s.box(5.7,6.5,-6.6,-5.4,0,3.6,mat='roof'); s.box(5.7,6.5,5.4,6.6,0,3.6,mat='roof')  # massive stone corner pillars
    s.walls(1.5,6.2,-1,4.2,3.6,6.6)
    s.roof_gable(1.5,6.2,-1,4.2,6.6,8.4,axis='u',over=0.35)
def openings(s):
    door(s,4,-1.2,1.1,1,0,h0=0.75,h1=3.3)
    for v in (-4.2,1.2,4.2): op(s,4,v,1.05,1.25,3.2,1,0)
    # stage-6 dormer: tripartite curved bay = three narrow sashes (not one
    # oversized slab) over a shingled apron; pair of small square sashes left
    s.box(6.2,6.48,1.32,3.58,3.6,4.28,mat='wall')
    s.box(6.2,6.54,1.26,3.64,4.28,4.4,mat='trim')
    for v in (1.78,2.45,3.12): op(s,6.2,v,0.56,4.42,6.05,1,0)
    for v in (-0.58,0.02): op(s,6.2,v,0.5,4.9,5.58,1,0)
    op(s,6.2,1.6,0.66,6.92,7.42,1,0)  # small pediment light
    for v in (-6,6):
        sgn=1 if v>0 else -1
        op(s,-3.2,v,0.95,1.25,3.2,0,sgn); op(s,0.8,v,0.95,1.25,3.2,0,sgn)
        op(s,-2.2,v,0.9,4.6,6.4,0,sgn); op(s,0.6,v,0.9,4.6,6.4,0,sgn)
        # stage-6: orange-slice fanlight in the upper angle of each side gable
        for rr,mat,off in ((0.64,'trim',0.055),(0.52,'accent',0.075)):
            pts=[(-rr+2*rr*i/10,7.02+rr*math.sin(math.pi*i/10)) for i in range(11)]
            poly_face(s,-1.0,v,pts,0,sgn,mat,off=off)
        s.box(-1.72,-0.28,v+0.03*sgn-0.06,v+0.03*sgn+0.06,6.9,7.02,mat='trim')
    op(s,-6,0,0.95,1.25,3.2,-1,0); op(s,-6,0,0.95,4.6,6.4,-1,0)
def details(s):
    s.band(-6,4,-6,6,3.35,3.62,mat='trim',off=0.09)
    s.chimney(-4,3,6.8,8.8,w=0.8)
    s.box(6.4,7.6,-2.2,-0.2,0,0.75,mat='roof')  # stone steps
    s.box(6.4,7.62,-2.2,-0.2,0.62,0.75,mat='trim')
    # stage-6: stone low porch wall + spindle railing (open at the steps),
    # stone pillar caps and dark stone coursing joints on the pillars
    for v0,v1 in ((-6.4,-2.35),(-0.05,6.4)):
        s.box(6.12,6.44,v0,v1,0.75,1.18,mat='roof')
        s.box(6.08,6.48,v0,v1,1.18,1.27,mat='trim')
        s.box(6.2,6.36,v0,v1,1.68,1.78,mat='trim')
        n=max(2,int((v1-v0)/0.3))
        for i in range(n+1):
            vv=v0+(v1-v0)*i/n
            s.box(6.23,6.33,vv-0.035,vv+0.035,1.27,1.68,mat='trim')
    for sgn in (-1,1):  # porch side returns
        va,vb=(6.12,6.44) if sgn>0 else (-6.44,-6.12)
        s.box(4.0,6.44,va,vb,0.75,1.18,mat='roof')
        s.box(4.0,6.44,va-0.04,vb+0.04,1.18,1.27,mat='trim')
        s.box(4.0,6.44,va+0.08,vb-0.08,1.68,1.78,mat='trim')
        for i in range(9):
            uu=4.15+2.15*i/8
            s.box(uu-0.035,uu+0.035,va+0.11,vb-0.11,1.27,1.68,mat='trim')
        # pillar cap + coursing joints (front and outer side faces)
        pv0,pv1=(5.32,6.68) if sgn>0 else (-6.68,-5.32)
        s.box(5.62,6.58,pv0,pv1,3.3,3.58,mat='trim')
        for h in (0.95,1.75,2.55):
            s.box(6.48,6.54,pv0+0.14,pv1-0.14,h,h+0.06,mat='accent')
            s.box(5.82,6.38,(6.58 if sgn>0 else -6.64),(6.64 if sgn>0 else -6.58),h,h+0.06,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
