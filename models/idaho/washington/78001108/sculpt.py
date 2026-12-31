#!/usr/bin/env python3
"""St. Luke's Episcopal Church (78001108), E. 1st and Liberty Sts., Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1892 frame Gothic parish church, inset steeple open Gothic belfry, bowed triangular stained window above gabled vestibule, each side 3 lancet stained windows, 1942 parish hall U-plan, bargeboards. Photo SW: white frame, spire, nave + hall wing triple lancets.
MATCH: Score45.9 name-sim exact St Luke's, 19.1m (point offset), chosen a08d9121; rejected St Agnes footprint. 19.1x23.7m U-plan.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.7deg, footprint 19.1x23.7m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="78001108"; NAME="St. Luke's Episcopal Church"; GERS="a08d9121-13a5-4cda-88d5-7536a654360f"
ANG=89.7; EAVE=4.8; TOTAL=15.7
MU0=-9; MU1=9; MV0=1; MV1=10; W=MU1-MU0; D=MV1-MV0
WALL=[0.78, 0.76, 0.7, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.13, 0.19, 0.30, 1]; TEXTURE="wood"
ANCHOR=(-116.96778345625,44.2481492375)
FOOTPRINTS=[{'gersId': 'a08d9121-13a5-4cda-88d5-7536a654360f', 'version': 2, 'outline': [[-116.9678171, 44.2481188], [-116.9678174, 44.2480824], [-116.9676673, 44.2480817], [-116.9676667, 44.248155], [-116.9676768, 44.2481551], [-116.9676765, 44.2481945], [-116.9676484, 44.2481944], [-116.9676481, 44.2482287], [-116.9678001, 44.2482293], [-116.9678007, 44.2481559], [-116.9678545, 44.2481561], [-116.9678542, 44.2482011], [-116.9679454, 44.2482015], [-116.9679466, 44.2480574], [-116.967858, 44.248057], [-116.9678575, 44.2481189], [-116.9678171, 44.2481188]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000009d4022b7f03d5dc0eac2595bc21f4640fc5f64b8f03d5dc04a5b012ac11f464027bad342ee3d5dc0381e2224c11f4640687b4f40ee3d5dc060ab048bc31f46404546ac6aee3d5dc0f56adb8bc31f4640e5266a69ee3d5dc006465ed6c41f4640b6018ef3ed3d5dc0728687d5c41f464057e24bf2ed3d5dc0dc3642f5c51f464032a4d46ff03d5dc059b44afac51f4640f0e25872f03d5dc09c679192c31f464055320054f13d5dc0c6e63e94c31f4640f612be52f13d5dc066aabb0dc51f4640135443d1f23d5dc0b9a81611c51f464090d14bd6f23d5dc0f1434a58c01f4640024bae62f13d5dc09e45ef54c01f46400d6c9560f13d5dc07f82305cc21f46409d4022b7f03d5dc0eac2595bc21f4640",-116.96778345625,44.2481492375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Local plain openings: seated dark accent boxes (no fan/X/star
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
    s.walls(-9,9,1,10,0,4.8)  # nave
    s.roof_gable(-9,9,1,10,4.8,8.2,axis='u',over=0.45)
    s.walls(2,8,-11,-2,0,4.4)  # 1942 parish hall (U-plan wing)
    s.roof_gable(2,8,-11,-2,4.4,7.2,axis='v',over=0.45)
    s.walls(-6,2,-11,-8.6,0,4.4)
    s.roof_gable(-6,2,-11,-8.6,4.4,6.0,axis='u',over=0.4)
    s.walls(-10.6,-9,3.2,7.8,0,3.8)  # gabled vestibule
    s.roof_gable(-10.6,-9,3.2,7.8,3.8,5.6,axis='u',over=0.35)
    s.band(-9,9,1,10,0,0.55,mat='trim',off=0.07)
    winW(5.5,1.25,0.3,2.9,'door',u=-10.6)
    s.steps(((-10.6,3.2),(-10.6,7.8)),0.5,w=2.0,top=0.4,n=2)
    for u in (-4,0,4.5): winS(u,0.95,1.35,4.15,'gothic'); winN(u,0.95,1.35,4.15,'gothic')
    for u in (-4.2,-2.2,-0.2,3.6,5.4,7.0): winS(u,0.88,1.25,4.1,'gothic',v=-11)
    for v in (-9.2,-6.5,-3.8): winE(v,0.9,1.25,4.1,'gothic',u=8)
    winS(-3,1.0,0.3,2.6,'door',v=-11)
    # bowed triangular stained window above vestibule: accent triangle over
    # trim triangle, seated on gable wall, centre mullion only
    def _tri(uu,v0,v1,h0,ha,mat):
        pts=[]
        for v,h in ((v0,h0),(v1,h0),((v0+v1)/2,ha)):
            x,y=s.T(uu,v); pts.append([x,h,-y])
        s.B.g.triangle(mat,*pts)
    _tri(-10.63,4.45,6.55,3.95,5.55,'trim')
    _tri(-10.70,4.62,6.38,4.05,5.42,'accent')
    s.box(-10.78,-10.64,5.44,5.56,4.05,5.3,mat='trim')
    # bargeboards: bold trim strips along vestibule + nave west gable edges
    def _barge(uu,v0,v1,eave,ridge):
        vm=(v0+v1)/2
        for va in (v0,v1):
            pts=[]
            for v,h in ((va,eave-0.28),(vm,ridge-0.28),(vm,ridge+0.05),(va,eave+0.05)):
                x,y=s.T(uu,v); pts.append([x,h,-y])
            s.B.g.quad('trim',*pts)
    _barge(-10.72,3.15,7.85,3.8,5.6)
    _barge(-9.12,0.95,10.05,4.8,8.2)
    # inset steeple: taller open belfry + steep spire (not squat)
    s.walls(-8.9,-6.9,4.0,7.0,4.8,9.8)
    for u,v in ((-8.85,4.1),(-8.85,6.9),(-6.95,4.1),(-6.95,6.9)): s.column(u,v,5.6,9.8,0.14)
    winS(-7.9,1.0,6.9,9.45,'gothic',v=4.0); winN(-7.9,1.0,6.9,9.45,'gothic',v=7.0)
    winW(5.5,1.0,6.9,9.45,'gothic',u=-8.9); winE(5.5,1.0,6.9,9.45,'gothic',u=-6.9)
    s.band(-8.9,-6.9,4.0,7.0,9.45,9.85,mat='trim',off=0.14)
    s.cone(-7.9,5.5,1.8,9.8,15.0,mat='roof',seg=8)
    s.cyl(-7.9,5.5,0.07,15.0,15.7,mat='trim',seg=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 15.7m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-6.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
