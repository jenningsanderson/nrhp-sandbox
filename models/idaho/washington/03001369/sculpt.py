#!/usr/bin/env python3
"""Wilson House (03001369), 75 N 5th St., Cambridge, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). 1903 1.5-story wood-frame Queen Anne, 28x54 ft, hipped roof flared eaves + secondary hip, front NW balanced asymmetry, stone foundation, weatherboards, open gable over porch with verge ornament, spindlework porch turned posts, polygonal bay tent roof adjacent, dormers 2 SW +1 NE hipped, 1/1 sash, two corbelled brick chimneys, side/back porches. Photos NW/east.
MATCH: Nearest 43fdad7d 7.3m <=25m matching-road (N 5th) assumptive flagged; 11.7x14.2m L footprint, documented 28ft width inset, length incl porch/bay.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -41.3deg, footprint 11.7x14.2m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="03001369"; NAME='Wilson House'; GERS="43fdad7d-5989-4e0a-a810-ae71b4017cf7"
ANG=-41.3; EAVE=3.9; TOTAL=7.0
MU0=-4.6; MU1=7.1; MV0=-4.3; MV1=4.3; W=MU1-MU0; D=MV1-MV0
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="wood"
ANCHOR=(-116.68167094285715,44.575884200000004)
FOOTPRINTS=[{'gersId': '43fdad7d-5989-4e0a-a810-ae71b4017cf7', 'version': 1, 'outline': [[-116.6816592, 44.575955], [-116.681727, 44.5759004], [-116.6817783, 44.5758591], [-116.6816682, 44.5757896], [-116.6815866, 44.5758552], [-116.6816574, 44.5759], [-116.6816199, 44.5759301], [-116.6816592, 44.575955]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000001fc1e84da02b5dc0dd7bb8e4b84946403673486aa12b5dc06de0b31ab7494640d7677341a22b5dc050cd40c0b5494640496ea873a02b5dc03fb03e79b34946401419671d9f2b5dc0a39d899fb5494640e4045c46a02b5dc019e25817b749464061b312a99f2b5dc01924d813b84946401fc1e84da02b5dc0dd7bb8e4b8494640",-116.68167094285715,44.575884200000004)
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
    s.walls(-4.6,7.1,-4.3,4.3,0,3.9)
    s.roof_hip(-4.6,7.1,-4.3,4.3,3.9,6.9,3.6,over=0.75)
    s.cyl(-4.6,2.6,1.9,0,3.9,mat='wall',seg=8)
    s.cone(-4.6,2.6,2.3,3.9,5.5,mat='roof',seg=8)
    s.box(-6.8,-4.6,-4.3,0.8,0,0.5,mat='trim')
    s.roof_shed_u(-6.8,-4.6,-4.3,0.8,3.3,3.7,over=0.3)

    winW(-2.0,1.1,0.5,2.8,'door'); winW(2.6,1.1,1.0,3.2)
    for u in (-2,1.5,5): winS(u,0.95,1.0,3.0); winN(u,0.95,1.0,3.0)
    winE(0,0.95,1.0,3.0)

    for v in (-4.0,-1.8,0.5): s.column(-6.55,v,0.5,3.35,0.11)
    s.roof_gable(-6.9,-4.4,-3.4,-0.4,3.7,5.0,axis='u',over=0.25)
    s.dormer(0,-3.85,'S',3.7,w=1.1,h=1.2,depth=1.4)
    s.dormer(4,-3.85,'S',3.7,w=1.1,h=1.2,depth=1.4)
    s.dormer(1.5,3.85,'N',3.7,w=1.1,h=1.2,depth=1.4)
    s.chimney(0.5,0,6.2,8.3,0.7); s.chimney(4.5,0,6.2,8.3,0.7)
    s.band(-4.6,7.1,-4.3,4.3,0,0.6,mat='trim',off=0.07)

    # stage-5: low flared hip, spindlework porch, polygonal bay sash, hipped dormers
    s.band(-4.6,7.1,-4.3,4.3,3.72,3.98,mat='trim',off=0.18)
    s.rail(((-6.55,-4.0),(-6.55,-0.2)),0.55,1.45,n=14); s.rail(((-6.55,-4.0),(-4.7,-4.0)),0.55,1.45,n=7)
    for v in (-4.0,-1.8,0.5): s.box(-6.75,-6.35,v-0.2,v+0.2,2.75,3.3,mat='trim')
    for v in (1.55,2.6,3.65): winW(v,0.85,1.0,3.05,u=-6.35)
    for u in (-3.2,0.2,3.4,6.0): winS(u,0.95,1.0,3.05); winN(u,0.95,1.0,3.05)
    for v in (-2.6,0.4): winE(v,0.95,1.0,3.05)
    for u,v in ((0,-3.85),(4,-3.85),(1.5,3.85)): s.pyramid(u,v,0.85,0.85,5.35,6.1,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.6m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
