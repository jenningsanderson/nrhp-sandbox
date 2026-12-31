#!/usr/bin/env python3
"""Manti National Guard Armory (50 E. One Hundred N, Manti).
Evidence: 1936-38 Manti National Guard Armory, PWA Moderne: 2-story flat-roof long rectangular main block + flanking wings, front 3 sections by pilasters, center 3 recessed doors + raised parapet, wings taller stepped parapets, vertical end window panels, plastered stone; 1940s rear factory addition separately owned. Photo p.1 front viewed.
MATCH: Score 90 point-in but 5092 m2 merged block trace rejected as building extent; model armory in north portion only, not filled; identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="86000744"; NAME='Manti National Guard Armory'; GERS="d4344d0a-1eff-41bc-bff5-36464bb79c7e"
ANG=0; EAVE=8.6; TOTAL=9.4
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.63592124, 39.26625969)
FOOTPRINTS=[
 {'gersId': 'd4344d0a-1eff-41bc-bff5-36464bb79c7e', 'version': 1, 'outline': [[-111.6365015, 39.2662909], [-111.6365115, 39.2658909], [-111.6356635, 39.2658779], [-111.6356595, 39.2660129], [-111.6357775, 39.2660139], [-111.6357765, 39.2660659], [-111.6355965, 39.2660629], [-111.6355984, 39.2659929], [-111.6353385, 39.2659889], [-111.6353335, 39.2661989], [-111.6353005, 39.2661979], [-111.6352995, 39.2662689], [-111.6356105, 39.2662729], [-111.6356094, 39.2662859], [-111.6361864, 39.2662949], [-111.6361835, 39.2664149], [-111.6361065, 39.2664139], [-111.6361015, 39.2665839], [-111.6361735, 39.2665849], [-111.6361705, 39.2666999], [-111.6364125, 39.2667039], [-111.6364205, 39.2664129], [-111.6363875, 39.2664119], [-111.6363905, 39.2662899], [-111.6365015, 39.2662909]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000b796c970bce85bc0785cf9d115a24340c901bb9abce85bc0eae687b608a24340b3f0f5b5aee85bc0559d7a4908a2434012f92ea5aee85bc035e8f0b50ca2434017821c94b0e85bc0056454be0ca243402fc4ea8fb0e85bc0588a89720ea24340ef3cf19cade85bc0e7165f590ea24340f558e9a4ade85bc0ee3b2b0e0ca24340f1d8cf62a9e85bc0ad4c9dec0ba243406823d74da9e85bc097dd38ce12a243407aa86dc3a8e85bc0c761d5c512a2434092ea3bbfa8e85bc090b86c1915a24340a19fa9d7ade85bc0d1a7fa3a15a24340ef810cd3ade85bc066f107a815a243403d8a2947b7e85bc0b94b87f315a243404fb0ff3ab7e85bc0645529e219a24340799109f8b5e85bc094d9c5d919a24340f0db10e3b5e85bc0f011d66b1fa243403d450e11b7e85bc0c08d39741fa24340850b7904b7e85bc0592cea3823a2434000917efbbae85bc09b1b785a23a2434041800c1dbbe85bc0c35d62d119a243405305a392bae85bc0f3e1fec819a243400c3f389fbae85bc0a7e095c915a24340b796c970bce85bc0785cf9d115a24340",-111.63592124,39.26625969)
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
    M=F(.43,.57,.74,.94); L=F(.31,.43,.77,.92); Rr=F(.57,.69,.77,.92); s.box(F(.30,.70,.73,.95)[0],F(.30,.70,.73,.95)[1],F(.30,.70,.73,.95)[2],F(.30,.70,.73,.95)[3],0,.6,mat='trim');
    for Q,e in ((M,8.6),(L,9.4),(Rr,9.4)):
     s.walls(*Q,.6,e); s.box(Q[0]+.3,Q[1]-.3,Q[2]+.3,Q[3]-.3,e,e+.25,mat='roof'); s.walls(*Q,e,e+.7)
    R=M
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('N',[.14,.30,.70,.86],1.35,1.5,4.2); WIN('N',[.14,.30,.70,.86],1.35,5.1,7.8); WIN('N',[.42,.5,.58],1.25,.6,4.3,'door'); WIN('N',[.42,.5,.58],1.15,5.1,7.8); WIN('N',[.3,.7],1.3,1.5,7.9,r=L); WIN('N',[.3,.7],1.3,1.5,7.9,r=Rr); WIN('S',[.2,.4,.6,.8],1.3,1.5,4.2)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for t in (.22,.38,.62,.78): s.box(M[0]+t*(M[1]-M[0])-.28,M[0]+t*(M[1]-M[0])+.28,M[3]-.05,M[3]+.28,.6,8.7,mat='trim')
    s.band(*M,8.15,8.6,mat='trim',off=.12)
    # Stage 5 (judge fix): Identity still held (5092 m2 merged block trace; cache cannot prove north-portion extent). Model cut to armory front portion only (~40 m, factory addition excluded/not filled), 3 recessed doors with frames, pilasters, stepped wing parapets, vertical end panels; planar openings, subdivided flat roofs.
    for t in (.40,.5,.60): s.box(M[0]+t*(M[1]-M[0])-.85,M[0]+t*(M[1]-M[0])+.85,M[3]-.05,M[3]+.22,.6,4.55,mat='trim')  # recessed door frames
    s.box(M[0]+.32*(M[1]-M[0]),M[0]+.68*(M[1]-M[0]),M[3]-.1,M[3]+.25,8.6,9.7,mat='wall')  # raised center parapet
    for Q in (L,Rr): s.band(*Q,8.9,9.4,mat='trim',off=.12)  # stepped wing parapets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m, total 9.4 m scaled from Section 7/photos vs footprint; Overture height None m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
