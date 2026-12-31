#!/usr/bin/env python3
"""L.D.S. Ward Building (99001474), 187 S. 2nd Ave., Lava Hot Springs, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-7). One-story Tudor Revival L-plan, random-coursed ashlar limestone, high concrete foundation, clipped gable cedar-shingle roof, half-timber/plaster gable panels, limestone chimney inner courtyard, Tudor-arch 12/12 sash (plain dark), east primary: chapel wing 3 dormered windows + door/steps, central gabled entry vestibule double doors/stair, flat crenelated projection, north amusement wing clipped gable 3 windows + paired attic + vent, north 4 flat windows, west/south clipped gables circular windows, rear vestibule. Photos NE/entry.
MATCH: Point-in-footprint 6d500719 score90, L polygon 24.4x27.7m modelled as its two wings.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.5deg, footprint 24.4x27.7m; historic inset/demoted additions per evidence above.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features."""
import math, sys
from pathlib import Path
REF="99001474"; NAME='L.D.S. Ward Building'; GERS="6d500719-18ab-4a99-a35b-6f22f53f6aba"
ANG=0.5; EAVE=5.6; TOTAL=9.6
MU0=-15.6; MU1=8.8; MV0=-11.6; MV1=16.1; W=MU1-MU0; D=MV1-MV0
WALL=[0.66, 0.6, 0.5, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="stone"
ANCHOR=(-112.01508880000002,42.6178264)
FOOTPRINTS=[{'gersId': '6d500719-18ab-4a99-a35b-6f22f53f6aba', 'version': 4, 'outline': [[-112.014981, 42.617835], [-112.014983, 42.617973], [-112.015281, 42.617971], [-112.015279, 42.617811], [-112.01515, 42.617812], [-112.015149, 42.617721], [-112.014998, 42.617723], [-112.014999, 42.617792], [-112.015034, 42.617791], [-112.015034, 42.617835], [-112.014981, 42.617835]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000ee43de72f5005cc07ea99f37154f4540bebf417bf5005cc0cf6740bd194f454003d0285dfa005cc02e7079ac194f45403354c554fa005cc0f60d4c6e144f454034a2b437f8005cc0c689af76144f45404be48233f8005cc0b686527b114f454059e02bbaf5005cc0567e198c114f4540419e5dbef5005cc07fdde9ce134f4540ff942a51f6005cc0ae6186c6134f4540ff942a51f6005cc07ea99f37154f4540ee43de72f5005cc07ea99f37154f4540",-112.01508880000002,42.6178264)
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
    s.walls(-15.6,8.8,-1.6,16.1,0,5.6)
    s.roof_gable(-15.6,8.8,-1.6,16.1,5.6,9.6,axis='u',over=0.4)
    s.walls(-5,7.3,-11.6,-1.6,0,5.6)
    s.roof_gable(-5,7.3,-11.6,-1.6,5.6,9.2,axis='v',over=0.4)
    s.walls(8.8,10.6,4.5,9.5,0,4.6)
    s.roof_gable(8.8,10.6,4.5,9.5,4.6,6.6,axis='u',over=0.3)

    winE(7,1.5,0.8,3.4,'door',u=10.6)
    for v in (-8.5,-6.6,-4.7): winE(v,1.0,2.2,4.8,'arch',u=7.3)
    winE(-6.6,1.1,0.6,2.8,'door',u=7.3)
    for v in (12.5,14,15.3): winE(v,0.9,1.8,4.2)
    winE(14,0.9,5.9,7.3)
    for u in (-12,-7,-2,3): winN(u,1.05,1.8,4.4,'arch')
    for u in (-2,2,5): winS(u,1.0,2.2,4.8,'arch')
    winW(7,0.9,4.8,5.7,'disc')

    s.box(8.72,8.9,12.3,15.8,5.55,8.15,mat='trim')
    s.box(-5.12,-4.94,-9.0,-4.0,5.55,7.9,mat='trim')
    s.chimney(-5.8,-2.4,4.5,10.4,1.0)
    s.band(-15.6,8.8,-1.6,16.1,0,1.2,mat='trim',off=0.08)
    s.steps(((10.6,4.5),(10.6,9.5)),0.5,w=2.6,top=0.8,n=4)
    for u in (-3,1,5): s.dormer(u,-8.5,'S',4.9,w=1.2,h=1.3,depth=1.5)

    # stage-5: flush half-timber gable panels, chapel dormers, Tudor rhythm,
    # central entry emphasis + crenelated projection
    for v in (13.1,14.05,15.0): s.box(8.88,9.02,v-0.09,v+0.09,5.55,8.15,mat='roof')
    s.box(8.88,9.02,12.3,15.8,6.75,6.95,mat='roof')
    for v in (-8.2,-6.5,-4.8): s.box(-5.28,-5.14,v-0.09,v+0.09,5.55,7.9,mat='roof')
    s.box(-5.28,-5.14,-9.0,-4.0,6.6,6.8,mat='roof')
    for v in (-8.5,-6.6,-4.7): s.dormer(7.0,v,'E',4.75,w=1.15,h=1.25,depth=1.5)
    for v in (12.5,14,15.3): winE(v,0.95,1.8,4.4,'arch')
    winW(7,1.05,4.7,5.75,'disc'); winS(-1,1.05,6.0,7.05,'disc',v=-11.6)
    s.box(10.45,10.75,4.3,9.7,4.55,4.9,mat='trim')
    s.walls(8.8,10.4,0.5,4.0,0,4.4); s.box(8.65,10.55,0.35,4.15,4.4,4.75,mat='roof')
    for v in (0.7,1.7,2.7,3.7): s.box(10.25,10.6,v-0.28,v+0.28,4.75,5.35,mat='wall')
    winE(2.25,1.0,1.6,3.9,'arch',u=10.4)
    for u in (-13.5,-10,-4.5,0.5,5.5): winN(u,1.0,1.8,4.4,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 9.6m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
