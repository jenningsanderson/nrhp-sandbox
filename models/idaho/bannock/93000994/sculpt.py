#!/usr/bin/env python3
"""Idaho State University Administration Building (93000994), 919 S. 8th St., Bldg. No. 10, Idaho State University, Pocatello, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1939 Art Deco Administration Building, two-story + raised basement, ~85x150 ft, symmetrical facade outset entry bay flanked wings, buff brick veneer, zigzag setbacks/outset piers triangular caps terra-cotta ornament, multiple-pane steel sash (modelled plain dark), bronze entry doors, flat asphalt roof, second-story verandas. Photos aerial/front: stepped piers, central taller bay.
MATCH: Point-in-footprint d04fe591 score90 name Administration, 35.9x45.5m incl. verandas; historic block inset u-13..13 v-20..20.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 39.8deg, footprint 35.9x45.5m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="93000994"; NAME='Idaho State University Administration Building'; GERS="d04fe591-24ea-4576-ae85-6275df15f748"
ANG=39.8; EAVE=11.0; TOTAL=12.4
MU0=-13; MU1=13; MV0=-20; MV1=20; W=MU1-MU0; D=MV1-MV0
WALL=[0.72, 0.6, 0.44, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.43368649375,42.86185455625)
FOOTPRINTS=[{'gersId': 'd04fe591-24ea-4576-ae85-6275df15f748', 'version': 3, 'outline': [[-112.4336639, 42.8616243], [-112.4334205, 42.861774], [-112.4335126, 42.8618544], [-112.4334867, 42.8618703], [-112.4334961, 42.8618786], [-112.4335154, 42.8618954], [-112.4334832, 42.8619152], [-112.4336033, 42.8620201], [-112.4336628, 42.8619835], [-112.4337814, 42.8620872], [-112.4340302, 42.8619342], [-112.4339332, 42.8618495], [-112.4339615, 42.8618321], [-112.4338794, 42.8617604], [-112.4337944, 42.8616861], [-112.4337593, 42.8617076], [-112.4336639, 42.8616243]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000002cfd3a26c11b5cc02ef87eb4496e45409f3a5629bd1b5cc08445459c4e6e4540dad9a1abbe1b5cc0f4f4b63e516e454010f0ff3ebe1b5cc065f217c4516e4540631c6d66be1b5cc0a60fb809526e4540fe5360b7be1b5cc053c9a596526e454063d75130be1b5cc070f6bd3c536e4540033c0e28c01b5cc051ffb4ac566e454079df9d21c11b5cc08718af79556e45403da70f13c31b5cc06d2695df586e45407c9e9a26c71b5cc0e72620dc536e454083a9c18fc51b5cc077499c15516e4540478e7406c61b5cc04e12a683506e45401e5a1aaec41b5cc0737e2f2a4e6e4540074c9649c31b5cc07a75e9ba4b6e45407ff55db6c21b5cc07a5b446f4c6e45402cfd3a26c11b5cc02ef87eb4496e4540",-112.43368649375,42.86185455625)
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
    s.walls(-13,13,-20,20,0,11.0)
    s.box(-13.2,13.2,-20.2,20.2,11.0,11.5,mat='roof')
    s.walls(-4.5,4.5,-22.5,-20,0,12.4)
    s.box(-4.7,4.7,-22.7,-19.8,12.4,12.8,mat='trim')
    for u in (-11,-7.5,7.5,11): s.box(u-0.7,u+0.7,-20.7,-19.9,0,11.9,mat='wall')

    winS(0,1.6,0.4,3.4,'door')
    for u in (-12.1,-9.25,-5.6,-2.4,2.4,5.6,9.25,12.1):
     winS(u,1.15,1.7,4.5); winS(u,1.15,6.3,9.8)
    for v in (-16,-11,-6,-1,4,9,14,18):
     winE(v,1.05,1.6,4.2); winE(v,1.05,6.2,9.6); winW(v,1.05,1.6,4.2); winW(v,1.05,6.2,9.6)
    for u in (-8,0,8): winN(u,1.05,1.6,4.2); winN(u,1.05,6.2,9.6)

    s.band(-13,13,-20,20,10.55,11.0,mat='trim',off=0.1)
    s.band(-13,13,-20,20,0,1.1,mat='trim',off=0.08)
    s.steps(((-4.5,-22.5),(4.5,-22.5)),0.5,w=4.0,top=0.5,n=3)

    # stage-5: Art Deco piers/triangular caps, zigzag setbacks, verandas
    s.band(-13,13,-20,20,11.0,11.55,mat='wall',off=0.15)
    for u in (-11,-7.5,-3.9,3.9,7.5,11):
        s.box(u-0.62,u+0.62,-20.85,-19.9,0,12.0,mat='wall'); s.pyramid(u,-20.38,0.78,0.55,12.0,12.75,mat='trim')
        s.box(u-0.3,u+0.3,-20.95,-20.75,5.2,10.4,mat='trim')
    for i,ww in enumerate((5.2,4.3,3.4)):
        s.box(-ww,ww,-22.6,-19.9,11.6+i*0.55,12.15+i*0.55,mat='wall' if i<2 else 'trim')
    winS(0,2.2,0.35,3.6,'door',v=-22.5); winS(0,1.5,6.3,10.0,'arch',v=-22.5)
    for u0,u1 in ((-12.6,-4.8),(4.8,12.6)):
        s.box(u0,u1,-21.7,-20,5.75,6.05,mat='trim'); s.rail(((u0,-21.55),(u1,-21.55)),6.05,7.0,n=16)
        for u in (u0+0.4,(u0+u1)/2,u1-0.4): s.column(u,-21.5,0.2,5.8,0.17)
    for u in (-12.1,-9.25,-5.6,5.6,9.25,12.1): s.box(u-0.42,u+0.42,-20.18,-19.98,4.85,5.65,mat='trim')
    for u in (-10,-6,-2,2,6,10): winN(u,1.15,1.7,4.5); winN(u,1.15,6.3,9.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.4m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
