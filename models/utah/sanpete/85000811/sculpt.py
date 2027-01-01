#!/usr/bin/env python3
"""Sanpete County Courthouse (160 N. Main St., Manti).
Evidence: 1935-37 Sanpete County Courthouse, PWA Moderne: tripartite, large 2-story central block flanked by smaller 2-story wings, flat roof, squared corners, smooth oolite limestone, narrow vertical window panels central block, horizontal openings wings, geometric muntins, floral carving, entrance lanterns. Photo p.1 viewed.
MATCH: Named candidate score 114.5 point-in 1743 m2 margin 101; accepted, model tripartite building inset in oversize trace, not filled.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="85000811"; NAME='Sanpete County Courthouse'; GERS="cb350722-fe91-4bea-a7a8-be7679fc0090"
ANG=0; EAVE=9.2; TOTAL=10.0
WALL=[0.87, 0.82, 0.7, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.63615568, 39.26790265)
FOOTPRINTS=[
 {'gersId': 'cb350722-fe91-4bea-a7a8-be7679fc0090', 'version': 2, 'outline': [[-111.6363875, 39.268036], [-111.6365865, 39.2680388], [-111.6365925, 39.2677565], [-111.6363635, 39.2677533], [-111.6363585, 39.2679486], [-111.6363055, 39.2679478], [-111.6363055, 39.2679211], [-111.6362525, 39.2679204], [-111.6362545, 39.267866], [-111.6361765, 39.2678649], [-111.6361775, 39.26782], [-111.6360875, 39.2678188], [-111.6360865, 39.2678748], [-111.6360255, 39.267874], [-111.6360305, 39.2676496], [-111.6358795, 39.2676475], [-111.6358765, 39.2677519], [-111.6357945, 39.2677507], [-111.6357895, 39.2679731], [-111.6358815, 39.2679744], [-111.6358805, 39.2680294], [-111.6360215, 39.2680315], [-111.6360235, 39.2679783], [-111.6361395, 39.2679799], [-111.6361375, 39.2680356], [-111.6362775, 39.2680376], [-111.6362785, 39.2679961], [-111.6363885, 39.2679977], [-111.6363875, 39.268036]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d0000005305a392bae85bc04913ef004fa24340cfa44dd5bde85bc090076c184fa24340401878eebde85bc04d6551d845a243408f37f92dbae85bc0b37279bd45a2434006820019bae85bc02601c5234ca24340f530b43ab9e85bc080040f1d4ca24340f530b43ab9e85bc04534153d4ba24340e3df675cb8e85bc033f735374ba24340b45bcb64b8e85bc0ecdade6e49a24340f67ea31db7e85bc0879fa46549a24340de3cd521b7e85bc07c9bfeec47a243403e7958a8b5e85bc082a0ede247a2434056bb26a4b5e85bc016b6b0b849a24340037b4ca4b4e85bc06fb9fab149a243408c3045b9b4e85bc0cc64935742a24340992cee3fb2e85bc097adf54542a24340e0f25833b2e85bc08ff8bab145a24340821e6adbb0e85bc095fda9a745a24340f96871c6b0e85bc0975a4af14ca2434069a85148b2e85bc0261532fc4ca2434081ea1f44b2e85bc0eaae91c94ea2434062838593b4e85bc01f662fdb4ea2434032ffe89bb4e85bc0d344e91c4da24340670c7382b6e85bc0203e552a4da2434097900f7ab6e85bc0f51494fd4ea24340906b43c5b8e85bc0960c5b0e4fa24340782975c9b8e85bc04f7a3ab24da243403bc3d496bae85bc09d73a6bf4da243405305a392bae85bc04913ef004fa24340",-111.63615568,39.26790265)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.8])  # stage-5: <=0.8 m panels (large block), local painter sort, no bowtie windows
_loc=[(x,y) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=0.8)
    def F(fx0,fx1,fy0,fy1): return (U0+fx0*Wd,U0+fx1*Wd,V0+fy0*Dp,V0+fy1*Dp)
    # Stage 5 window/panel fix: planar rectangular opening quads with explicit
    # outward offset (no centroid-fan bowtie/X), subdivided large quads/triangles
    # so painter-sorted renders and roof planes sort locally (no holes/notches).
    _g=s.B.g; _quad0=_g.quad; _tri0=_g.triangle
    def _subquad(mat,a,b,c,d,u=1,v=1,normal=None):
        n=max(1,min(30,int(max(math.dist(a,b),math.dist(d,c))/.9)+1))
        m=max(1,min(30,int(max(math.dist(b,c),math.dist(a,d))/.9)+1))
        if n==1 and m==1: return _quad0(mat,a,b,c,d,u,v,normal)
        def mix(i,j):
            x,y=i/n,j/m
            return [a[k]*(1-x)*(1-y)+b[k]*x*(1-y)+c[k]*x*y+d[k]*(1-x)*y for k in range(3)]
        for i in range(n):
            for j in range(m):
                _quad0(mat,mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1),u/n,v/m,normal)
    def _subtri(mat,a,b,c,*args,**kw):
        n=max(1,min(18,int(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/2.0)+1))
        if n==1: return _tri0(mat,a,b,c,*args,**kw)
        def mix(i,j):
            k=n-i-j
            return [(a[q]*k+b[q]*i+c[q]*j)/n for q in range(3)]
        for i in range(n):
            for j in range(n-i):
                _tri0(mat,mix(i,j),mix(i+1,j),mix(i,j+1))
                if i+j<n-1: _tri0(mat,mix(i+1,j),mix(i+1,j+1),mix(i,j+1))
    _g.quad=_subquad; _g.triangle=_subtri
    def W(seg,ts,w,h0,h1,kind="rect",out=None):
        (ax,ay),(bx,by)=seg; L=math.hypot(bx-ax,by-ay) or 1
        dx,dy=(bx-ax)/L,(by-ay)/L; nx,ny=dy,-dx  # CCW segment: outward
        for t in ts:
            cx,cy=ax+(bx-ax)*t,ay+(by-ay)*t
            ox,oy=nx,ny
            if out=='center' and (cx-CU)*ox+(cy-CV)*oy<0: ox,oy=-ox,-oy
            def Q(ww,hh0,hh1,off,mat):
                pts=[(cx-dx*ww/2+ox*off,cy-dy*ww/2+oy*off,hh0),(cx+dx*ww/2+ox*off,cy+dy*ww/2+oy*off,hh0),
                     (cx+dx*ww/2+ox*off,cy+dy*ww/2+oy*off,hh1),(cx-dx*ww/2+ox*off,cy-dy*ww/2+oy*off,hh1)]
                _quad0(mat,*[P(s.T(u,v),h) for u,v,h in pts],normal=[ox,0,-oy])  # single planar quad, no subdivision
            def POLY(ww,outline,off,mat):
                pts=[(cx+dx*u*ww+ox*off,cy+dy*u*ww+oy*off,h) for u,h in outline]
                cen=(sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts),sum(p[2] for p in pts)/len(pts))
                for i in range(len(pts)):
                    s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),
                                   P(s.T(pts[i][0],pts[i][1]),pts[i][2]),
                                   P(s.T(pts[(i+1)%len(pts)][0],pts[(i+1)%len(pts)][1]),pts[(i+1)%len(pts)][2]),
                                   normal=[ox,0,-oy])
            if kind in ('arch','gothic','disc'):
                def outline(ww,hh0,hh1):
                    if kind=='disc':
                        hc=(hh0+hh1)/2
                        return [(0.5*math.cos(2*math.pi*i/16),hc+ww/2*math.sin(2*math.pi*i/16)) for i in range(16)]
                    if kind=='gothic':
                        return [(-.5,hh0),(.5,hh0),(.5,hh1-ww*.55),(0,hh1),(-.5,hh1-ww*.55)]
                    r=ww/2; sp=hh1-r; o=[(-.5,hh0),(.5,hh0),(.5,sp)]
                    for i in range(1,9):
                        ang=math.pi*i/8; o.append((0.5*math.cos(ang),sp+r*math.sin(ang)))
                    o.append((-.5,sp)); return o
                POLY(w+.24,outline(w+.24,h0-.05,h1+.1),.04,'trim')
                POLY(w,outline(w,h0,h1),.20,'accent')
                Q(.07,h0,min(h1,h0+(h1-h0)*.82),.24,'trim')
                if kind=='arch': Q(.22,h1-.02,h1+.3,.24,'trim')  # keystone
            elif kind=='door':
                Q(w+.2,h0-.04,h1+.08,.04,'trim'); Q(w,h0,h1,.20,'accent')
                Q(w*.62,h1-.85,h1-.18,.24,'trim')
                if w>1.3: Q(.08,h0,h1,.24,'trim')
            else:
                Q(w+.18,h0-.06,h1+.06,.04,'trim'); Q(w,h0,h1,.20,'accent')
                Q(.07,h0,h1,.24,'trim'); Q(w,(h0+h1)/2-.035,(h0+h1)/2+.035,.24,'trim')
    s.win=lambda seg,t,w,h0,h1,kind='rect',mat='accent': W(seg,[t],w,h0,h1,kind,out='center')
    def WIN(side,ts,w,h0,h1,kind="rect",r=None):
        x0,x1,y0,y1=r if r is not None else R
        seg={'S':((x0,y0),(x1,y0)),'N':((x1,y1),(x0,y1)),'E':((x1,y0),(x1,y1)),'W':((x0,y1),(x0,y0))}[side]
        W(seg,ts,w,h0,h1,kind)
    def PORCH(side,depth,deck,roofh,cols=4,span=(0.06,0.94),r=None):
        # open porch: deck + slender columns + thin roof slab, never a solid block
        x0,x1,y0,y1=r if r is not None else R
        if side in 'SN':
            a=x0+span[0]*(x1-x0); b=x0+span[1]*(x1-x0)
            py0,py1=(y0-depth,y0) if side=='S' else (y1,y1+depth)
            s.box(a,b,py0,py1,0,deck,mat='trim')
            s.box(a-0.18,b+0.18,py0-0.18,py1+0.18,roofh,roofh+0.24,mat='roof')
            edge=py0+0.18 if side=='S' else py1-0.18
            for i in range(cols): s.column(a+(b-a)*(i/(cols-1) if cols>1 else 0.5),edge,deck,roofh,0.11)
        else:
            a=y0+span[0]*(y1-y0); b=y0+span[1]*(y1-y0)
            px0,px1=(x0-depth,x0) if side=='W' else (x1,x1+depth)
            s.box(px0,px1,a,b,0,deck,mat='trim')
            s.box(px0-0.18,px1+0.18,a-0.18,b+0.18,roofh,roofh+0.24,mat='roof')
            edge=px0+0.18 if side=='W' else px1-0.18
            for i in range(cols): s.column(edge,a+(b-a)*(i/(cols-1) if cols>1 else 0.5),deck,roofh,0.11)
    def CHIM(u,v,h0,h1,w=0.75):
        s.chimney(u,v,h0,h1,w)  # seated: h0 below ridge/eave line it pierces
    # Stage 1: footprint lock + massing
    C=F(.40,.60,.32,.76); L=F(.17,.40,.37,.71); Rr=F(.60,.83,.37,.71); s.box(F(.16,.84,.31,.77)[0],F(.16,.84,.31,.77)[1],F(.16,.84,.31,.77)[2],F(.16,.84,.31,.77)[3],0,.7,mat='trim');
    for Q,e in ((C,9.2),(L,7.4),(Rr,7.4)):
     s.walls(*Q,.7,e); s.box(Q[0]+.3,Q[1]-.3,Q[2]+.3,Q[3]-.3,e,e+.25,mat='roof'); s.walls(*Q,e,e+.8)
    R=C
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[.14,.30,.70,.86],.95,1.6,8.2); WIN('S',[.5],1.9,.7,4.6,'door'); WIN('S',[.5],1.1,5.0,8.2); WIN('S',[.25,.5,.75],1.7,1.7,3.9,r=L); WIN('S',[.25,.5,.75],1.7,4.6,6.7,r=L); WIN('S',[.25,.5,.75],1.7,1.7,3.9,r=Rr); WIN('S',[.25,.5,.75],1.7,4.6,6.7,r=Rr); WIN('N',[.2,.4,.6,.8],1.25,1.6,7.9); WIN('W',[.3,.65],1.5,1.7,6.7,r=L); WIN('E',[.3,.65],1.5,1.7,6.7,r=Rr)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.band(*C,8.55,9.2,mat='trim',off=.14); s.steps(((C[0],C[2]),(C[1],C[2])),.5,w=3.4,top=.7,n=4); s.cyl(CU-2.4,C[2]-.6,.22,4.4,5.9,mat='accent',seg=8); s.cyl(CU+2.4,C[2]-.6,.22,4.4,5.9,mat='accent',seg=8); s.box(CU-1.6,CU+1.6,C[2]-.18,C[2]+.02,8.55,9.15,mat='trim')
    # Stage 5 (judge fix): Inset from 1743 m2/63.7 m merged trace to documented tripartite courthouse extent (~46 m, not filled), tall narrow central vertical window panels, horizontal wing openings retained, stepped parapets per block, entrance lanterns enlarged, floral-carving band; planar openings, subdivided flat roofs (no holes).
    for Q in (L,Rr): s.band(*Q,6.9,7.4,mat='trim',off=.12)  # stepped wing parapet course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2 m, total 10.0 m scaled from Section 7/photos vs footprint; Overture height 6.761110305786133 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
