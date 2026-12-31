#!/usr/bin/env python3
"""Haas, Bernard, House (78001106), 377 E. Main St., Weiser, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1903 two-story Queen Anne, truncated hipped roof protruding gables each side, porch across north facade wraps east Tuscan columns pediments, east/west bay windows, leaded transoms, shingled gables recess ornament, aluminum siding first story. Photo NE: white shingle/clapboard, wrap porch stone piers, gables, chimney.
MATCH: Score38.4 margin, 1.6m, 15.7x24.9m incl porch/additions; historic block inset u-6..6 v-6..7, porch north/east.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.4deg, footprint 15.7x24.9m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="78001106"; NAME='Haas, Bernard, House'; GERS="a886ddab-200d-414d-961e-5a7d3d401d8f"
ANG=-0.4; EAVE=6.6; TOTAL=10.2
MU0=-6; MU1=6; MV0=-6; MV1=7; W=MU1-MU0; D=MV1-MV0
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.42, 0.38, 0.35, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="wood"
ANCHOR=(-116.96401976,44.24538086)
FOOTPRINTS=[{'gersId': 'a886ddab-200d-414d-961e-5a7d3d401d8f', 'version': 2, 'outline': [[-116.9641006, 44.2453226], [-116.9640748, 44.2453225], [-116.9640752, 44.2452738], [-116.963948, 44.2452732], [-116.963947, 44.2453955], [-116.963903, 44.2453953], [-116.9639021, 44.245498], [-116.9640732, 44.2454988], [-116.9640739, 44.2454144], [-116.9640998, 44.2454145], [-116.9641006, 44.2453226]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000074c300d3b33d5dc01ffc1fbb661f46407539ca66b33d5dc08a3c49ba661f46409eb87768b33d5dc067c8c221651f4640dbc2f352b13d5dc0ea4aba1c651f4640f304c24eb13d5dc0f48aa71e691f46400b613596b03d5dc0ca0bfa1c691f4640ed026f92b03d5dc0e09d7c7a6c1f4640ce3c1460b33d5dc0879a32816c1f464057db0363b33d5dc0d6fb32bd691f464021c5a5cfb33d5dc06bbb09be691f464074c300d3b33d5dc01ffc1fbb661f4640",-116.96401976,44.24538086)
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
    s.walls(-6,6,-6,7,0,6.6)
    s.roof_hip(-6,6,-6,7,6.6,9.6,3.6,over=0.55)
    s.box(-2.65,2.65,-6.15,7.15,7.35,7.62,mat='roof')  # truncated hip cap
    s.box(-6,7.8,7,8.9,0,0.7,mat='trim')
    s.roof_shed_v(-6,7.8,7,8.9,3.6,4.1,over=0.3)
    s.box(6,7.8,-2,8.9,0,0.7,mat='trim')
    s.roof_shed_u(6,7.8,-2,8.9,4.1,3.6,over=0.3)
    winN(0,1.15,0.7,3.1,'door')
    for u in (-4,3.8): winN(u,1.0,1.1,3.1); winN(u,0.95,4.2,6.1)
    for v in (-3.5,4): winE(v,0.95,1.1,3.1); winE(v,0.95,4.2,6.1); winW(v,0.95,1.1,3.1); winW(v,0.95,4.2,6.1)
    for u in (-3.5,0,3.5): winS(u,0.95,1.1,3.1); winS(u,0.95,4.2,6.1)
    for u in (-5.6,-2,1.5,5,7.4): s.column(u,8.6,0.7,3.65,0.15)
    for v in (-1,2.5,6): s.column(7.5,v,0.7,3.65,0.15)
    s.roof_gable(-6.4,-3.6,6.9,9.1,4.05,5.1,axis='v',over=0.25)  # porch pediment
    s.roof_gable(6.9,9.0,-0.6,1.6,4.05,5.05,axis='u',over=0.25)
    s.chimney(1.5,1,8.4,10.2,0.8)
    # protruding gables each side, enlarged so dormer sash reads at map scale:
    # faces flush with walls, wide bodies, large plain sash seated on face
    s.dormer(0,7.0,'N',6.3,w=3.0,h=2.2,depth=2.6)
    s.dormer(0,-6.0,'S',6.3,w=3.0,h=2.2,depth=2.6)
    s.dormer(6.0,0.5,'E',6.3,w=3.0,h=2.2,depth=2.6)
    s.dormer(-6.0,0.5,'W',6.3,w=3.0,h=2.2,depth=2.6)
    winN(0,1.6,6.65,8.25,v=7.02); winS(0,1.6,6.65,8.25,v=-6.02)
    winE(0.5,1.6,6.65,8.25,u=6.02); winW(0.5,1.6,6.65,8.25,u=-6.02)
    # east/west bay windows
    s.cyl(-6,0.5,1.75,0,6.6,mat='wall',seg=12); s.cone(-6,0.5,2.05,6.6,7.9,mat='roof',seg=12)
    winW(0.5,1.05,1.1,3.15,u=-7.7); winW(0.5,1.05,4.2,6.15,u=-7.7)
    s.cyl(6,0.5,1.55,0,6.6,mat='wall',seg=12); s.cone(6,0.5,1.85,6.6,7.8,mat='roof',seg=12)
    winE(0.5,1.0,1.1,3.15,u=7.5); winE(0.5,1.0,4.2,6.15,u=7.5)
    s.rail(((-5.6,8.6),(7.4,8.6)),0.75,1.65,n=22); s.rail(((7.5,-1.5),(7.5,8.6)),0.75,1.65,n=16)
    for u in (-5.6,-2,1.5,5,7.4): s.box(u-0.34,u+0.34,8.28,8.92,0,0.75,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.2m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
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
