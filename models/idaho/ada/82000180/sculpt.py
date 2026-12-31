#!/usr/bin/env python3
"""Boise High School Campus (82000180), Washington St. between 9th and 11th Sts., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-30).
complex of buildings on Washington between Ninth and Eleventh; buff-brick high school neo-classical revival, tripartite right-angled W shape, denticulated cornices and flat roofs, central section three stories on tall basement, two-story wings, monumental two-story portico with denticulated pediment on fluted Ionic columns and tall parapeted steps; Industrial Arts building and 1936 gymnasium are separate campus buildings B and C (photos: A from west, B from southwest, C from east)
MATCH: Chosen c9423f09 is the W-plan main high school (87x72 m envelope, dist 26 m); point-in a7761a2a rejected as a merged rectangular outline (102 m long edge) that does not show the documented W plan and conflates the other campus buildings. Buildings B and C are not in the chosen footprint, hence one-of-several; only Building A is modelled.
Anchor = footprint ring vertex-mean (-116.20235733636365, 43.621353733333336), never NRHP point.
No procedural generator; explicit dimensions from evidence above. Plain dark
sash proud of walls; wall texture carries colour, baseColorFactor white/default."""
import math, sys
from pathlib import Path
REF="82000180"; NAME='Boise High School Campus'; GERS="c9423f09-cbd5-4aa4-b805-d3e21db082de"
ANG=-35; EAVE=11.0; TOTAL=15.0
WALL=[0.76, 0.66, 0.5, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-116.20235733636365,43.621353733333336)
FOOTPRINTS=[{'gersId': 'c9423f09-cbd5-4aa4-b805-d3e21db082de', 'version': 3, 'outline': [[-116.2021787, 43.6211563], [-116.2023155, 43.6210142], [-116.2021489, 43.6209301], [-116.2020165, 43.6210675], [-116.2019745, 43.6210463], [-116.2017433, 43.6212866], [-116.2017892, 43.6213097], [-116.2017663, 43.6213335], [-116.2019383, 43.6214202], [-116.2021567, 43.621193], [-116.2022071, 43.6212184], [-116.2021345, 43.6212939], [-116.2021885, 43.6213211], [-116.2019551, 43.6215639], [-116.2021758, 43.6216751], [-116.2024114, 43.6214299], [-116.2024954, 43.6214722], [-116.2025632, 43.6214016], [-116.2026048, 43.6214226], [-116.2023811, 43.6216551], [-116.2025689, 43.6217498], [-116.2025905, 43.6217273], [-116.2026248, 43.6217447], [-116.2028416, 43.6215196], [-116.2028622, 43.6214983], [-116.2028171, 43.6214755], [-116.2029425, 43.6213453], [-116.202785, 43.6212657], [-116.2026544, 43.6214013], [-116.2024998, 43.6213232], [-116.2026728, 43.6211436], [-116.2024788, 43.6210457], [-116.2023089, 43.621222], [-116.2021787, 43.6211563]], 'wkb_hex': '01030000000100000022000000a91cee7ef00c5dc0291ab50c82cf454054feb5bcf20c5dc001adaf647dcf4540089bf001f00c5dc00f4d34a37acf454027309dd6ed0c5dc0e38dcc237fcf454010087426ed0c5dc0a2e6f5717ecf4540faebba5ce90c5dc0b538be5186cf4540e7ab3f1dea0c5dc00218851387cf4540d6fb32bde90c5dc061342bdb87cf4540d4939e8eec0c5dc0720976b28acf4540b5caa722f00c5dc087c0914083cf454037610cf6f00c5dc033d6a31584cf45402cb98ac5ef0c5dc026dafa8e86cf454026c808a8f00c5dc04a68267387cf4540ab7015d5ec0c5dc0e66fe7678fcf4540bb42c472f00c5dc0679eb70c93cf45409bd5f14ef40c5dc0d7a0d4038bcf4540ca2544aff50c5dc0c42fab668ccf4540e1d7a3cbf60c5dc04ed76e168acf4540cf801f7af70c5dc066ff97c68acf45400675dbcff30c5dc020f2f16492cf4540f32b8ce3f60c5dc0b4a5587f95cf4540bdfe243ef70c5dc0e4439ac294cf4540f25602cef70c5dc00d7b905495cf45402c91555bfb0c5dc058e949f48dcf45400ea6bcb1fb0c5dc082829c418dcf454074e492f4fa0c5dc0f4e159828ccf4540fc1d8a02fd0c5dc0fc82273e88cf4540a4c7ef6dfa0c5dc033d06ba285cf4540fe18294af80c5dc09098ea138acf4540949cb8c1f50c5dc07f1fc48487cf45407bf25597f80c5dc0530f2ca281cf45408808a469f50c5dc02569ed6c7ecf4540254c07a1f20c5dc022c7d63384cf4540a91cee7ef00c5dc0291ab50c82cf4540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000022000000a91cee7ef00c5dc0291ab50c82cf454054feb5bcf20c5dc001adaf647dcf4540089bf001f00c5dc00f4d34a37acf454027309dd6ed0c5dc0e38dcc237fcf454010087426ed0c5dc0a2e6f5717ecf4540faebba5ce90c5dc0b538be5186cf4540e7ab3f1dea0c5dc00218851387cf4540d6fb32bde90c5dc061342bdb87cf4540d4939e8eec0c5dc0720976b28acf4540b5caa722f00c5dc087c0914083cf454037610cf6f00c5dc033d6a31584cf45402cb98ac5ef0c5dc026dafa8e86cf454026c808a8f00c5dc04a68267387cf4540ab7015d5ec0c5dc0e66fe7678fcf4540bb42c472f00c5dc0679eb70c93cf45409bd5f14ef40c5dc0d7a0d4038bcf4540ca2544aff50c5dc0c42fab668ccf4540e1d7a3cbf60c5dc04ed76e168acf4540cf801f7af70c5dc066ff97c68acf45400675dbcff30c5dc020f2f16492cf4540f32b8ce3f60c5dc0b4a5587f95cf4540bdfe243ef70c5dc0e4439ac294cf4540f25602cef70c5dc00d7b905495cf45402c91555bfb0c5dc058e949f48dcf45400ea6bcb1fb0c5dc082829c418dcf454074e492f4fa0c5dc0f4e159828ccf4540fc1d8a02fd0c5dc0fc82273e88cf4540a4c7ef6dfa0c5dc033d06ba285cf4540fe18294af80c5dc09098ea138acf4540949cb8c1f50c5dc07f1fc48487cf45407bf25597f80c5dc0530f2ca281cf45408808a469f50c5dc02569ed6c7ecf4540254c07a1f20c5dc022c7d63384cf4540a91cee7ef00c5dc0291ab50c82cf4540",-116.20235733636365,43.621353733333336)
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


def massing(s):
    # Building A only: three front blocks, main bar, three rear wings (W plan)
    s.walls(-43,-23,-28,-10,0,11); s.band(-43,-23,-28,-10,11,11.6,mat='trim',off=0.15); cap(s,-43,-23,-28,-10,11.6)
    s.walls(24,41,-29,-10,0,11); s.band(24,41,-29,-10,11,11.6,mat='trim',off=0.15); cap(s,24,41,-29,-10,11.6)
    s.walls(-18,18,-16,6,0,13.5); s.band(-18,18,-16,6,13.5,14.1,mat='trim',off=0.15); cap(s,-18,18,-16,6,14.1)
    s.walls(-43,45,-10,6,0,11); cap(s,-43,45,-10,6,11.3)
    s.walls(-43,-21,6,26,0,11); cap(s,-43,-21,6,26,11.3)
    s.walls(19,45,6,25,0,11); cap(s,19,45,6,25,11.3)
    s.walls(-8,13,6,38,0,12); cap(s,-8,13,6,38,12.3)
    s.walls(-6,11,22,38,12,15); cap(s,-6,11,22,38,15.0)
    # fix: monumental two-story Ionic portico at documented scale --
    # wider/taller, six fluted-scale columns, deep entablature, pediment
    # to the 15 m total, broad parapeted steps
    s.box(-12,16,-24.5,-16,0,0.45,mat='trim')
    s.box(-11,15,-23.5,-16,0.45,0.9,mat='trim')
    s.box(-10,14,-22.5,-16,0.9,1.35,mat='trim')
    for u in (-8.5,-4.3,-0.1,4.1,8.3,12.5): s.column(u,-21.3,1.35,10.9,r=0.58)
    for u in (-9.6,13.6): s.box(u-0.45,u+0.45,-16.9,-15.9,1.35,10.9,mat='trim')
    s.box(-11.5,15.5,-22.6,-15.5,10.9,11.9,mat='trim')
    poly_face(s,2,-22.4,[(-13,11.9),(13,11.9),(0,15.0)],0,-1,'trim',off=0.1)
    poly_face(s,2,-22.4,[(-11.2,12.15),(11.2,12.15),(0,14.55)],0,-1,'wall',off=0.16)
def openings(s):
    # fix: dense tall bays (2.3 m wide, near floor-to-floor, ~3.4 m pitch)
    for u in (-40.5,-37.1,-33.7,-30.3,-26.9):
        op(s,u,-28,2.3,1.7,5.6,0,-1); op(s,u,-28,2.3,6.2,10.1,0,-1)
    for u in (27.2,30.6,34.0,37.4):
        op(s,u,-29,2.3,1.7,5.6,0,-1); op(s,u,-29,2.3,6.2,10.1,0,-1)
    for u in (-15.5,-12.1,-8.7,12.7,16.1):
        op(s,u,-16,2.3,1.9,5.8,0,-1); op(s,u,-16,2.3,6.4,10.3,0,-1); op(s,u,-16,1.8,11.6,13.3,0,-1)
    for u in (-5.3,-1.9,1.5,4.9,8.3):
        op(s,u,-16,2.0,6.4,10.3,0,-1); op(s,u,-16,1.8,11.6,13.3,0,-1)
    # wing inner/return elevations no longer blank
    for v in (-24,-20.5,-17):
        op(s,-23,v,2.0,1.7,5.6,1,0); op(s,-23,v,2.0,6.2,10.1,1,0)
        op(s,24,v-1,2.0,1.7,5.6,-1,0); op(s,24,v-1,2.0,6.2,10.1,-1,0)
    for v in (-13,-9.5):
        op(s,-18,v,2.0,1.9,5.8,-1,0); op(s,-18,v,2.0,6.4,10.3,-1,0)
        op(s,18,v,2.0,1.9,5.8,1,0); op(s,18,v,2.0,6.4,10.3,1,0)
    door(s,2,-16,3.2,0,-1,h0=1.2,h1=4.6)
    for v in range(-24,24,5):
        op(s,-43,v,2.1,1.9,5.8,-1,0); op(s,-43,v,2.1,6.4,10.3,-1,0)
        op(s,45,v,2.1,1.9,5.8,1,0); op(s,45,v,2.1,6.4,10.3,1,0)
def details(s):
    s.band(-43,-23,-28,-10,5.7,6.1,mat='trim',off=0.1)
    s.band(24,41,-29,-10,5.7,6.1,mat='trim',off=0.1)
    s.band(-18,18,-16,6,10.9,11.3,mat='trim',off=0.1)
    s.chimney(-36,18,11,13.2,w=1.2)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 15.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
