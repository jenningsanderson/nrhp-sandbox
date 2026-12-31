#!/usr/bin/env python3
"""A. F. R. Building (90001737), 501 N. Main St., Pocatello, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1903 two-story brick commercial, rectangular with cut-away corner entrance Main/Wyeth, flat roof, pressed-brick/sandstone Romanesque/Renaissance facades NE/SE, round/segmental arches, corbelled cornice, pilasters, carved A.F.R. panel (lettering not modelled), cast-iron storefront NE, double-hung sash. Photos east/south: arched upper windows, storefronts, parapet piers.
MATCH: Score35.4 margin over 30.1, 4.6m, 30.3x18.4m; chosen 9afdca6b, historic block inset, corner entrance modelled at east corner.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 39.4deg, footprint 30.3x18.4m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="90001737"; NAME='A. F. R. Building'; GERS="9afdca6b-1ed4-4357-82ed-3a17bc751f62"
ANG=39.4; EAVE=8.6; TOTAL=9.0
MU0=-13; MU1=13; MV0=-8.5; MV1=8.5; W=MU1-MU0; D=MV1-MV0
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.45464061666667,42.86520556666667)
FOOTPRINTS=[{'gersId': '9afdca6b-1ed4-4357-82ed-3a17bc751f62', 'version': 2, 'outline': [[-112.4545036, 42.8652981], [-112.454647, 42.8652108], [-112.4547098, 42.8652667], [-112.4548521, 42.8651795], [-112.4547085, 42.8650524], [-112.4544227, 42.8652259], [-112.4545036, 42.8652981]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000837a4496161d5cc03d659016c26e45405e0ebbef181d5cc0b0123d3abf6e4540ed0a22f7191d5cc0af68290fc16e45401581fb4b1c1d5cc0b7d5ac33be6e4540a52daef1191d5cc0c5a97b09ba6e4540d7c3f242151d5cc07a13e8b8bf6e4540837a4496161d5cc03d659016c26e4540",-112.45464061666667,42.86520556666667)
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
    s.walls(-13,13,-8.5,8.5,0,8.6)
    s.box(-13.2,13.2,-8.7,8.7,8.6,9.0,mat='roof')

    for v in (-6,-3,0,3,6): winE(v,1.05,5.0,7.6,'arch')
    for v in (-5.2,-1.8,1.8,5.2): winE(v,2.5,0.45,3.65)
    for u in (-10,-6,-2,2,6): winN(u,1.05,5.0,7.6,'arch')
    for u in (-8.5,-4.5,-0.5,3.5,7.5): winN(u,2.6,0.45,3.65)
    for u in (-9,-4,1,6): winS(u,1.0,5.0,7.6,'arch')
    for u in (-6,0,6): winS(u,0.85,1.4,3.0,'arch')
    winS(-11,1.1,0.2,2.8,'door')

    s.band(-13,13,-8.5,8.5,8.05,8.6,mat='trim',off=0.1)
    s.band(-13,13,-8.5,8.5,4.15,4.4,mat='trim',off=0.07)
    for v in (-8.5,-4.5,4.5,8.5): s.box(12.7,13.25,v-0.35,v+0.35,0,9.35,mat='trim')
    s.chimney(-6,0,8.6,10.0,0.8)

    # stage-5: cut-away NE corner entry, cast-iron storefronts, corbelled cornice
    s.win(((13,5.6),(10.2,8.5)),0.5,1.9,0.15,3.3,'door')
    s.win(((13,5.6),(10.2,8.5)),0.5,1.1,5.0,7.6,'arch')
    for u,v in ((13,5.6),(10.2,8.5)): s.column(u,v,0,4.0,0.17,mat='trim')
    s.steps(((13,5.6),(10.2,8.5)),0.5,w=2.4,top=0.35,n=2)
    for v in (-7.0,-3.5,0,3.5,7.0): s.column(13.12,v,0,3.9,0.13,mat='trim')
    for u in (-10.5,-6.5,-2.5,1.5,5.5,9.0): s.column(u,8.62,0,3.9,0.13,mat='trim')
    s.band(-13,13,-8.5,8.5,3.85,4.15,mat='trim',off=0.12)
    s.band(-13,13,-8.5,8.5,7.75,8.05,mat='wall',off=0.14)
    s.band(-13,13,-8.5,8.5,8.6,9.15,mat='wall',off=0.15)
    for v in (-8.5,-4.5,-0.5,3.5,8.5): s.box(12.75,13.3,v-0.4,v+0.4,8.6,9.55,mat='wall')
    for u in (-13,-9,-5,-1,3,7,11): s.box(u-0.4,u+0.4,8.2,8.75,8.6,9.55,mat='wall')
    s.box(12.9,13.25,-2.2,2.2,7.9,8.45,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.0m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
