#!/usr/bin/env python3
"""Weiser Oregon Short Line Railroad Depot (07000006), One State St., Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1906 1.5-story brick depot 98x26 ft, pressed-brick common bond, cast-stone trim/quoins/belt courses, steep flared hipped asphalt roof, north facade State St, south tracks, 4 bays, central raised half-story tower-like cross-gabled entry bay with keystone arch/fanlight, bay windows flanking entry, east freight bay dropped flared hip, double freight doors, 1/1 sash, ornate brick chimney west of tower, dormers removed (not modelled). Photos north/south.
MATCH: Rejected nearest 4d78a3b0 54m2 shed (wrong building). Chosen d9498594 10.7m 29.4m long =98ft documented; depth merged with platform/canopy, historic 26ft depth inset v2..10, platform demoted to canopy.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -21.2deg, footprint 29.4x17.9m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="07000006"; NAME='Weiser Oregon Short Line Railroad Depot'; GERS="d9498594-8be2-4d21-bfe3-7dfddb67e16a"
ANG=-21.2; EAVE=4.8; TOTAL=8.6
MU0=-13.5; MU1=15.9; MV0=2; MV1=10; W=MU1-MU0; D=MV1-MV0
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-116.97205338333333,44.24582216666667)
FOOTPRINTS=[{'gersId': 'd9498594-8be2-4d21-bfe3-7dfddb67e16a', 'version': 1, 'outline': [[-116.9721272, 44.2457918], [-116.9721066, 44.2458294], [-116.9720575, 44.2458156], [-116.9720769, 44.24578], [-116.9719103, 44.2457334], [-116.9718909, 44.245769], [-116.9718721, 44.2457637], [-116.9718102, 44.245877], [-116.9721528, 44.2459729], [-116.9722146, 44.2458596], [-116.9722005, 44.2458556], [-116.972221, 44.245818], [-116.9721272, 44.2457918]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000055e30055373e5dc0ff4f0f1b761f464073ce99fe363e5dc099b27856771f46403815a930363e5dc05e6cb5e2761f46409dac0782363e5dc0650113b8751f4640514942c7333e5dc077442a31741f4640ecb1e375333e5dc071afcc5b751f464045590927333e5dc0a005572f751f4640d4ba6823323e5dc057ebc4e5781f4640c0ad60c0373e5dc0e4993c0a7c1f464066ec95c3383e5dc02eb4ce53781f4640e9297288383e5dc0ecc44032781f464001df6dde383e5dc05262d7f6761f464055e30055373e5dc0ff4f0f1b761f4640",-116.97205338333333,44.24582216666667)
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
    s.walls(-13.5,7,2,10,0,4.8)
    s.roof_hip(-13.5,7,2,10,4.8,7.6,4.5,over=0.55)  # steep flared hip
    s.walls(7,15.9,2,10,0,4.4)  # east freight bay, dropped hip
    s.roof_hip(7,15.9,2,10,4.4,6.5,3.0,over=0.55)
    s.walls(-3.6,0.1,2,10.8,0,6.0)  # central tower-like entry bay, slimmed
    s.roof_gable(-3.6,0.1,2,10.8,6.0,7.9,axis='v',over=0.5)
    # south platform + narrow canopy on brackets (not a swamping slab)
    s.box(-13.5,15.9,0.1,2.0,0,0.28,mat='roof')
    s.roof_shed_v(-13.5,15.9,0.75,2.0,3.35,3.85,over=0.15)
    for u in (-12,-8,-4,0,4,8,12,15): s.column(u,0.9,0.28,3.37,0.09)
    s.band(-13.5,15.9,2,10,0.25,0.5,mat='trim',off=0.09)
    s.band(-13.5,15.9,2,10,1.15,1.38,mat='trim',off=0.08)
    s.band(-13.5,15.9,2,10,3.85,4.08,mat='trim',off=0.08)
    for u in (-13.5,-3.6,0.1,7,15.9):
        for hh in (0.55,1.7,2.85): s.box(u-0.22,u+0.22,9.86,10.14,hh,hh+0.5,mat='trim')
    # north entry: keystone arch + fanlight, paired dormer sash above
    winN(-1.75,1.4,0.2,3.2,'arch',v=10.8)
    winN(-1.75,1.35,4.35,5.85,'arch',v=10.8)
    s.dormer(-1.75,10.55,'N',5.95,w=1.7,h=1.25,depth=1.7)
    for u in (-11,-8.5,4,6): winN(u,1.0,1.2,3.6)
    for u in (-7.5,3.5):  # bay windows flanking entry
        s.box(u-1.25,u+1.25,10,10.85,0.7,4.0,mat='wall')
        winN(u,1.1,1.15,3.65,v=10.85); winN(u-1.0,0.65,1.15,3.65,v=10.5); winN(u+1.0,0.65,1.15,3.65,v=10.5)
    # freight bay: plain panel double doors with transom, sash flanking
    def _freight(u,vv):
        sgn=1 if vv>6 else -1
        s.box(u-1.15,u+1.15,vv-0.06,vv+0.06,0.15,3.35,mat='trim')
        for du in (-0.55,0.55):
            s.box(u+du-0.5,u+du+0.5,vv+sgn*0.05-0.06,vv+sgn*0.05+0.06,0.2,2.75,mat='wall')
        winN(u,1.7,2.85,3.3,v=vv+sgn*0.08) if sgn>0 else winS(u,1.7,2.85,3.3,v=vv+sgn*0.08)
    _freight(11.6,10.0); _freight(11.6,2.0)
    winN(8.7,0.95,0.2,2.9,'door'); winN(14.5,0.95,1.2,3.5); winN(9.6,0.9,1.2,3.5)
    for u in (-11,-7,3,8,14.5): winS(u,0.95,1.2,3.5)
    winS(-1.75,1.2,0.2,3.0,'door')
    s.box(15.84,15.96,5.35,6.65,0.15,3.3,mat='trim'); s.box(15.9,16.02,5.45,6.55,0.2,2.75,mat='wall'); winE(6,0.95,2.85,3.25,u=16.0); winW(6,0.95,1.2,3.5)
    s.chimney(-5.8,6,5.8,8.6,0.85)
    s.steps(((-4.2,10.8),(0.7,10.8)),0.5,w=2.6,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 8.6m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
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
