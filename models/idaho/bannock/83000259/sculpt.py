#!/usr/bin/env python3
"""Hyde, William A., House (83000259), 429 N. 7th St., Pocatello, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1901-07 1.5-story brick Colonial Revival, roughly square, shallow bays, 4-bay front, complex hipped roof with dormers/gabled ells, enclosed eaves, wrap front porch with pedimented gable on Tuscan columns, round-arched bay window right of door with keystones, 1/1 sash, two tall corbelled chimneys, shed dormer north. Photo from east.
MATCH: Nearest e7d5b1c5 19.9m <=25m matching-road assumptive flagged; footprint 20.5x10.4m merges porch/side extent, historic square block inset u-2..10.3, demoting overscale. Rejected 585m2 block south.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 41.4deg, footprint 20.5x10.4m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="83000259"; NAME='Hyde, William A., House'; GERS="e7d5b1c5-4e4b-4340-bdf9-41cb1695b8f8"
ANG=41.4; EAVE=4.6; TOTAL=8.3
MU0=-0.4; MU1=10.0; MV0=-5.2; MV1=5.2; W=MU1-MU0; D=MV1-MV0
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.4446005,42.869355999999996)
FOOTPRINTS=[{'gersId': 'e7d5b1c5-4e4b-4340-bdf9-41cb1695b8f8', 'version': 2, 'outline': [[-112.4447369, 42.86933], [-112.444652, 42.8692599], [-112.4444641, 42.869382], [-112.444549, 42.8694521], [-112.4447369, 42.86933]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c334c291761c5cc041b79734466f45407786a92d751c5cc0b41c8de8436f4540c06f8d19721c5cc094ddcce8476f45400c1ea67d731c5cc02178d7344a6f4540c334c291761c5cc041b79734466f4540",-112.4446005,42.869355999999996)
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
    # roughly square 1.5-storey block inset in too-big merged footprint
    s.walls(-0.4,10.0,-5.2,5.2,0,4.6)
    s.roof_hip(-0.4,10.0,-5.2,5.2,4.6,7.6,3.4,over=0.45)  # complex hip
    s.roof_gable(6.2,10.0,-5.2,-1.4,4.6,6.9,axis='u',over=0.35)  # gabled ell/bay
    s.band(-0.4,10.0,-5.2,5.2,0,0.55,mat='trim',off=0.07)  # stone foundation
    s.band(-0.4,10.0,-5.2,5.2,4.35,4.62,mat='trim',off=0.09)  # enclosed eaves
    # wrap porch east + south, pediment over front door
    s.box(10.0,11.8,-5.2,3.6,0,0.5,mat='trim')
    s.roof_shed_u(10.0,11.8,-5.2,3.6,3.45,3.05,over=0.25)
    s.box(-0.4,10.0,-7.0,-5.2,0,0.5,mat='trim')
    s.roof_shed_v(-0.4,10.0,-7.0,-5.2,3.05,3.45,over=0.25)
    for v in (-5.0,-2.2,0.6,3.4): s.column(11.55,v,0.5,3.1,0.14)
    for u in (0.2,3.4,6.6,9.6): s.column(u,-6.7,0.5,3.1,0.14)
    s.roof_gable(9.9,12.1,-0.3,2.7,3.5,4.55,axis='u',over=0.2)  # pedimented gable
    s.box(10.0,12.15,-0.4,2.8,3.38,3.56,mat='trim')
    s.rail(((11.55,-5.0),(11.55,3.4)),0.55,1.45,n=16)
    s.rail(((0.2,-6.7),(9.6,-6.7)),0.55,1.45,n=18)
    # front (east) 4 bays: door, round-arch bay right of door, two sash;
    # upper only small arch pair in bay + dormers (1.5 storey, no grid)
    winE(1.2,1.1,0.5,2.8,'door')
    s.cyl(10.0,-3.3,1.55,0,4.6,mat='wall',seg=14)
    s.cone(10.0,-3.3,1.85,4.6,5.7,mat='roof',seg=14)
    winE(-3.3,1.15,0.9,3.1,'arch',u=11.5)
    for v in (-4.15,-2.45): winE(v,0.62,3.55,4.45,'arch',u=11.35)
    s.box(11.45,11.65,-3.5,-3.1,3.1,3.5,mat='trim')  # oversize keystone
    for v in (-0.9,3.9): winE(v,0.95,1.0,2.8)
    # side/rear: sparse documented sash only, no invented grids
    for u in (1.6,7.6): winS(u,0.95,1.0,2.8); winN(u,0.95,1.0,2.8)
    winW(0,0.95,1.0,2.8); winW(-3.4,0.95,1.0,2.8)
    s.dormer(4.6,-4.9,'S',4.3,w=2.1,h=1.85,depth=1.9)
    s.dormer(3.2,4.7,'N',4.35,w=2.2,h=1.35,depth=1.8)  # shed dormer north
    s.dormer(9.7,1.2,'E',4.3,w=1.8,h=1.7,depth=1.8)
    s.chimney(1.6,1.4,6.2,8.3,0.85); s.chimney(7.8,2.4,6.2,8.3,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.3m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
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
