#!/usr/bin/env python3
"""Woolley Apartments (85003425), 303 N. Hayes Ave., Pocatello, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). Four-story brick Prairie/Craftsman apartments, east front 5 bays (recessed 2nd/4th single 4/1, 1st/5th triple 6/1, center entrance sidelights/transom, stair windows), north/south 14 bays with six projecting wood bays alternating recessed, wide entablature + sheet-metal cornice, concrete foundation. Photos NW: flat parapet, projecting bay towers.
MATCH: Point-in-footprint 15c0e1e4 score90, 44.4x23.9m complex polygon; modelled as main block with projecting side bays, not overscaled slab.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 39.2deg, footprint 44.4x23.9m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="85003425"; NAME='Woolley Apartments'; GERS="15c0e1e4-e651-435c-8282-6e3c01759543"
ANG=39.2; EAVE=13.2; TOTAL=13.6
MU0=-21.2; MU1=23.2; MV0=-11.5; MV1=11.5; W=MU1-MU0; D=MV1-MV0
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.45589403333334,42.861600833333334)
FOOTPRINTS=[{'gersId': '15c0e1e4-e651-435c-8282-6e3c01759543', 'version': 1, 'outline': [[-112.4559791, 42.8614598], [-112.4557096, 42.861622], [-112.4556832, 42.8615985], [-112.4555876, 42.861656], [-112.4557658, 42.861815], [-112.4558546, 42.8617615], [-112.4558325, 42.8617418], [-112.4560932, 42.8615848], [-112.4561043, 42.8615946], [-112.456175, 42.8615521], [-112.4559994, 42.8613953], [-112.4559441, 42.8614286], [-112.4559791, 42.8614598]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000358af6c22e1d5cc0cbe89150446e45404a1e99582a1d5cc0cec133a1496e45408b55dee9291d5cc02ee411dc486e4540a49de458281d5cc07b336abe4a6e4540a86851442b1d5cc0e31934f44f6e4540cbaec5b82c1d5cc0d8b969334e6e45400dfd135c2c1d5cc04f4c288e4d6e4540647b88a1301d5cc0885d2569486e4540290417d0301d5cc081b45abb486e45402e90a0f8311d5cc06aa6d656476e4540b87f1b182f1d5cc0cc368133426e4540779329302e1d5cc0676bd84a436e4540358af6c22e1d5cc0cbe89150446e4540",-112.45589403333334,42.861600833333334)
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
    s.walls(-21.2,23.2,-11.5,11.5,0,13.2)
    s.box(-21.4,23.4,-11.7,11.7,13.2,13.6,mat='roof')
    for i in range(6):
     u=-17.5+i*7.4
     s.walls(u-1.8,u+1.8,11.5,12.6,0,12.4); s.walls(u-1.8,u+1.8,-12.6,-11.5,0,12.4)

    winE(0,1.3,0.2,2.8,'door')
    for v in (-9.5,-8.2,-6.9,6.9,8.2,9.5,-4.2,4.2):
     for h in (1.2,4.4,7.6,10.6): winE(v,0.9,h,h+1.8)
    for h in (2.8,6.0,9.2): winE(0,0.9,h,h+1.8)
    for side in ('S','N'):
     for i in range(14):
      u=-19.5+i*3.2
      for h in (1.2,4.4,7.6,10.6):
       (winS if side=='S' else winN)(u,0.9,h,h+1.8)

    s.band(-21.2,23.2,-11.5,11.5,12.55,13.2,mat='trim',off=0.12)
    s.band(-21.2,23.2,-11.5,11.5,0,0.8,mat='trim',off=0.07)

    # stage-5: six projecting bays fenestrated, entablature/cornice, west rhythm
    s.band(-21.2,23.2,-11.5,11.5,13.2,13.75,mat='wall',off=0.16)
    s.band(-21.2,23.2,-11.5,11.5,12.15,12.55,mat='trim',off=0.2)
    for i in range(6):
        u=-17.5+i*7.4
        for h in (1.2,4.4,7.6,10.6):
            winS(u,1.35,h,h+1.85,v=-12.6); winN(u,1.35,h,h+1.85,v=12.6)
            winE(-12.05,0.8,h,h+1.85,u=u+1.8); winW(-12.05,0.8,h,h+1.85,u=u-1.8)
            winE(12.05,0.8,h,h+1.85,u=u+1.8); winW(12.05,0.8,h,h+1.85,u=u-1.8)
        s.box(u-1.95,u+1.95,-12.75,-11.4,12.4,12.85,mat='trim'); s.box(u-1.95,u+1.95,11.4,12.75,12.4,12.85,mat='trim')
    for v in (-8.5,-5.5,-2.5,0.5,3.5,6.5,9.5):
        for h in (1.2,4.4,7.6,10.6): winW(v,0.95,h,h+1.85)
    for v in (-1.3,1.3):
        for h in (1.2,4.4,7.6,10.6): winE(v,0.9,h,h+1.85)
    for u in range(-20,24,2): s.box(u-0.28,u+0.28,-11.85,-11.55,11.85,12.18,mat='trim'); s.box(u-0.28,u+0.28,11.55,11.85,11.85,12.18,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/total 13.6m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
