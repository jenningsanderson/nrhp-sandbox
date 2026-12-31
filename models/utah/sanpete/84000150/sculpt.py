#!/usr/bin/env python3
"""Manti Carnegie Library (12 S. Main St., Manti).
Evidence: 1910-11 Manti Carnegie Library: 1-story tan brick square, raised ashlar basement, flat roof, Classical Revival, symmetrical facade, projecting pedimented portico on brick piers, pilasters, dentil/modillion cornice + parapet, monumental arched entrance with keystone, pediment-shaped stucco moldings. Photo p.1 viewed.
MATCH: Score 38.3, 1.7 m, 276 m2, margin 26.2; accepted (trace incl portico/steps).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="84000150"; NAME='Manti Carnegie Library'; GERS="fd92876a-caad-4b08-9ee4-2805cb55854f"
ANG=0; EAVE=6.6; TOTAL=8.6
WALL=[0.72, 0.55, 0.4, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.63379512, 39.26510814)
FOOTPRINTS=[
 {'gersId': 'fd92876a-caad-4b08-9ee4-2805cb55854f', 'version': 2, 'outline': [[-111.6338659, 39.265131], [-111.6339411, 39.2651323], [-111.6339435, 39.2650512], [-111.6338427, 39.2650495], [-111.633842, 39.2650757], [-111.6338216, 39.2650753], [-111.6338213, 39.2650839], [-111.6337194, 39.2650821], [-111.6337199, 39.2650643], [-111.633643, 39.265063], [-111.6336394, 39.2651914], [-111.633733, 39.265193], [-111.6337339, 39.2651595], [-111.633865, 39.2651618], [-111.6338659, 39.265131]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000002da3474291e85bc0f01307d0efa14340c705b17d92e85bc07fceeedaefa14340c100c28792e85bc0fee19d32eda14340bcd3f8e090e85bc01c295b24eda14340333509de90e85bc06e3b2300eea14340e6df788890e85bc01b3dc8fceda1434086c0368790e85bc01b99ec44eea14340cf75d0db8ee85bc0a420d335eea14340c354e9dd8ee85bc027eb81a0eda14340b8955e9b8de85bc098309a95eda14340411d458c8de85bc01917b3caf1a143405859db148fe85bc066101fd8f1a1434075b7a1188fe85bc0a35c1abff0a143400f45813e91e85bc0029365d2f0a143402da3474291e85bc0f01307d0efa14340",-111.63379512,39.26510814)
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
    R=F(.28,.92,.14,.86); s.box(R[0],R[1],R[2],R[3],0,1.5,mat='trim'); s.walls(*R,1.5,6.6); s.box(R[0]+.3,R[1]-.3,R[2]+.3,R[3]-.3,6.6,6.85,mat='roof'); s.walls(*R,6.6,7.4)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[.16,.84],1.5,2.4,5.7); WIN('W',[.16,.84],1.3,.4,1.4); W(((R[0],CV-2.3),(R[0],CV+2.3)),[.5],2.2,1.5,5.9,'arch'); WIN('N',[.3,.55,.8],1.35,2.4,5.7); WIN('S',[.3,.55,.8],1.35,2.4,5.7); WIN('E',[.25,.5,.75],1.35,2.4,5.7)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.box(R[0]-2.8,R[0]+.2,CV-3.1,CV+3.1,0,1.5,mat='trim'); [s.box(R[0]-2.7,R[0]-1.9,CV+dy-.45,CV+dy+.45,1.5,6.3,mat='wall') for dy in (-2.5,2.5)]; s.box(R[0]-2.9,R[0]+.3,CV-3.2,CV+3.2,6.3,6.65,mat='trim'); s.roof_gable(R[0]-2.9,R[0]+.3,CV-3.2,CV+3.2,6.65,8.8,axis='u',over=.15); s.band(*R,6.05,6.6,mat='trim',off=.14); s.brackets(((R[0],R[2]),(R[0],R[3])),6.05,n=10); s.steps(((R[0]-2.8,CV-2.3),(R[0]-2.8,CV+2.3)),.5,w=3.6,top=1.5,n=6)
    # Stage 5 (judge fix): Plan trimmed from 26.7 m trace to square library extent, monumental full-height pedimented portico on brick piers (replacing slab canopy), arched entrance with keystone retained/enlarged, pilasters + dentil parapet band, wide steps; planar openings.
    for t in (.05,.30,.70,.95): s.box(R[0]-.22,R[0]+.05,R[2]+t*(R[3]-R[2])-.3,R[2]+t*(R[3]-R[2])+.3,1.5,6.6,mat='trim')  # pilasters
    s.band(*R,1.5,1.85,mat='trim',off=.08)  # ashlar basement cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6 m, total 8.6 m scaled from Section 7/photos vs footprint; Overture height 4.318184852600098 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
