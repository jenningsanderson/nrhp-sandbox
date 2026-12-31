#!/usr/bin/env python3
"""Knights of Pythias Lodge Hall (76000683), 30 E. Idaho St., Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1904 Pythian Castle, two-story 32x100 ft cut-stone, faces south, first-floor store plate glass + glass door east corner, 3 stone columns Romanesque arches, stone band, large centered stained-glass window corbelled Tudor arch flanked double-hung Tudor arches, 4 cylindrical pilasters, interior pair miniature towers flagstaffs, crenellated battlements, sculptured stone. Photo looking north.
MATCH: Score37.7, 2.3m, but 951m2 merged Zions Bank block; historic 32x100ft inset v-4.9..4.9 u-17.8..12.7 from south front, bank demoted/not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 68deg, footprint 35.6x26.8m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="76000683"; NAME='Knights of Pythias Lodge Hall'; GERS="70735665-9cfd-4707-9dc4-4a3a86fb1690"
ANG=68; EAVE=9.2; TOTAL=11.4
MU0=-17.8; MU1=12.7; MV0=-4.9; MV1=4.9; W=MU1-MU0; D=MV1-MV0
WALL=[0.62, 0.54, 0.44, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.13, 0.19, 0.30, 1]; TEXTURE="stone"
ANCHOR=(-116.9692013,44.2464199)
FOOTPRINTS=[{'gersId': '70735665-9cfd-4707-9dc4-4a3a86fb1690', 'version': 3, 'outline': [[-116.9691283, 44.2462263], [-116.9689617, 44.2465236], [-116.9692743, 44.2466135], [-116.9694409, 44.2463162], [-116.9691283, 44.2462263]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003288b432063e5dc021f5e857841f4640e624ef77033e5dc09ad8d7158e1f46409cd61297083e5dc045a0fa07911f4640e839d8510b3e5dc0cdbc0b4a871f46403288b432063e5dc021f5e857841f4640",-116.9692013,44.2464199)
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
    s.walls(-17.8,12.7,-4.9,4.9,0,9.2)
    s.box(-18.0,12.9,-5.1,5.1,9.2,9.7,mat='roof')

    winW(-2.45,2.7,0.4,4.05,'arch'); winW(1.15,2.1,0.4,4.05,'arch'); winW(3.95,1.05,0.2,3.6,'door')
    winW(0,2.65,4.95,8.65,'arch'); winW(-3.55,1.05,5.35,8.15,'arch'); winW(3.55,1.05,5.35,8.15,'arch')

    for v in (-4.9,-1.7,1.7,4.9): s.cyl(-17.9,v,0.42,0,9.7,mat='wall',seg=10)
    for v in (-1.7,1.7):
     s.cyl(-17.9,v,0.62,9.7,11.4,mat='wall',seg=10)
     s.cyl(-17.9,v,0.05,11.4,15.5,mat='roof',seg=6)
    for i in range(7): s.box(-18.05,-17.65,-4.9+i*1.45,-4.25+i*1.45,9.7,10.35,mat='wall')
    s.band(-17.8,12.7,-4.9,4.9,4.35,4.75,mat='trim',off=0.1)

    # stage-5: castle front enlarged, Romanesque storefront, battlements all round;
    # long sides left plain stone (no invented sash)
    for v in (-4.35,-0.85,2.45): s.cyl(-17.95,v,0.34,0,4.35,mat='trim',seg=12)
    s.box(-18.12,-17.72,-4.95,4.95,4.3,4.72,mat='trim')
    for v in (-4.9,-1.7,1.7,4.9): s.cyl(-17.9,v,0.46,4.7,9.75,mat='wall',seg=12)
    for i in range(18):
        u=-17.2+i*1.68; s.box(u-0.42,u+0.42,-5.18,-4.82,9.65,10.3,mat='wall'); s.box(u-0.42,u+0.42,4.82,5.18,9.65,10.3,mat='wall')
    for i in range(6): s.box(12.55,12.95,-4.6+i*1.75,-3.85+i*1.75,9.65,10.3,mat='wall')
    s.band(-17.8,12.7,-4.9,4.9,8.85,9.2,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 11.4m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
