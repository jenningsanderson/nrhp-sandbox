#!/usr/bin/env python3
"""Baptist Church (77000470), E. Main and 8th Sts., Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1885 Queen Anne Baptist/Advent Christian church, large corner tower entry, belfry openings in shingled steeple panels, 15/1 sash colored upper (plain dark), shed hoods bracketed, sunburst gable over entry + front hood, corner-block frames, rear tower addition, front gable oriel covered. Photo front/side SE: white frame, steep pyramidal steeple finial, nave gable, tower shingle upper.
MATCH: Score34.3 margin, 5.7m, 15.6x9.5m; chosen 2613f9ae.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.7deg, footprint 15.6x9.5m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="77000470"; NAME='Baptist Church'; GERS="2613f9ae-e78c-4864-93b7-93bc52115ee4"
ANG=89.7; EAVE=4.6; TOTAL=13.5
MU0=-8.8; MU1=6.8; MV0=-4.0; MV1=4.2; W=MU1-MU0; D=MV1-MV0
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16, 0.20, 0.30, 1]; TEXTURE="wood"
ANCHOR=(-116.9561468,44.245945750000004)
FOOTPRINTS=[{'gersId': '2613f9ae-e78c-4864-93b7-93bc52115ee4', 'version': 2, 'outline': [[-116.9561522, 44.2460012], [-116.9562156, 44.2460015], [-116.9562166, 44.245866], [-116.9561226, 44.2458656], [-116.9561223, 44.2459089], [-116.9560968, 44.2459088], [-116.9560961, 44.2460069], [-116.9561522, 44.2460071], [-116.9561522, 44.2460012]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e73fff98313d5dc06d63a2f77c1f4640337beaa2323d5dc02ba226fa7c1f46401c391ca7323d5dc063997e89781f4640db7dd81c313d5dc0109b2386781f46407c5e961b313d5dc0cea55df1791f4640dbf3a1b0303d5dc039e686f0791f46405255b2ad303d5dc0900b73277d1f4640e73fff98313d5dc0ba8a20297d1f4640e73fff98313d5dc06d63a2f77c1f4640",-116.9561468,44.245945750000004)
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
    s.walls(-8.8,6.8,-4.0,4.2,0,4.6)
    s.roof_gable(-8.8,6.8,-4.0,4.2,4.6,7.8,axis='u',over=0.45)
    s.walls(-9.2,-4.6,-5.0,-0.6,0,7.8)
    s.pyramid(-6.9,-2.8,2.55,2.45,7.8,12.7,mat='roof')
    s.walls(-5.2,-1.5,-4.6,-1.0,0,3.6)
    s.roof_shed_v(-5.2,-1.5,-4.6,-1.0,3.4,4.0,over=0.2)

    winW(-2.8,1.15,0.3,2.8,'door'); winW(-2.8,0.8,4.9,6.2)
    winS(-7.0,0.85,1.2,3.6,v=-4.6)
    for u in (-3.2,-0.2,2.8,5.6): winS(u,0.95,1.05,4.0); winN(u,0.95,1.05,4.0)
    winE(0,0.95,1.4,3.8)

    s.cyl(-7.0,-2.8,0.09,12.6,13.6,mat='trim',seg=6)
    s.cone(-7.0,-2.8,0.28,12.55,13.15,mat='trim',seg=8)
    s.band(-8.8,6.8,-4.0,4.2,0,0.55,mat='trim',off=0.07)
    s.steps(((-8.8,-4.6),(-8.8,-1.0)),0.5,w=1.8,top=0.4,n=2)

    # stage-5: wider corner tower, belfry sash in shingled panels, sunburst/hoods
    s.band(-9.2,-4.6,-5.0,-0.6,4.85,7.8,mat='roof',off=0.04)
    winW(-2.8,1.0,5.55,7.35,'arch',u=-9.2); winS(-6.9,1.0,5.55,7.35,'arch',v=-5.0)
    winN(-6.9,1.0,5.55,7.35,'arch',v=-0.6); winE(-2.8,1.0,5.55,7.35,'arch',u=-4.6)
    winW(-2.8,0.95,1.1,3.7,'arch',u=-9.2)
    s.roof_shed_u(-10.1,-9.15,-4.15,-1.45,3.15,3.75,over=0.15)
    for v in (-3.9,-2.8,-1.7): s.box(-9.95,-9.7,v-0.1,v+0.1,2.55,3.2,mat='trim')
    winW(0.1,1.25,4.95,6.15,'disc')
    for dv in (-0.75,-0.38,0,0.38,0.75): s.box(-9.02,-8.86,-2.8+dv-0.07,-2.8+dv+0.07,6.35,7.35,mat='trim')
    for u in (-3.2,-0.2,2.8,5.6):
        s.box(u-0.55,u+0.55,-4.18,-3.98,3.42,3.56,mat='trim'); s.box(u-0.55,u+0.55,4.02,4.22,3.42,3.56,mat='trim')
        s.roof_shed_v(u-0.75,u+0.75,-4.55,-3.95,4.18,4.45,over=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 13.5m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
