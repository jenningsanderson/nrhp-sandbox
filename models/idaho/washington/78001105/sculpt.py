#!/usr/bin/env python3
"""Galloway, Thomas C., House (78001105), 1120 E. 2nd St., Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1900 two-story brick late Queen Anne/Colonial, central five-sided dormer octagonal peak, Doric columned balustraded porch west facade (footprint porch strip north), two-story bay south corner mock tower peaked roof, beveled leaded transoms west + north bay, oval-window oak door, south side entry porch + sleeping porch, dormers pair north/south, hip roof. Photo NW: brick, porch, tower bay, dormers, chimney.
MATCH: Point-in-footprint e2826556 score90, 18.2x15.0m; main block + porch strip as footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.3deg, footprint 18.2x15.0m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="78001105"; NAME='Galloway, Thomas C., House'; GERS="e2826556-24bf-49de-b56b-39843b264557"
ANG=0.3; EAVE=6.6; TOTAL=11.4
MU0=-6.6; MU1=11.6; MV0=-10.4; MV1=2.9; W=MU1-MU0; D=MV1-MV0
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-116.96661615,44.252706475)
FOOTPRINTS=[{'gersId': 'e2826556-24bf-49de-b56b-39843b264557', 'version': 2, 'outline': [[-116.9666754, 44.2527481], [-116.9666752, 44.2527323], [-116.9666991, 44.2527322], [-116.9666981, 44.2526122], [-116.9664696, 44.2526131], [-116.9664705, 44.2527331], [-116.9666206, 44.2527325], [-116.9666207, 44.2527483], [-116.9666754, 44.2527481]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000041367f02de3d5dc025d0bb0c5a204640ac76a801de3d5dc04992318859204640a6e4e665de3d5dc0b4d25a8759204640be26b561de3d5dc00ac9b8985520464001254fa3da3d5dc0458545a0552046401f8315a7da3d5dc0f08ee78e59204640f428a61cdd3d5dc07311df8959204640bf88111ddd3d5dc04f4f690e5a20464041367f02de3d5dc025d0bb0c5a204640",-116.96661615,44.252706475)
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
    s.walls(-6.6,11.6,-10.4,2.9,0,6.6)
    s.roof_hip(-6.6,11.6,-10.4,2.9,6.6,10.2,5.0,over=0.55)
    s.box(-6.6,8.5,2.9,4.6,0,0.6,mat='trim')
    s.roof_shed_v(-6.6,8.5,2.9,4.6,3.5,3.9,over=0.3)
    s.cyl(9.8,-8.6,2.2,0,7.6,mat='wall',seg=8)
    s.cone(9.8,-8.6,2.65,7.6,10.6,mat='roof',seg=8)

    winN(0,1.2,0.6,3.0,'door')
    for u in (-4.5,-1.8,2.5,5.5,8): winN(u,0.95,1.1,3.0); winN(u,0.95,4.1,6.0)
    for v in (-7,-3.5,0): winW(v,0.95,1.1,3.0); winW(v,0.95,4.1,6.0)
    for u in (-3,1,5): winS(u,0.95,1.1,3.0); winS(u,0.95,4.1,6.0)

    for u in (-6.2,-3,0.5,4,8.1): s.column(u,4.35,0.6,3.55,0.15)
    s.dormer(-2,2.35,'N',6.3,w=1.4,h=1.5,depth=1.7)
    s.dormer(4,2.35,'N',6.3,w=1.4,h=1.5,depth=1.7)
    s.dormer(0,-9.85,'S',6.3,w=1.4,h=1.5,depth=1.7)
    s.chimney(-3,-4,8.2,11.0,0.85)
    s.band(-6.6,11.6,-10.4,2.9,0,0.7,mat='trim',off=0.07)

    # stage-5: five-sided central dormer/octagonal peak, mock-tower bay sash,
    # Doric balustraded porch
    s.cyl(0,1.7,1.75,6.25,8.25,mat='wall',seg=5); s.cone(0,1.7,2.05,8.25,9.95,mat='roof',seg=8)
    winN(0,1.05,6.55,8.05,v=3.35); winN(-1.35,0.75,6.55,8.05,v=2.95); winN(1.35,0.75,6.55,8.05,v=2.95)
    winS(9.8,1.1,1.1,3.05,v=-10.75); winS(9.8,1.1,4.1,6.05,v=-10.75)
    winE(-8.6,1.1,1.1,3.05,u=11.95); winE(-8.6,1.1,4.1,6.05,u=11.95)
    s.rail(((-6.2,4.35),(8.1,4.35)),0.65,1.55,n=24); s.rail(((-6.2,4.35),(-6.2,2.95)),0.65,1.55,n=5)
    s.box(-6.7,8.6,2.85,4.7,3.42,3.72,mat='trim')
    for v in (-7,-3.5,0): winE(v,0.95,1.1,3.0); winE(v,0.95,4.1,6.0)
    for u in (-4.5,-1,2.5,6): winS(u,0.95,4.1,6.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 11.4m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
