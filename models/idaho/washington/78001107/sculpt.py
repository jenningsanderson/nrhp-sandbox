#!/usr/bin/env python3
"""St. Agnes Catholic Church (78001107), 204 E. Liberty St., Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1911-12 brick Italianate church, bracketed corner tower west, cruciform plan, round-arch windows, south gabled portico circular stained window + round-arch window, tower bracketed hipped roof abbreviated gables + cross, each side 4 amber round-arch windows larger transept window. Photo SW: tall tower, nave gable, chimney.
MATCH: Score58.2 name-sim Saint Agnes, 5.4m, 30.5x20.2m cruciform polygon; nave+transept+tower inset.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg, footprint 30.5x20.2m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="78001107"; NAME='St. Agnes Catholic Church'; GERS="4c07eafa-9b66-4b91-967b-ab4d4d70d118"
ANG=90; EAVE=6.2; TOTAL=16.2
MU0=-12; MU1=14; MV0=-5; MV1=5; W=MU1-MU0; D=MV1-MV0
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.28, 0.18, 0.07, 1]; TEXTURE="brick"
ANCHOR=(-116.96666091666667,44.24820105)
FOOTPRINTS=[{'gersId': '4c07eafa-9b66-4b91-967b-ab4d4d70d118', 'version': 2, 'outline': [[-116.9667296, 44.2483355], [-116.9667465, 44.2483355], [-116.9667465, 44.2482418], [-116.9667296, 44.2482418], [-116.9667296, 44.248146], [-116.9667835, 44.248146], [-116.9667835, 44.2480937], [-116.9667133, 44.2480937], [-116.9667133, 44.2481206], [-116.9666668, 44.2481206], [-116.9666668, 44.2481087], [-116.9666393, 44.2481087], [-116.9666393, 44.248091], [-116.9665786, 44.248091], [-116.9665786, 44.2481087], [-116.966553, 44.2481087], [-116.966553, 44.2481206], [-116.9665302, 44.2481206], [-116.9665302, 44.2483396], [-116.9665407, 44.2483396], [-116.9665407, 44.2483668], [-116.9667199, 44.2483668], [-116.9667199, 44.2483396], [-116.9667296, 44.2483396], [-116.9667296, 44.2483355]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000cf04d4e5de3d5dc0c9772975c91f46407041b62cdf3d5dc0c9772975c91f46407041b62cdf3d5dc006402663c61f4640cf04d4e5de3d5dc006402663c61f4640cf04d4e5de3d5dc00d51853fc31f4640ffb3e6c7df3d5dc00d51853fc31f4640ffb3e6c7df3d5dc0fcebcb88c11f4640ed0676a1de3d5dc0fcebcb88c11f4640ed0676a1de3d5dc0613b736ac21f464041086ddedd3d5dc0613b736ac21f464041086ddedd3d5dc0322da006c21f4640d021156bdd3d5dc0322da006c21f4640d021156bdd3d5dc04ab72572c11f4640dd007d6cdc3d5dc04ab72572c11f4640dd007d6cdc3d5dc0322da006c21f464072361d01dc3d5dc0322da006c21f464072361d01dc3d5dc0613b736ac21f46402ae67ba1db3d5dc0613b736ac21f46402ae67ba1db3d5dc09f268e97c91f4640303086cddb3d5dc09f268e97c91f4640303086cddb3d5dc0c2b4b97bca1f46401db924bdde3d5dc0c2b4b97bca1f46401db924bdde3d5dc09f268e97c91f4640cf04d4e5de3d5dc09f268e97c91f4640cf04d4e5de3d5dc0c9772975c91f4640",-116.96666091666667,44.24820105)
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
    s.walls(-12,14,-5,5,0,6.2)
    s.roof_gable(-12,14,-5,5,6.2,10.2,axis='u',over=0.45)
    s.walls(-3,3,-9.5,9.5,0,6.2)  # transept / cruciform
    s.roof_gable(-3,3,-9.5,9.5,6.2,9.6,axis='v',over=0.45)
    s.walls(-12.5,-8.5,3.5,8.5,0,13.2)  # corner tower
    s.band(-12,14,-5,5,0,0.9,mat='trim',off=0.08)
    # enlarged gabled portico
    s.walls(-15.6,-12,-3.0,3.0,0,3.9)
    s.roof_gable(-15.7,-11.9,-3.2,3.2,3.9,5.9,axis='u',over=0.35)
    for v in (-2.7,2.7): s.column(-15.35,v,0,3.9,0.22)
    s.steps(((-15.6,-3.0),(-15.6,3.0)),0.5,w=2.8,top=0.45,n=3)
    winW(0,1.35,0.3,3.1,'arch',u=-15.6)
    winW(0,1.05,4.35,6.05,'arch')  # round-arch window, nave gable wall
    # circular stained window: true disc of stacked rows seated on nave
    # gable wall (u=-12), amber accent over trim ring; no cross/mullions
    for mat,uu,rr in (('trim',-12.04,1.22),('accent',-12.12,1.08)):
        for k in range(11):
            f=(k+0.5)/11; dz=(f-0.5)*2*rr; hw=rr*max(0.12,(1-(dz/rr)**2)**0.5)
            s.box(uu-0.07,uu+0.07,-hw,hw,7.55+dz-rr/11,7.55+dz+rr/11,mat=mat)
    for u in (-8,-5.5,6,9.5):
        winS(u,1.0,1.7,5.0,'arch'); winN(u,1.0,1.7,5.0,'arch')
    winS(0,1.45,1.45,5.85,'arch',v=-9.5); winN(0,1.45,1.45,5.85,'arch',v=9.5)
    # tower: arch sash each level + louvered belfry stage under bracketed cap
    for hh in (2.0,6.2,10.2):
        winW(6,0.9,hh,hh+2.1,'arch',u=-12.5)
        winS(-10.5,0.9,hh,hh+2.1,'arch',v=3.5); winN(-10.5,0.9,hh,hh+2.1,'arch',v=8.5)
    s.band(-12.5,-8.5,3.5,8.5,12.35,12.75,mat='trim',off=0.2)
    s.band(-12.5,-8.5,3.5,8.5,12.75,13.2,mat='wall',off=0.12)
    for u,v,f in ((-10.5,8.5,'N'),(-10.5,3.5,'S')): s.dormer(u,v,f,13.05,w=1.7,h=1.5,depth=1.6)
    s.dormer(-12.5,6.0,'W',13.05,w=1.7,h=1.5,depth=1.6)
    s.roof_hip(-12.5,-8.5,3.5,8.5,13.2,15.1,1.1,over=0.7)  # bracketed hipped cap
    s.box(-10.65,-10.35,5.85,6.15,15.1,16.2,mat='trim')  # cross
    s.box(-10.95,-10.05,5.9,6.1,15.75,16.05,mat='trim')
    for u in range(-11,14,3):
        s.box(u-0.13,u+0.13,-5.35,-4.95,5.55,6.2,mat='trim')
        s.box(u-0.13,u+0.13,4.95,5.35,5.55,6.2,mat='trim')
    s.chimney(11,-2,7.5,11.6,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 16.2m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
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
