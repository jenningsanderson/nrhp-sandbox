#!/usr/bin/env python3
"""Sunnyside School (100011321), 446 US-95, Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1923 Colonial Revival school, 9000 sq ft, rectangular cross-hipped shake roof boxed eaves, brick 8in walls, raised concrete basement belt course, symmetrical SW front projecting classroom wings, domed octagonal cupola/bell center, classical open pediment Tuscan columns over recessed entry + 11-step tiered stairs, 3/1 windows flanking entry + basement, large classroom picture windows sides/rear (plain dark split units, no invented grid), brick chimney rear slope. SHPO nomination substitute: NPS pdfhost not digitized (placeholder), history.idaho.gov draft used, noted.
MATCH: Score66.8 polygon-overlap 1.00, 31.7x13.7m; clear.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -53.9deg, footprint 31.7x13.7m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="100011321"; NAME='Sunnyside School'; GERS="4a92ee47-efa4-45d6-aaa7-d72de1bf9233"
ANG=-53.9; EAVE=6.4; TOTAL=12.2
MU0=-15.8; MU1=15.8; MV0=-6.8; MV1=6.8; W=MU1-MU0; D=MV1-MV0
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-116.938765025,44.21649515)
FOOTPRINTS=[{'gersId': '4a92ee47-efa4-45d6-aaa7-d72de1bf9233', 'version': 2, 'outline': [[-116.9388121, 44.2166467], [-116.9389513, 44.2165743], [-116.938718, 44.2163436], [-116.9385787, 44.216416], [-116.9388121, 44.2166467]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b4a5587f153c5dc0a6a43d14bb1b4640598231c7173c5dc0b9d3e7b4b81b4640a88aa9f4133c5dc07659a725b11b4640384e65ac113c5dc0632afd84b31b4640b4a5587f153c5dc0a6a43d14bb1b4640",-116.938765025,44.21649515)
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
    s.walls(-15.8,15.8,-6.8,6.8,0,6.4)
    s.roof_hip(-15.8,15.8,-6.8,6.8,6.4,9.2,5.5,over=0.55)
    s.walls(-15.8,-9,-8.2,-6.8,0,6.4); s.walls(9,15.8,-8.2,-6.8,0,6.4)
    s.roof_hip(-15.8,-9,-8.2,-4,6.4,8.6,2.2,over=0.4)
    s.roof_hip(9,15.8,-8.2,-4,6.4,8.6,2.2,over=0.4)
    s.box(-15.8,15.8,-6.8,6.8,0,1.5,mat='trim')

    winS(0,1.6,1.5,4.2,'door')
    for u in (-5.5,-3.8,3.8,5.5): winS(u,0.95,2.2,4.6); winS(u,0.95,0.4,1.4)
    for u in (-12.4,12.4): winS(u,0.95,0.4,1.4,v=-8.2)
    for v in (-3.5,0,3.5):
     winE(v,1.15,2.0,5.2); winW(v,1.15,2.0,5.2)
    for u in (-11,-6,0,6,11): winN(u,1.15,2.0,5.2)

    s.roof_gable(-3.2,3.2,-9.6,-6.8,5.4,6.9,axis='v',over=0.35)
    for u in (-2.7,-0.9,0.9,2.7): s.column(u,-9.3,1.5,5.45,0.2)
    s.steps(((-3.2,-9.6),(3.2,-9.6)),0.5,w=3.4,top=1.5,n=7)
    s.cyl(0,0,1.95,8.35,10.65,mat='trim',seg=8)
    s.cone(0,0,2.35,10.65,12.2,mat='roof',seg=8)
    s.chimney(6,3.5,7.8,10.0,0.85)
    s.band(-15.8,15.8,-6.8,6.8,1.5,1.75,mat='trim',off=0.08)

    # stage-5: projecting classroom wings, pediment/Tuscan portico, cupola, stairs
    for u in (-12.4,12.4): winS(u,2.7,2.0,5.3,v=-8.2)
    for u in (-14.6,-10.2,10.2,14.6): winS(u,0.95,2.0,5.3,v=-8.2)
    for v in (-4.8,4.8): winE(v,1.5,2.0,5.3); winW(v,1.5,2.0,5.3)
    for u in (-13.5,-8.5,-3,3,8.5,13.5): winN(u,1.5,2.0,5.3)
    s.box(-3.35,3.35,-9.75,-6.7,5.12,5.45,mat='trim')
    s.box(-2.5,2.5,-9.7,-6.75,0,1.5,mat='trim')
    s.box(-2.75,-2.45,-9.7,-6.8,0,1.85,mat='wall'); s.box(2.45,2.75,-9.7,-6.8,0,1.85,mat='wall')
    winS(0,0.85,8.85,10.25,v=-1.95); winN(0,0.85,8.85,10.25,v=1.95); winE(0,0.85,8.85,10.25,u=1.95); winW(0,0.85,8.85,10.25,u=-1.95)
    s.band(-15.8,15.8,-6.8,6.8,5.95,6.4,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.6m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
