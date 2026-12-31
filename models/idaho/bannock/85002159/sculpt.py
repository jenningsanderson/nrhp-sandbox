#!/usr/bin/env python3
"""Rice-Packard House (85002159), 454 N. Hayes Ave., Pocatello, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). Queen Anne/Colonial Revival 1.5-story red brick, stone foundation/watertable/sills/lintels, primary roof N-S hipped north gabled south, gables east/west/north, wide eaves with returns, front (west) 3 bays, center entrance sidelights, protruding bays with leaded 1/1 windows, Palladian gable window, panel-columned front porch. Photos from west/south: steep front gable, porch across front.
MATCH: Point-in-footprint ebfa9985 score90, 15.5x12.8m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 38.5deg, footprint 15.5x12.8m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="85002159"; NAME='Rice-Packard House'; GERS="ebfa9985-d10e-44b1-a9d2-4ec253272f5b"
ANG=38.5; EAVE=4.4; TOTAL=8.7
MU0=-7.8; MU1=7.8; MV0=-6.4; MV1=6.4; W=MU1-MU0; D=MV1-MV0
WALL=[0.55, 0.26, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.45680855,42.863152299999996)
FOOTPRINTS=[{'gersId': 'ebfa9985-d10e-44b1-a9d2-4ec253272f5b', 'version': 1, 'outline': [[-112.4568334, 42.8630636], [-112.4566852, 42.8631506], [-112.4567837, 42.863241], [-112.4569319, 42.863154], [-112.4568334, 42.8630636]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001c2e28c23c1d5cc01b2f38de786e45404da48f543a1d5cc0ea4207b87b6e45402336b3f13b1d5cc07ec85bae7e6e4540f2bf4b5f3e1d5cc0afb48cd47b6e45401c2e28c23c1d5cc01b2f38de786e4540",-112.45680855,42.863152299999996)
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
    # 1.5-storey brick block; cross-gabled roof: main ridge v (gabled south,
    # hipped suggestion north via hip cap) + steep front (west) gable
    s.walls(-7.8,7.8,-6.4,6.4,0,4.4)
    s.roof_gable(-7.8,7.8,-6.4,6.4,4.4,8.0,axis='v',over=0.6)
    s.roof_gable(-8.1,-2.8,-3.9,3.9,4.4,8.3,axis='u',over=0.55)  # steep front gable
    s.band(-7.8,7.8,-6.4,6.4,0,0.7,mat='trim',off=0.07)  # stone watertable
    s.band(-7.8,7.8,-6.4,6.4,0.7,0.95,mat='trim',off=0.1)
    s.band(-7.8,7.8,-6.4,6.4,4.15,4.42,mat='trim',off=0.12)  # wide eaves
    # front porch across west: roof-material shed (no beige slab), panel columns
    s.box(-9.6,-7.8,-6.4,6.4,0,0.6,mat='wall')
    s.roof_shed_u(-9.6,-7.8,-6.4,6.4,3.15,3.65,over=0.3)
    s.box(-9.75,-9.45,-6.5,6.5,3.02,3.22,mat='trim')  # fascia only
    for v in (-6.0,-3.0,3.0,6.0):
        s.box(-9.5,-9.1,v-0.2,v+0.2,0.6,3.1,mat='trim')
    s.rail(((-9.3,-6.0),(-9.3,-1.2)),0.65,1.5,n=12)
    s.rail(((-9.3,1.2),(-9.3,6.0)),0.65,1.5,n=12)
    s.steps(((-9.6,-6.4),(-9.6,6.4)),0.5,w=2.4,top=0.6,n=3)
    # protruding front bays under porch roof line, leaded sash groups
    for vs in ((-5.4,-2.6),(2.6,5.4)):
        s.walls(-8.7,-7.8,min(vs),max(vs),0,3.35)
        s.roof_hip(-8.7,-7.8,min(vs),max(vs),3.35,4.15,0.7,over=0.25)
    for v in (3.35,4.65): winW(v,0.9,1.05,3.0,u=-8.7)
    winW(-4.0,1.15,1.05,3.0,u=-8.7)
    for v in (-5.15,-2.85): winW(v,0.7,1.05,3.0,u=-8.7)
    winW(0,1.2,0.6,2.9,'door')
    for v in (-0.95,0.95): winW(v,0.5,0.7,2.85)  # sidelights
    # Palladian seated in front gable wall (u=-7.8 plane), tall centre sash
    winW(0,1.1,4.75,6.9,u=-8.12); winW(-1.3,0.72,5.05,6.35,u=-8.12); winW(1.3,0.72,5.05,6.35,u=-8.12)
    # side/rear sash: ground floor + gable-end upper sash, no invented dormers
    for u in (-4,0,4): winS(u,0.95,1.05,2.95); winN(u,0.95,1.05,2.95)
    winS(0,0.95,4.9,6.4,v=-6.45); winN(0,0.95,4.9,6.4,v=6.45)
    for v in (-3.5,0,3.5): winE(v,0.95,1.05,2.95)
    winE(0,0.9,4.9,6.3)
    s.chimney(4.5,0,6.6,8.7,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 8.7m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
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
