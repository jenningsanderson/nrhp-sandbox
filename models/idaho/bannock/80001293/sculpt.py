#!/usr/bin/env python3
"""Harkness, H. O., Stable Building (80001293), 111 S. Railroad St., McCammon, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1883 two-story frame livery stable, 30.5x71 ft, western boomtown false front, heavy native lumber, metal roof (orig. shingle), slide main door west with smaller door above, boarded window + small door south of it, rear horse door, south side 3+3 windows, south lean-to, cupola removed. Total height 30 ft documented. Photos viewed from west.
MATCH: Rejected nearest ad092b60 (32.8m, 19.6x7.2m, too small for documented 30.5x71ft). Chosen 2e3cce69 (35.9m) 21.6x10.6m E-W: length exactly 71ft, width incl. south lean-to; size/orientation convergence, assumptive flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, footprint 21.7x10.8m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="80001293"; NAME='Harkness, H. O., Stable Building'; GERS="2e3cce69-c72c-4c26-87d4-956bace12eb1"
ANG=0; EAVE=6.0; TOTAL=9.4
MU0=-10.8; MU1=10.8; MV0=-4.65; MV1=4.65; W=MU1-MU0; D=MV1-MV0
WALL=[0.48, 0.4, 0.32, 1]; ROOF=[0.45, 0.46, 0.47, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="wood"
ANCHOR=(-112.19199760000001,42.655688999999995)
FOOTPRINTS=[{'gersId': '2e3cce69-c72c-4c26-87d4-956bace12eb1', 'version': 1, 'outline': [[-112.1921288, 42.6557379], [-112.1921299, 42.6556417], [-112.1918664, 42.6556401], [-112.1918653, 42.6557363], [-112.1921288, 42.6557379]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000aa2798d64b0c5cc0b59f3138ef5345405c4535db4b0c5cc069b23511ec534540e14c028a470c5cc01cb9c903ec5345402f2f6585470c5cc068a6c52aef534540aa2798d64b0c5cc0b59f3138ef534540",-112.19199760000001,42.655688999999995)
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
    s.walls(-10.8,10.8,-4.65,4.65,0,6.0)
    s.roof_gable(-10.8,10.8,-4.65,4.65,6.0,9.14,axis='u',over=0.3)
    s.box(-11.1,-10.55,-4.65,4.65,0,9.4,mat='wall')
    s.walls(-9,10.8,-5.3,-4.65,0,2.6)
    s.roof_shed_v(-9,10.8,-5.3,-4.65,2.5,3.1,over=0.15)

    winW(0,3.0,0,2.7,'door'); winW(0,1.3,3.7,5.6,'door'); winW(-3.2,1.0,0.5,2.4); winW(-4.15,0.85,0,2.2,'door')
    winE(0,2.3,0,2.1,'door'); winE(0,0.8,3.8,5.0,'door')
    for u in (-6,0,6): winS(u,1.15,1.0,2.35,v=-5.3); winS(u,1.15,3.7,5.55); winN(u,1.15,1.0,2.4); winN(u,1.15,3.7,5.55)

    s.band(-11.1,10.8,-4.65,4.65,5.85,6.05,mat='trim',off=0.05)

    # stage-5: false-front cornice/battens, slide-door rails (no X), seated lean-to
    s.band(-11.15,-10.5,-4.75,4.75,9.05,9.42,mat='trim',off=0.06)
    for v in (-4.2,-2.8,-1.4,1.4,2.8,4.2): s.box(-11.22,-11.08,v-0.09,v+0.09,0.2,9.0,mat='trim')
    for hh in (0.65,1.35,2.05): s.box(-11.28,-11.12,-1.5,1.5,hh,hh+0.14,mat='trim')
    for u in (-8.5,-4,0.5,5,9.5): s.column(u,-5.25,0,2.55,0.12)
    s.box(-9,10.8,-5.42,-5.28,2.45,2.72,mat='trim')
    winE(-3.0,1.0,1.1,2.5); winE(3.0,1.0,1.1,2.5); winE(-3.0,1.0,3.8,5.5); winE(3.0,1.0,3.8,5.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.4m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
