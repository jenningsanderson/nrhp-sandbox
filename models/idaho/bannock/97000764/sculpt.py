#!/usr/bin/env python3
"""Lava High School Gymnasium (97000764), 202 W. Fife, Lava Hot Springs, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1934 PWA brick gymnasium 60x90 ft, flat roof, concrete foundation, two-story entry vestibule north stepped down with 3 doors, Palladian-abstract upper windows + bas-relief/GYMNASIUM panel (lettering not modelled), two-story classroom wing SW, east/west gym windows long narrow groups of three with soldier-brick arches, cast-concrete cross-hatched upper wall, pilasters/coping. Photos NW/SE.
MATCH: Point-in-footprint 7cc8e550 score90 but 81x34m merged with attached elementary school west; historic gym inset east portion u4..31 v-18..10 per documented 60x90ft + entry, school demoted/not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.5deg, footprint 81.3x33.9m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="97000764"; NAME='Lava High School Gymnasium'; GERS="7cc8e550-376e-4c47-8bc7-6ddf79b9d2e4"
ANG=1.5; EAVE=9.5; TOTAL=10.0
MU0=4; MU1=31; MV0=-18; MV1=14.2; W=MU1-MU0; D=MV1-MV0
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.01534122727274,42.61654648181818)
FOOTPRINTS=[{'gersId': '7cc8e550-376e-4c47-8bc7-6ddf79b9d2e4', 'version': 2, 'outline': [[-112.0151385, 42.6166514], [-112.0151799, 42.6166522], [-112.0151759, 42.6165276], [-112.0152934, 42.6165263], [-112.0152934, 42.6165017], [-112.0153462, 42.6165028], [-112.0153447, 42.6165763], [-112.0153775, 42.6165766], [-112.0153782, 42.6166257], [-112.0158283, 42.61662], [-112.0158289, 42.6166465], [-112.0159387, 42.6166457], [-112.0159323, 42.6163942], [-112.0154209, 42.6164041], [-112.01542, 42.6163783], [-112.0152925, 42.6163848], [-112.0152901, 42.6163702], [-112.0149474, 42.6163758], [-112.0149487, 42.6166511], [-112.014998, 42.6166526], [-112.0149962, 42.6166796], [-112.0151373, 42.6166791], [-112.0151385, 42.6166514]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000469a7807f8005cc02d04de6eee4e45409f831db5f8005cc0d3009475ee4e4540fe8b56a4f8005cc06a8a5b60ea4e45400f362b91fa005cc0dbcf7355ea4e45400f362b91fa005cc0d6b61787e94e45408bc7a06efb005cc03bf25190e94e4540af2a5668fb005cc08dfee1f8eb4e454008e6e8f1fb005cc04c3d66fbeb4e45409184d8f4fb005cc0c2af4797ed4e45407bb6b35403015cc09e077767ed4e45403af5375703015cc0b058c345ee4e454069cfc02305015cc0095c0d3fee4e4540cedce80805015cc0d8385101e64e4540314bf1a7fc005cc0664f5d54e64e454014ed2aa4fc005cc0673bf07be54e4540f1d7648dfa005cc031e076b2e54e4540f7dc5383fa005cc04f9dfd37e54e4540418af0e5f4005cc0de85f766e54e4540896764ebf4005cc06ec5596cee4e454059e02bbaf5005cc027ffee78ee4e45401d249fb2f5005cc0200e6d5bef4e4540c91c7002f8005cc038503b57ef4e4540469a7807f8005cc02d04de6eee4e4540",-112.01534122727274,42.61654648181818)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 local plain openings: seated dark accent boxes (no fan/X/star
    # muntins), trim surround + one sash bar; outward from model centre.
    _CU,_CV=(MU0+MU1)/2,(MV0+MV1)/2
    def _plain(seg,t,w,h0,h1,kind='rect',mat='accent'):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        # stepped arch/gothic/disc tops as stacked plain boxes
        if kind=='disc':
            rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),('accent',.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            if kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
                if w>1.45:
                    for f in (-1/6,1/6):
                        if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                        else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:  # diagonal facet/corner: solid plain quads, trim behind
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    # Panelize large planes locally so painter-sorted renders seat openings
    # on walls instead of diagonal wall/roof triangles covering them.
    _ow,_orq,_otr=s.B.wall,s.B.roof_quad,s.B.g.triangle
    def _pwall(a,b,h,mat='wall',h0=0.0,off=0.0):
        L=((b[0]-a[0])**2+(b[1]-a[1])**2)**.5; n=max(1,int(L/2.0)+1); m=max(1,int(abs(h-h0)/2.0)+1)
        for i in range(n):
            aa=[a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n]; bb=[a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n]
            for j in range(m): _ow(aa,bb,h0+(h-h0)*(j+1)/m,mat,h0+(h-h0)*j/m,off)
    def _proq(mat,a,b,c,d):
        def mix(f,g):
            p=[a[0][k]*(1-f)*(1-g)+b[0][k]*f*(1-g)+c[0][k]*f*g+d[0][k]*(1-f)*g for k in (0,1)]
            return (p,a[1]*(1-f)*(1-g)+b[1]*f*(1-g)+c[1]*f*g+d[1]*(1-f)*g)
        nu=max(1,int(max(abs(b[0][0]-a[0][0]),abs(b[0][1]-a[0][1]))/2.2)+1); nv=max(1,int(max(abs(d[0][0]-a[0][0]),abs(d[0][1]-a[0][1]))/2.2)+1)
        for i in range(nu):
            for j in range(nv): _orq(mat,mix(i/nu,j/nv),mix((i+1)/nu,j/nv),mix((i+1)/nu,(j+1)/nv),mix(i/nu,(j+1)/nv))
    def _ptri(mat,a,b,c,*args,**kw):
        def sub(p,q,r,dep):
            e=max(sum((p[k]-q[k])**2 for k in range(3)),sum((q[k]-r[k])**2 for k in range(3)),sum((r[k]-p[k])**2 for k in range(3)))**.5
            if e<=3.2 or dep>=3: _otr(mat,p,q,r,*args,**kw); return
            pq=[(p[k]+q[k])/2 for k in range(3)]; qr=[(q[k]+r[k])/2 for k in range(3)]; rp=[(r[k]+p[k])/2 for k in range(3)]
            sub(p,pq,rp,dep+1); sub(pq,q,qr,dep+1); sub(rp,qr,r,dep+1); sub(pq,qr,rp,dep+1)
        sub(a,b,c,0)
    s.B.wall,s.B.roof_quad,s.B.g.triangle=_pwall,_proq,_ptri
    def winS(u,w,h0,h1,kind='rect',v=None):
        v=MV0 if v is None else v; s.win(((MU0,v),(MU1,v)),(u-MU0)/W,w,h0,h1,kind,mat='roof')
    def winN(u,w,h0,h1,kind='rect',v=None):
        v=MV1 if v is None else v; s.win(((MU1,v),(MU0,v)),(MU1-u)/W,w,h0,h1,kind,mat='roof')
    def winE(v,w,h0,h1,kind='rect',u=None):
        u=MU1 if u is None else u; s.win(((u,MV0),(u,MV1)),(v-MV0)/D,w,h0,h1,kind,mat='roof')
    def winW(v,w,h0,h1,kind='rect',u=None):
        u=MU0 if u is None else u; s.win(((u,MV1),(u,MV0)),(MV1-v)/D,w,h0,h1,kind,mat='roof')
    s.walls(4,31,-18,10,0,9.5)
    s.box(3.8,31.2,-18.2,10.2,9.5,10.0,mat='roof')
    s.walls(18,28,10,14.2,0,8.2)
    s.box(17.8,28.2,9.8,14.4,8.2,8.6,mat='roof')
    s.walls(4,12,-18,-9,0,7.6)

    for u in (20.5,23,25.5): winN(u,1.1,0.2,2.6,'door')
    winN(23,1.2,4.6,7.4,'arch'); winN(20.3,0.9,4.9,7.1,'arch'); winN(25.7,0.9,4.9,7.1,'arch')
    for v in (-14,-7,0,6):
     for dv in (-1.1,0,1.1): winE(v+dv,0.85,3.2,7.8,'arch'); winW(v+dv,0.85,3.2,7.8,'arch')
    for u in (6,9): winS(u,0.9,2.0,4.6); winS(u,0.9,5.2,7.0)

    s.band(4,31,-18,10,8.6,9.5,mat='trim',off=0.1)
    s.band(4,31,-18,10,0,0.9,mat='trim',off=0.07)
    for u in (4,12,20,31): s.box(u-0.35,u+0.35,-18.25,-17.85,0,9.5,mat='trim')

    # stage-5: stepped Palladian entry front, classroom wing, pilasters/coping
    s.band(4,31,-18,10,9.5,10.05,mat='wall',off=0.14)
    for i,ww in enumerate((5.6,4.6,3.5)):
        s.box(23-ww,23+ww,10,14.35,7.5+i*0.6,8.1+i*0.6,mat='wall' if i<2 else 'trim')
    winN(23,1.7,4.35,7.55,'arch'); winN(20.1,1.0,4.7,7.2,'arch'); winN(25.9,1.0,4.7,7.2,'arch')
    s.box(19.6,26.4,14.18,14.42,7.75,8.35,mat='trim')
    for u in (18.4,21.2,24.8,27.6): s.box(u-0.32,u+0.32,14.05,14.45,0,8.2,mat='trim')
    s.box(3.8,12.2,-18.2,-8.8,7.6,8.0,mat='roof')
    for u in (5.5,8,10.5): winS(u,1.0,1.4,3.6); winS(u,1.0,4.4,6.8)
    for v in (-16,-13,-10.5): winW(v,1.0,1.4,3.6); winW(v,1.0,4.4,6.8)
    for cu in (9,17,25):
        for du in (-1.25,0,1.25): winS(cu+du,0.95,3.1,7.9,'arch')
    for u in range(6,31,3): s.box(u-0.28,u+0.28,-18.3,-17.95,0,9.5,mat='trim')
    for v in range(-16,10,4): s.box(30.8,31.2,v-0.28,v+0.28,0,9.5,mat='trim')
    s.band(4,31,-18,10,7.85,8.15,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 10.0m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
