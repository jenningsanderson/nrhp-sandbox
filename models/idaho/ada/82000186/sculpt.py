#!/usr/bin/env python3
"""Boise Junior High School (82000186), 1105 N. 13th St., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-30).
two-story flat-roofed brick and concrete school, long angular W-shaped plan, 318 feet 7 inches block along North Thirteenth Street, three wings extending to rear, maximum depth 161 feet 9 inches at central gymnasium section, end pavilions, two main entrances at either end of centered terrace, brick pilasters between vertical pairs of tall windows cresting above flat cornice, three sets of five bays either side of eight-bay entrance group (photo from southeast)
MATCH: Point-in footprint front bar 97 m matches documented 318 ft 7 in; outline depth 93 m far exceeds documented 49 m maximum and includes a diagonal southwest merged addition, so documented W plan inset with demoted plinth for the remainder.
Anchor = footprint ring vertex-mean (-116.20415597272726, 43.625818836363635), never NRHP point.
No procedural generator; explicit dimensions from evidence above. Plain dark
sash proud of walls; wall texture carries colour, baseColorFactor white/default."""
import math, sys
from pathlib import Path
REF="82000186"; NAME='Boise Junior High School'; GERS="a41819a3-c754-49e3-865f-fa07ef1d707c"
ANG=0; EAVE=10.5; TOTAL=12.4
WALL=[0.58, 0.32, 0.22, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-116.20415597272726,43.625818836363635)
FOOTPRINTS=[{'gersId': 'a41819a3-c754-49e3-865f-fa07ef1d707c', 'version': 2, 'outline': [[-116.2042274, 43.6263975], [-116.204428, 43.6263971], [-116.2044282, 43.6262847], [-116.2042534, 43.626285], [-116.204253, 43.6261686], [-116.2040282, 43.626169], [-116.2040282, 43.6261832], [-116.2039597, 43.6261834], [-116.203959, 43.6260215], [-116.2044532, 43.6260204], [-116.2044522, 43.6257753], [-116.2039598, 43.6257763], [-116.2039591, 43.6256123], [-116.2040318, 43.6256121], [-116.2040319, 43.6256286], [-116.2042522, 43.625628], [-116.2042518, 43.6255465], [-116.2042714, 43.6255464], [-116.2042715, 43.6255708], [-116.2042811, 43.6255708], [-116.2042813, 43.6256115], [-116.2043675, 43.6256113], [-116.2047329, 43.6257964], [-116.2048137, 43.6257127], [-116.2047564, 43.6256837], [-116.2048327, 43.6256048], [-116.2044387, 43.6254052], [-116.2043708, 43.6254755], [-116.2042796, 43.6254757], [-116.2042798, 43.6255149], [-116.2042575, 43.625515], [-116.2042572, 43.6254469], [-116.2038355, 43.625448], [-116.203805, 43.6254481], [-116.2038051, 43.6254658], [-116.2036835, 43.6254661], [-116.2036839, 43.6255317], [-116.2037149, 43.6255316], [-116.2037186, 43.6262678], [-116.2036764, 43.6262679], [-116.2036767, 43.6263377], [-116.2037934, 43.6263374], [-116.2037934, 43.6263482], [-116.2042272, 43.6263474], [-116.2042274, 43.6263975]], 'wkb_hex': '0103000000010000002d0000009dfccc0f120d5dc0e96514cb2dd04540bf982d59150d5dc09567b9c72dd045405458045a150d5dc01a3ed8182ad045403246da7c120d5dc0d97c5c1b2ad0454008c72c7b120d5dc01c64ed4a26d045408d9d4bcc0e0d5dc06f62484e26d045408d9d4bcc0e0d5dc0fea666c526d04540ed4cfcac0d0d5dc0282614c726d0454064ae0caa0d0d5dc0e38bf67821d0454001e4dfc2150d5dc07e50bc6f21d045401926aebe150d5dc08212b06719d04540b8ac67ad0d0d5dc0528e137019d045402f0e78aa0d0d5dc0d83c581014d04540041665db0e0d5dc0aebdaa0e14d04540cf75d0db0e0d5dc09c38149914d04540b5c8d177120d5dc01fbb0b9414d045408b492476120d5dc04ad05fe811d0454085a059c8120d5dc0b51089e711d045405000c5c8120d5dc091aa37b412d0454038ec08f1120d5dc091aa37b412d04540cdabdff1120d5dc03140a20914d0454061376c5b140d5dc008c1f40714d04540937a05581a0d5dc02efaaf181ad0454075d1ebaa1b0d5dc08f988f5a17d04540636996ba1a0d5dc0f5914a6716d04540b0e99cfa1b0d5dc03d1c6ed113d045405aa20e86150d5dc0ca5f10470dd0454079904369140d5dc08179c8940fd045405c4fbeea120d5dc0abf875960fd04540f00e95eb120d5dc092544bdf10d045409d9d0c8e120d5dc0271422e010d045403e7eca8c120d5dc03a71dea40ed04540e2900da40b0d5dc09fac18ae0ed04540b97020240b0d5dc0346cefae0ed0454083d08b240b0d5dc01ce269430fd0454007cf8426090d5dc0da20ee450fd04540314e3228090d5dc03f0e396c11d045404e4d38aa090d5dc0aa4e626b11d045409025bdb9090d5dc0d9c4138b29d04540e43dbd08090d5dc06e84ea8b29d04540435dff09090d5dc03de070d52bd04540000979f30a0d5dc07ea1ecd22bd04540000979f30a0d5dc04974852d2cd04540093df60e120d5dc0a277cf262cd045409dfccc0f120d5dc0e96514cb2dd04540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002d0000009dfccc0f120d5dc0e96514cb2dd04540bf982d59150d5dc09567b9c72dd045405458045a150d5dc01a3ed8182ad045403246da7c120d5dc0d97c5c1b2ad0454008c72c7b120d5dc01c64ed4a26d045408d9d4bcc0e0d5dc06f62484e26d045408d9d4bcc0e0d5dc0fea666c526d04540ed4cfcac0d0d5dc0282614c726d0454064ae0caa0d0d5dc0e38bf67821d0454001e4dfc2150d5dc07e50bc6f21d045401926aebe150d5dc08212b06719d04540b8ac67ad0d0d5dc0528e137019d045402f0e78aa0d0d5dc0d83c581014d04540041665db0e0d5dc0aebdaa0e14d04540cf75d0db0e0d5dc09c38149914d04540b5c8d177120d5dc01fbb0b9414d045408b492476120d5dc04ad05fe811d0454085a059c8120d5dc0b51089e711d045405000c5c8120d5dc091aa37b412d0454038ec08f1120d5dc091aa37b412d04540cdabdff1120d5dc03140a20914d0454061376c5b140d5dc008c1f40714d04540937a05581a0d5dc02efaaf181ad0454075d1ebaa1b0d5dc08f988f5a17d04540636996ba1a0d5dc0f5914a6716d04540b0e99cfa1b0d5dc03d1c6ed113d045405aa20e86150d5dc0ca5f10470dd0454079904369140d5dc08179c8940fd045405c4fbeea120d5dc0abf875960fd04540f00e95eb120d5dc092544bdf10d045409d9d0c8e120d5dc0271422e010d045403e7eca8c120d5dc03a71dea40ed04540e2900da40b0d5dc09fac18ae0ed04540b97020240b0d5dc0346cefae0ed0454083d08b240b0d5dc01ce269430fd0454007cf8426090d5dc0da20ee450fd04540314e3228090d5dc03f0e396c11d045404e4d38aa090d5dc0aa4e626b11d045409025bdb9090d5dc0d9c4138b29d04540e43dbd08090d5dc06e84ea8b29d04540435dff09090d5dc03de070d52bd04540000979f30a0d5dc07ea1ecd22bd04540000979f30a0d5dc04974852d2cd04540093df60e120d5dc0a277cf262cd045409dfccc0f120d5dc0e96514cb2dd04540",-116.20415597272726,43.625818836363635)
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
    # Fix round: quieter plinth -- inset 0.25 m toward ring centroid, only
    # 0.12 m tall, cap cells strictly inside the outline (never overshoot).
    _cx=sum(p[0] for p in _fp)/len(_fp); _cy=sum(p[1] for p in _fp)/len(_fp)
    _fp=[(x+(_cx-x)*min(1,0.25/max(0.01,math.hypot(_cx-x,_cy-y))),
          y+(_cy-y)*min(1,0.25/max(0.01,math.hypot(_cx-x,_cy-y)))) for x,y in _fp]
    pts=[]
    for i in range(len(_fp)):
        a,b=_fp[i],_fp[(i+1)%len(_fp)]; n=max(1,math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/1.2))
        for j in range(n): pts.append((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n))
    s.prism(pts,0,0.12,mat='roof')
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
            if all(inside(px,py) for px,py in ((xa,ya),(xb,ya),(xb,yb),(xa,yb))):
                s.B.g.quad('roof',P(s.T(xa,ya),0.12),P(s.T(xb,ya),0.12),P(s.T(xb,yb),0.12),P(s.T(xa,yb),0.12),normal=[0,1,0])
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
    plinth(s)
    s.walls(28,38,-39,58,0,10.5); s.band(28,38,-39,58,10.5,11.1,mat='trim',off=0.14); cap(s,28,38,-39,58,11.1)
    s.walls(-8,28,39,58,0,10.5); cap(s,-8,28,39,58,10.8)
    s.walls(-10,28,-5,22,0,12.0); cap(s,-10,28,-5,22,12.4)
    s.walls(-8,28,-39,-21,0,10.5); cap(s,-8,28,-39,-21,10.8)
    s.walls(35,39,50,58,0,11.2); cap(s,35,39,50,58,11.5)
    s.walls(35,39,-39,-31,0,11.2); cap(s,35,39,-39,-31,11.5)
def openings(s):
    for v in list(range(-34,-24,4))+list(range(-14,16,4))+list(range(26,48,4)):
        op(s,38,v,1.8,1.6,5.0,1,0); op(s,38,v,1.8,6.0,9.6,1,0)
    for v in (-20,20):
        door(s,38,v,2.6,1,0,h0=0.3,h1=3.8)
        op(s,38,v,2.8,5.6,9.6,1,0)
        s.box(38,38.5,v-2.4,v-1.7,0,10.8,mat='trim'); s.box(38,38.5,v+1.7,v+2.4,0,10.8,mat='trim')
        s.box(38,38.6,v-2.4,v+2.4,4.4,5.3,mat='trim')
    for u in range(-4,26,6):
        op(s,u,58,1.4,2.0,5.0,0,1); op(s,u,58,1.4,6.4,9.6,0,1)
        op(s,u,-39,1.4,2.0,5.0,0,-1); op(s,u,-39,1.4,6.4,9.6,0,-1)
def details(s):
    for v in range(-38,58,4): s.box(37.9,38.35,v-0.3,v+0.3,0,11.3,mat='wall')
    s.band(28,38,-39,58,5.3,5.7,mat='trim',off=0.09)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 12.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
