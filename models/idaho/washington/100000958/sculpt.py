#!/usr/bin/env python3
"""Institute Canal Company Pump House (100000958), S. end of Fairview St. at the Galloway Canal, Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1919 one-story brick pump house 20x58 ft, variegated red brick common bond, concrete buttressed foundation/piers, medium front-gabled asphalt roof, triangular knee brackets, open eaves, east facade slat double door segmental arch + gable window, north no windows + NW door + foundation pipe arches, west 2 segmental windows + gable window, south 6 windows 3 paired sets. NPS Text PDF incl photos (Photos PDF not digitized placeholder).
MATCH: Score38.7 margin, 1.3m, 20.2x8.5m merged foundation; documented 58x20ft inset u-8.8..8.8 v-3..3.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -1.8deg, footprint 20.2x8.5m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="100000958"; NAME='Institute Canal Company Pump House'; GERS="290f27d9-3a1b-49f7-8159-a27cf5ab0c3d"
ANG=-1.8; EAVE=3.6; TOTAL=6.2
MU0=-8.8; MU1=8.8; MV0=-3; MV1=3; W=MU1-MU0; D=MV1-MV0
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.62, 0.63, 0.60, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-116.96999285000001,44.256630225)
FOOTPRINTS=[{'gersId': '290f27d9-3a1b-49f7-8159-a27cf5ab0c3d', 'version': 2, 'outline': [[-116.9701179, 44.2566713], [-116.9701213, 44.2565949], [-116.9698678, 44.2565891], [-116.9698644, 44.2566656], [-116.9701179, 44.2566713]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e9706369163e5dc031a9eb9ada204640cb29a677163e5dc003e9071ad8204640629c6450123e5dc04a8160e9d720464080e32142123e5dc00d011b6bda204640e9706369163e5dc031a9eb9ada204640",-116.96999285000001,44.256630225)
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
    s.walls(-8.8,8.8,-3,3,0,3.6)
    s.roof_gable(-8.8,8.8,-3,3,3.6,6.2,axis='u',over=0.45)
    s.box(-8.8,8.8,-3.25,3.25,0,0.9,mat='trim')

    winE(0,2.0,0.25,2.95,'door'); winE(0,0.9,4.0,5.2,'arch')
    winW(0,0.9,4.0,5.2,'arch'); winW(-1.45,0.95,1.15,2.95,'arch'); winW(1.45,0.95,1.15,2.95,'arch')
    for u in (-6.2,-4.8,-0.7,0.7,4.8,6.2): winS(u,1.0,0.95,3.0,'arch')
    winN(-7.8,1.0,0.3,2.7,'arch')

    s.brackets(((-8.8,-3.3),(8.8,-3.3)),3.6,n=10)
    s.brackets(((-8.8,3.3),(8.8,3.3)),3.6,n=10)
    for u in (-6,-2,2,6): s.cyl(u,3.45,0.32,0.15,0.85,mat='roof',seg=10)

    # stage-5: light metal roof, slat double door, buttresses/pipe arches, brackets
    for hh in (0.65,1.2,1.75,2.3): s.box(8.82,8.98,-0.95,0.95,hh,hh+0.13,mat='trim')
    for u in (-7.5,-3.8,0,3.8,7.5):
        s.box(u-0.42,u+0.42,-3.55,-3.0,0,1.15,mat='trim'); s.box(u-0.42,u+0.42,3.0,3.55,0,1.15,mat='trim')
        s.box(u-0.14,u+0.14,-3.55,-3.05,2.95,3.62,mat='trim'); s.box(u-0.14,u+0.14,3.05,3.55,2.95,3.62,mat='trim')
    for v in (-2.2,0,2.2): s.box(8.8,9.25,v-0.4,v+0.4,0,1.15,mat='trim'); s.box(-9.25,-8.8,v-0.4,v+0.4,0,1.15,mat='trim')
    for u in (-4.2,0,4.2): winN(u,1.15,0.12,0.82,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
