#!/usr/bin/env python3
"""Anderson-Elwell House (82000373), 547 W. 1st St., Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). Brick/frame Queen Anne cottage square plan low hipped rear outset, porch outset offset right front, bow bay left front surmounted left-of-center gable, gabled dormer front center, side wall dormers hipped beside, red brick body cut-stone sill/foundation, segmental arches, round hall light right of entrance, shingle upper bands patterns, eave returns. Photo NE: brick lower shingle upper, porch, bow bay, steep hip/gables.
MATCH: Nearest 799e8fae 8.0m <=25m matching-road (W 1st) assumptive flagged; near-tie f92dc4b8 8.5m next door (Anderson own residence per text) noted ambiguity, nearest rule applied. Square block inset u-5..5.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -22.4deg, footprint 14.8x9.8m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="82000373"; NAME='Anderson-Elwell House'; GERS="799e8fae-9f71-45c9-b3d8-05bb3dd426b6"
ANG=-22.4; EAVE=6.2; TOTAL=10.2
MU0=-5; MU1=5; MV0=-4.9; MV1=4.9; W=MU1-MU0; D=MV1-MV0
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.42, 0.36, 0.32, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-116.971044175,44.247458574999996)
FOOTPRINTS=[{'gersId': '799e8fae-9f71-45c9-b3d8-05bb3dd426b6', 'version': 1, 'outline': [[-116.9711058, 44.2475249], [-116.9711532, 44.247443], [-116.9709826, 44.2473922], [-116.9709351, 44.2474742], [-116.9711058, 44.2475249]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002efdf098263e5dc00c395be5ae1f4640f859c05f273e5dc0e34f5436ac1f46400bff3394243e5dc08b24308caa1f46407742f9cc233e5dc048cd0d3cad1f46402efdf098263e5dc00c395be5ae1f4640",-116.971044175,44.247458574999996)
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
    s.walls(-5,5,-4.9,4.9,0,6.2)
    s.roof_hip(-5,5,-4.9,4.9,6.2,9.4,3.0,over=0.5)
    s.band(-5,5,-4.9,4.9,3.3,6.2,mat='roof',off=0.035)
    s.cyl(-3.4,4.9,2.0,0,3.55,mat='wall',seg=12); s.cone(-3.4,4.9,2.25,3.55,4.45,mat='roof',seg=12)
    s.walls(0.8,5,4.9,6.7,0,0.6)
    s.roof_shed_v(0.8,5,4.9,6.7,3.2,3.7,over=0.3)
    s.walls(-5,5,-6.4,-4.9,0,3.4)
    s.roof_hip(-5,5,-6.4,-4.9,3.4,4.4,1.0,over=0.3)

    winN(2.2,1.1,0.6,3.0,'door'); winN(4.0,0.85,1.2,2.9,'disc'); winN(-3.4,1.05,1.0,2.9)
    winN(-3.4,0.95,4.1,5.9); winN(1.5,0.95,4.1,5.9); winN(4.0,0.9,4.1,5.9)
    for v in (-2.5,1.5): winE(v,0.9,1.1,2.9); winE(v,0.9,4.1,5.9); winW(v,0.9,1.1,2.9)

    for u in (1.1,3.0,4.8): s.column(u,6.45,0.6,3.25,0.14)
    s.roof_gable(-5.2,-1.6,3.2,6.9,6.2,8.6,axis='v',over=0.35)
    s.dormer(0.2,4.35,'N',6.0,w=1.3,h=1.5,depth=1.6)
    s.dormer(4.45,0,'E',6.0,w=1.2,h=1.4,depth=1.5)
    s.chimney(2.5,-1,7.8,10.2,0.75)
    s.band(-5,5,-4.9,4.9,0,0.65,mat='trim',off=0.08)

    # stage-5: shingle upper band (no solid slash box), bow bay, porch, dormers
    s.band(-5,5,-4.9,4.9,3.18,3.42,mat='trim',off=0.09)
    for u in (-4.55,-3.4,-2.25): winN(u,0.9,1.0,3.05,'arch',v=6.75)
    winN(-3.4,0.95,4.05,5.95,'arch'); winN(1.5,0.95,4.05,5.95,'arch'); winN(4.0,0.9,4.05,5.95,'arch')
    for v in (-2.5,1.5): winE(v,0.9,1.05,2.95,'arch'); winE(v,0.9,4.05,5.95,'arch'); winW(v,0.9,1.05,2.95,'arch'); winW(v,0.9,4.05,5.95,'arch')
    for u in (-3.2,0.2,3.4): winS(u,0.92,1.05,2.95,'arch'); winS(u,0.92,4.05,5.95,'arch')
    s.rail(((1.1,6.45),(4.8,6.45)),0.65,1.5,n=11)
    s.dormer(0.2,-4.35,'S',6.0,w=1.3,h=1.5,depth=1.6)
    for u in (-5.05,5.05):
        for v in (-4.95,4.95): s.box(u-0.32,u+0.32,v-0.18,v+0.18,5.85,6.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 10.2m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
