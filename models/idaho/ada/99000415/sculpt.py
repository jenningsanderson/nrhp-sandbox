#!/usr/bin/env python3
"""Lilyquist--Christianson Building (99000415), 459 W. Third St., Kuna, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-34). Two-story red pressed-brick commercial block, flat parapet roof, recessed centre-entry storefront with paired glazed doors, transoms, flanking display windows between unadorned brick piers, three identical second-story windows, intricate corbelled brick cornice with end brackets and metal cap, west side two upper windows partly obscured by enclosed stair projection, small cinder-block rear addition. Photos: north front, oblique, rear alley.
MATCH: Point-in merged commercial-row outline; NRHP point falls in the 8.2 m segment u16.3..24.5, modelled inset with the merged remainder demoted to plinth. Abutting one-story neighbours are the rest of the outline.
Anchor = footprint ring vertex-mean (-116.41882163636365, 43.49039903636364), never NRHP point. Frame u at 0 deg from east.
Stage-5 fix: tight clipped quiet plinth (was 9.6x merged-row slab), corbel dentils, display mullions. No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="99000415"; NAME='Lilyquist--Christianson Building'; GERS="6b818102-32e0-4ccb-a178-4c4e889467ef"
ANG=0; EAVE=7.8; TOTAL=8.3
WALL=[0.54, 0.3, 0.22, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-116.41882163636365,43.49039903636364)
FOOTPRINTS=[{'gersId': '6b818102-32e0-4ccb-a178-4c4e889467ef', 'version': 2, 'outline': [[-116.4184, 43.490356], [-116.418394, 43.490599], [-116.418895, 43.490606], [-116.418899, 43.490481], [-116.4189552, 43.4904822], [-116.41899, 43.490483], [-116.418988, 43.490564], [-116.41924, 43.490568], [-116.419246, 43.490317], [-116.418994, 43.490313], [-116.418992, 43.490393], [-116.4189558, 43.4903926], [-116.418901, 43.490392], [-116.418902, 43.490347], [-116.4188, 43.490346], [-116.418801, 43.490311], [-116.418723, 43.49031], [-116.418723, 43.490329], [-116.418618, 43.490328], [-116.41862, 43.490252], [-116.418521, 43.490251], [-116.418518, 43.490358], [-116.4184, 43.490356]], 'wkb_hex': '010300000001000000170000005f29cb10c71a5dc0ddb243fcc3be4540eeb5a0f7c61a5dc0a439b2f2cbbe45404f5df92ccf1a5dc0569c6a2dccbe4540ef54c03dcf1a5dc09a27d714c8be45404e9f7829d01a5dc09422e81ec8be454077d66ebbd01a5dc03a1f9e25c8be4540a75a0bb3d01a5dc0274c18cdcabe4540344b02d4d41a5dc0693ba6eecabe4540a5be2cedd41a5dc01fd61bb5c2be454018ce35ccd01a5dc0dee68d93c2be45404852d2c3d01a5dc0fa97a432c5be45400ddefc2bd01a5dc0a799492fc5be4540c0d02346cf1a5dc02a1c412ac5be4540a88e554acf1a5dc08a58c4b0c3be454026e4839ecd1a5dc0badc60a8c3be45400ea2b5a2cd1a5dc03defc682c2be454050c58d5bcc1a5dc06d73637ac2be454050c58d5bcc1a5dc0e4a3c519c3be454015e126a3ca1a5dc013286211c3be4540e65c8aabca1a5dc03866d993c0be45401cec4d0cc91a5dc068ea758bc0be454064b2b8ffc81a5dc07eaa0a0dc4be45405f29cb10c71a5dc0ddb243fcc3be4540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000170000005f29cb10c71a5dc0ddb243fcc3be4540eeb5a0f7c61a5dc0a439b2f2cbbe45404f5df92ccf1a5dc0569c6a2dccbe4540ef54c03dcf1a5dc09a27d714c8be45404e9f7829d01a5dc09422e81ec8be454077d66ebbd01a5dc03a1f9e25c8be4540a75a0bb3d01a5dc0274c18cdcabe4540344b02d4d41a5dc0693ba6eecabe4540a5be2cedd41a5dc01fd61bb5c2be454018ce35ccd01a5dc0dee68d93c2be45404852d2c3d01a5dc0fa97a432c5be45400ddefc2bd01a5dc0a799492fc5be4540c0d02346cf1a5dc02a1c412ac5be4540a88e554acf1a5dc08a58c4b0c3be454026e4839ecd1a5dc0badc60a8c3be45400ea2b5a2cd1a5dc03defc682c2be454050c58d5bcc1a5dc06d73637ac2be454050c58d5bcc1a5dc0e4a3c519c3be454015e126a3ca1a5dc013286211c3be4540e65c8aabca1a5dc03866d993c0be45401cec4d0cc91a5dc068ea758bc0be454064b2b8ffc81a5dc07eaa0a0dc4be45405f29cb10c71a5dc0ddb243fcc3be4540",-116.41882163636365,43.49039903636364)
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
    if mat=="accent" and h1-h0>1.1 and w<1.7:  # plain sash meeting rail
        _mh=(h0+h1)/2; _o3=0.085
        _sp=[(u-du*w/2+nx*_o3,v-dv*w/2+ny*_o3,_mh-0.035),(u+du*w/2+nx*_o3,v+dv*w/2+ny*_o3,_mh-0.035),
             (u+du*w/2+nx*_o3,v+dv*w/2+ny*_o3,_mh+0.035),(u-du*w/2+nx*_o3,v-dv*w/2+ny*_o3,_mh+0.035)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in _sp],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),
             (u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.3):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof",lintel=True)
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])
def flat(s,u0,u1,v0,v1,h,par=0.45):
    # Flat roof set behind a parapet with a plain cornice band.
    cap(s,u0+0.25,u1-0.25,v0+0.25,v1-0.25,h)
    s.band(u0,u1,v0,v1,h-0.28,h-0.02,mat="trim",off=0.07)
    s.walls(u0,u1,v0,v1,h-0.02,h+par,mat="wall")
    s.band(u0,u1,v0,v1,h+par-0.12,h+par,mat="trim",off=0.09)
def plinth(s,h=0.15,mat='roof',tight=None):
    if tight is not None:
        # tight plinth clipped to the footprint outline: grid cells kept only
        # when every corner lies inside the outline (never overshoots it);
        # quiet 0.15 m ground-tone slab under the inset documented building
        u0,u1,v0,v1=tight
        def _inside(x,y):
            c=False
            for i in range(len(PTS)):
                a,b=PTS[i],PTS[(i+1)%len(PTS)]
                if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
            return c
        step=1.05; cells=set()
        nu=max(1,int((u1-u0)/step)); nv=max(1,int((v1-v0)/step))
        for i in range(nu):
            for j in range(nv):
                xa,xb=u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu
                ya,yb=v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv
                if all(_inside(*s.T(x,y)) for x,y in ((xa,ya),(xb,ya),(xb,yb),(xa,yb))):
                    cells.add((i,j))
        for i,j in cells:
            xa,xb=u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu
            ya,yb=v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv
            cap(s,xa,xb,ya,yb,h,mat=mat)
            if (i,j-1) not in cells: s.seg((xb,ya),(xa,ya),0,h,mat)
            if (i,j+1) not in cells: s.seg((xa,yb),(xb,yb),0,h,mat)
            if (i+1,j) not in cells: s.seg((xb,ya),(xb,yb),0,h,mat)
            if (i-1,j) not in cells: s.seg((xa,yb),(xa,ya),0,h,mat)
        return
def poly_face(s,u,v,pts,nx,ny,mat,off=0.07):
    du,dv=-ny,nx
    pp=[(u+du*a+nx*off,v+dv*a+ny*off,h) for a,h in pts]
    cen=(sum(p[0] for p in pp)/len(pp),sum(p[1] for p in pp)/len(pp),sum(p[2] for p in pp)/len(pp))
    for i in range(len(pp)):
        a,b=pp[i],pp[(i+1)%len(pp)]
        s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),normal=[nx,0,-ny])
def half_arch(s,u,v,r,hbase,nx,ny):
    for rr,mat,off in ((r+0.13,'trim',0.055),(r,'accent',0.075)):
        pts=[(-rr+2*rr*i/10,hbase+rr*math.sin(math.pi*i/10)) for i in range(11)]
        poly_face(s,u,v,pts,nx,ny,mat,off=off)
def _panelize(s):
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
        g.triangle=_tri
        try:
            for i in range(n):
                for j in range(m):
                    _quad(mat,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),u/n,v/m,normal)
        finally:
            g.triangle=tri
    g.triangle=tri; g.quad=quad
    def shed_v(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h0),(s.T(u1+over,v1+over),h1),(s.T(u0-over,v1+over),h1))
        for u in (u0,u1):
            s.B.g.triangle("wall",P(s.T(u,v0),h0),P(s.T(u,v1),h1),P(s.T(u,v1 if h1>h0 else v0),min(h0,h1)))
    def shed_u(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v1+over),h0),(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h1),(s.T(u1+over,v1+over),h1))
        for v in (v0,v1):
            s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h1),P(s.T(u1 if h1>h0 else u0,v),min(h0,h1)))
    s.roof_shed_v=shed_v; s.roof_shed_u=shed_u

def massing(s):
    plinth(s,h=0.15,tight=(15.3,25.5,-11.0,23.7))
    # Two-story brick block inset from the merged row outline.
    s.walls(16.4,24.4,-2,22.8,0,7.8,mat="wall"); flat(s,16.4,24.4,-2,22.8,7.8,par=0.5)
    # Small cinder-block rear addition (roof-tone), one story.
    s.walls(17,23.8,-10,-2,0,3.4,mat="roof"); flat(s,17,23.8,-10,-2,3.4,par=0.3)
    # Enclosed stair projection on the west side.
    s.walls(15.7,16.4,4,9,0,6.4,mat="wall"); flat(s,15.7,16.4,4,9,6.4,par=0.25)
def openings(s):
    # North storefront: display windows, recessed paired entry, transoms.
    op(s,18.15,22.8,2.5,0.75,3.35,0,1); op(s,22.65,22.8,2.5,0.75,3.35,0,1)
    op(s,18.15,22.8,2.5,3.45,4.15,0,1,lintel=False); op(s,22.65,22.8,2.5,3.45,4.15,0,1,lintel=False)
    poly_face(s,20.4,22.8,[(-1.05,0),(1.05,0),(1.05,4.15),(-1.05,4.15)],0,1,'accent',off=0.05)
    door(s,19.95,22.8,0.85,0,1,h0=0.05,h1=2.75); door(s,20.85,22.8,0.85,0,1,h0=0.05,h1=2.75)
    op(s,20.4,22.8,1.9,2.9,4.15,0,1,lintel=False)
    for u in (16.75,19.65,21.15,24.05):
        s.box(u-0.24,u+0.24,22.8,23.02,0,4.35,mat="wall")  # brick piers
    for u in (18.15,22.65):
        s.box(u-1.25,u+1.25,22.8,22.95,0.1,0.7,mat="roof")  # kick plates
    # Three identical second-story windows (plywood-covered at nomination).
    for u in (18.15,20.4,22.65): op(s,u,22.8,1.05,5.0,6.85,0,1)
    # West upper windows; east common wall blank; rear addition doors.
    op(s,16.4,16,1.05,5.15,7.15,-1,0); op(s,16.4,11.5,1.05,5.15,7.15,-1,0)
    op(s,15.7,6.5,0.7,3.4,5.2,-1,0)
    door(s,19,-10,2.6,0,-1,h0=0.05,h1=2.7); door(s,22,-10,1.1,0,-1,h0=0.05,h1=2.4)
    op(s,20.4,-2,1.0,4.6,6.4,0,-1)
def details(s):
    # Corbelled brick cornice: two stepped bands + large end brackets + cap.
    s.band(16.4,24.4,-2,22.8,7.25,7.55,mat="wall",off=0.14)
    s.band(16.4,24.4,-2,22.8,7.55,7.8,mat="wall",off=0.2)
    for u in (16.65,24.15):
        s.box(u-0.3,u+0.3,22.8,23.15,6.7,7.8,mat="wall")
    s.band(16.4,24.4,-2,22.8,4.35,4.62,mat="trim",off=0.08)
    # Corbel dentil row + storefront display mullions (photo detail).
    for i in range(14):
        u=16.85+i*0.55; s.box(u-0.13,u+0.13,22.8,23.04,7.02,7.25,mat="wall")
    for u in (17.55,18.75,22.05,23.25):
        s.box(u-0.035,u+0.035,22.8,22.9,0.75,3.35,mat="trim")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8 m / total 8.3 m (parapet cap) from two-story storefront form and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
