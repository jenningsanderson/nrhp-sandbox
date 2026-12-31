#!/usr/bin/env python3
"""Quinn Apartments (85000057), 580 W. Clark St., Pocatello, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1913 2.5-story brick Second Renaissance Revival apartments, rectangular, 3 bays south facade with projecting central bay/entrance up half-story steps, 8 bays east/west, corbelled brick cornice south/east, 1/1 sash (3 per side bay south, mostly 2 per bay sides), raised concrete foundation, wood rear stair addition north. Photos east/south/north: flat parapet, light basement.
MATCH: Point-in-footprint d5f66c71 score90, 38.5x15.0m; clear margin.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -49.7deg, footprint 38.5x15.0m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="85000057"; NAME='Quinn Apartments'; GERS="d5f66c71-6d26-4d27-8f23-5d132173eacb"
ANG=-49.7; EAVE=9.8; TOTAL=10.7
MU0=-19.2; MU1=19.3; MV0=-7.5; MV1=7.5; W=MU1-MU0; D=MV1-MV0
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.45437185,42.861338575)
FOOTPRINTS=[{'gersId': 'd5f66c71-6d26-4d27-8f23-5d132173eacb', 'version': 2, 'outline': [[-112.4544539, 42.8615148], [-112.454594, 42.8614276], [-112.4542903, 42.8611623], [-112.4541492, 42.8612496], [-112.4544539, 42.8615148]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008a82cfc5151d5cc08f82f11d466e45404dbd6e11181d5cc096ef7442436e4540f6589f17131d5cc02986f5903a6e45404b60cec7101d5cc0b7d8486d3d6e45408a82cfc5151d5cc08f82f11d466e4540",-112.45437185,42.861338575)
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
    # 2.5-storey block: raised basement + two sash floors only (no attic row)
    s.walls(-19.2,19.3,-7.5,7.5,0,9.8)
    s.box(-19.35,19.45,-7.65,7.65,9.8,10.05,mat='roof')
    s.walls(19.3,20.1,-2.6,2.6,0,9.8)  # projecting central (south) bay
    s.box(-19.2,19.3,-7.5,7.5,0,1.6,mat='trim')  # raised concrete basement
    s.band(-19.2,19.3,-7.5,7.5,9.8,10.28,mat='wall',off=0.14)  # parapet
    s.band(-19.2,19.3,-7.5,7.5,8.95,9.35,mat='wall',off=0.16)  # corbelled cornice
    s.band(-19.2,19.3,-7.5,7.5,1.6,1.85,mat='trim',off=0.07)
    # south facade: 3 sash per side bay per floor; central bay two landing
    # sash only, at documented 1/1 size (not oversized slabs)
    winE(0,1.2,1.6,3.9,'door',u=20.1)
    for v in (-0.95,0.95): winE(v,0.45,1.7,3.8,u=20.1)  # sidelights
    for v in (-5.25,-4.4,-3.55,3.55,4.4,5.25):
        for h in (2.2,5.4): winE(v,0.62,h,h+1.7)
    for v in (-0.8,0.8): winE(v,0.75,4.7,6.4,u=20.1)  # stair-landing pair
    for vv in (-2.6,2.6):
        for hh in (2.2,5.4): (winS if vv<0 else winN)(19.7,0.75,hh,hh+1.7,v=vv)
    for v in (-1.05,1.05): s.column(20.35,v,1.6,4.3,0.16)
    s.box(19.9,20.55,-1.6,1.6,4.3,4.6,mat='roof')
    s.steps(((20.1,-2.6),(20.1,2.6)),0.5,w=2.2,top=1.6,n=6)
    # east/west 8 bays per text: south-end bay blank, 7th from south one
    # sash, rest two; two floors only
    for side in ('S','N'):
        for i in range(8):
            u=-16.8+i*4.8
            if i==7: continue
            dus=(0,) if i==1 else (-0.75,0.75)
            for du in dus:
                for h in (2.2,5.4):
                    (winS if side=='S' else winN)(u+du,0.85,h,h+1.7)
            (winS if side=='S' else winN)(u,0.8,0.55,1.3)  # basement sash
    # rear (north) wood stair addition face: plain panel + small sash
    for v in (-1.2,1.2):
        winW(v,0.8,2.2,3.9); winW(v,0.8,5.4,7.1)
    s.chimney(-14,0,9.8,10.7,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.8m/total 10.7m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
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
