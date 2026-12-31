#!/usr/bin/env python3
"""Drake, Col. C. F., House (78001104), 516 E. Main St., Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1899-1900 two-story Shingle Style, large centered octagonal tower, curving wrap porch right enclosed, centered bay beveled transom, left Queen Anne window + inset sleeping porch jerkinhead, east/west gable spindle ornaments, oak door, clapboard first story shingles above two patterns, rear addition. Photo front south: conical tower roof ball finial, porch/bay right, sleeping porch left.
MATCH: Nearest 7f6aeaa8 13.9m <=25m matching-road (E Main) assumptive flagged; 11.2x11.7m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, footprint 11.2x11.7m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="78001104"; NAME='Drake, Col. C. F., House'; GERS="7f6aeaa8-910c-40ff-827d-11bd36cbc433"
ANG=0; EAVE=6.4; TOTAL=11.2
MU0=-5.6; MU1=5.6; MV0=-4.2; MV1=5.8; W=MU1-MU0; D=MV1-MV0
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="wood"
ANCHOR=(-116.9604222375,44.246623712499996)
FOOTPRINTS=[{'gersId': '7f6aeaa8-910c-40ff-827d-11bd36cbc433', 'version': 1, 'outline': [[-116.9603713, 44.2465637], [-116.9603711, 44.246606], [-116.960371, 44.2466387], [-116.9603709, 44.2466698], [-116.9604355, 44.2466699], [-116.9604356, 44.2466388], [-116.9605111, 44.2466389], [-116.9605114, 44.2465639], [-116.9603713, 44.2465637]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000017612fb9763d5dc0bdf039668f1f464082a158b8763d5dc0aa7f10c9901f4640b741edb7763d5dc0c7365fdb911f4640ede181b7763d5dc097f441e0921f4640b79a75c6773d5dc02cb418e1921f464081fae0c6773d5dc05cf635dc911f46407b7c8c03793d5dc0f1b50cdd911f4640da9bce04793d5dc0e66fe7678f1f464017612fb9763d5dc0bdf039668f1f4640",-116.9604222375,44.246623712499996)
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
    s.walls(-5.6,5.6,-4.2,5.8,0,6.4)
    s.roof_gable(-5.6,5.6,-4.2,5.8,6.4,9.0,axis='u',over=0.45)
    s.cyl(0,-4.2,2.35,0,8.6,mat='wall',seg=8)
    s.cone(0,-4.2,2.8,8.6,11.4,mat='roof',seg=8)
    s.walls(1.8,5.6,-5.9,-4.2,0,3.1)
    s.roof_hip(1.8,5.6,-5.9,-4.2,3.1,4.1,1.2,over=0.3)
    s.walls(-5.6,-2.2,-5.6,-4.2,0,3.1)
    s.roof_shed_v(-5.6,-2.2,-5.6,-4.2,3.0,3.6,over=0.25)

    winS(2.6,1.1,0.3,2.7,'door'); winS(4.6,0.95,1.0,2.7); winS(-4.0,1.05,1.0,2.8)
    winS(0,1.05,4.3,6.1); winS(-4.0,1.05,4.0,5.9); winS(3.8,0.95,4.0,5.9)
    for v in (-1,2.5): winE(v,0.9,1.1,2.8); winE(v,0.9,4.0,5.8); winW(v,0.9,1.1,2.8)

    s.cyl(0,-4.2,0.16,11.0,11.45,mat='trim',seg=8)
    s.band(-5.6,5.6,-4.2,5.8,3.15,3.45,mat='trim',off=0.08)
    s.steps(((1.8,-5.9),(5.6,-5.9)),0.25,w=1.8,top=0.4,n=2)

    # stage-5: centred octagonal tower sash, curving wrap porch, sleeping porch
    winS(0,1.1,1.0,3.0,v=-6.5); winS(0,1.1,4.25,6.35,v=-6.5); winS(0,0.9,6.9,8.25,v=-6.5)
    for u in (-1.65,1.65): winS(u,0.85,1.0,3.0,v=-5.95); winS(u,0.85,4.25,6.35,v=-5.95)
    s.cyl(3.7,-4.4,2.05,0,0.5,mat='trim',seg=14); s.cone(3.7,-4.4,2.35,3.15,4.15,mat='roof',seg=14)
    for u,v in ((2.0,-5.9),(3.7,-6.35),(5.4,-5.9),(5.65,-4.2)): s.column(u,v,0.5,3.2,0.13)
    s.rail(((2.0,-5.9),(5.4,-5.9)),0.55,1.45,n=12)
    winS(3.7,1.7,1.0,2.85,v=-6.35); winE(-4.4,1.4,1.0,2.85,u=5.7)
    winS(-4.0,1.65,0.95,3.0,v=-5.6); winS(-4.0,1.2,4.0,5.95,v=-4.2)
    s.roof_gable(-5.7,-2.1,-5.7,-4.1,3.55,4.75,axis='u',over=0.25)
    s.pyramid(-5.45,-4.9,0.55,0.8,3.55,4.45,mat='roof')
    for v in (-1,2.5): winW(v,0.9,4.0,5.8)
    for u in (-4.5,0,4.5): winN(u,0.95,1.1,2.9); winN(u,0.95,4.0,5.85)
    for u in (-5.62,5.62):
        for dv in (-0.7,0,0.7): s.box(u-0.07,u+0.07,0.8+dv-0.08,0.8+dv+0.08,6.55,7.85,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 11.2m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
