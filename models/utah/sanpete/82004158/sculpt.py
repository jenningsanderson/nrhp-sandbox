#!/usr/bin/env python3
"""Jensen, Frederick C., House (2nd West and 2nd South, Mount Pleasant).
Evidence: Eastlake-eclectic multi-gabled frame house, spindled porches on north (flat roof, Tuscan columns) and west (mansard fishscale balustraded roof) facades, projecting half-octagonal bay with concave mansard between porches, patterned gable shingling, carved bargeboards. Photo p.1 white 2-gable front, bay, porches viewed.
MATCH: Score 38.5, 1.5 m, 223 m2, margin 21.7; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="82004158"; NAME='Jensen, Frederick C., House'; GERS="d65733b9-0389-4362-ab89-f8858f6ccfa1"
ANG=0; EAVE=6.6; TOTAL=10.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="wood"
ANCHOR=(-111.45681242, 39.54353663)
FOOTPRINTS=[
 {'gersId': 'd65733b9-0389-4362-ab89-f8858f6ccfa1', 'version': 2, 'outline': [[-111.456938, 39.543476], [-111.456796, 39.5434766], [-111.4567962, 39.5435001], [-111.4567224, 39.5435004], [-111.4567228, 39.5435616], [-111.4567924, 39.5435613], [-111.4567927, 39.5436088], [-111.4569389, 39.5436082], [-111.456938, 39.543476]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002d93e1783edd5bc098141f9f90c54340643c4a253cdd5bc0159227a490c54340f9fb20263cdd5bc0b66f496991c5434071d696f03add5bc074aecd6b91c543409a5544f23add5bc043ae2f6d93c54340edc330163cdd5bc0856fab6a93c543404ce372173cdd5bc0aee820f994c543404bf1a77c3edd5bc0316b18f494c543402d93e1783edd5bc098141f9f90c54340",-111.45681242,39.54353663)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.45])  # stage-5: <=0.45 m panels, local painter sort, no bowtie windows
_loc=[(x,y) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=0.45)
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
    R=F(.10,.94,.10,.90); s.box(R[0]-.15,R[1]+.15,R[2]-.15,R[3]+.15,0,.7,mat='trim'); s.walls(*R,.7,6.6); s.roof_gable(R[0],CU+.5,R[2],R[3],6.6,10.2,axis='v',over=.5); s.roof_gable(CU-.5,R[1],R[2],R[3],6.6,10.2,axis='v',over=.5); s.cyl(R[0]+.3,R[3]-.3,2.2,.7,5.4,mat='wall',seg=6); s.cone(R[0]+.3,R[3]-.3,2.6,5.4,7.0,seg=6); s.cyl(R[0]+.3,R[3]-.3,.12,6.8,7.6,mat='trim',seg=8)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('N',[.25,.72],1.25,1.4,4.1); WIN('N',[.25,.72],1.15,4.8,6.4); WIN('N',[.5],1.2,.7,3.9,'door'); WIN('W',[.3,.7],1.1,1.4,4.1); WIN('W',[.3,.7],1.05,4.8,6.4); WIN('E',[.35,.7],1.05,1.4,4.0); WIN('S',[.3,.65],1.05,1.4,4.0)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('N',2.2,.7,4.3,cols=5,span=(.04,.96)); PORCH('W',2.0,.7,4.3,cols=4,span=(.08,.62)); s.band(*R,6.25,6.6,mat='trim',off=.1); s.brackets(((R[0],R[3]),(R[1],R[3])),6.25,n=10); CHIM(R[1]-1.6,CV+2.0,7.4,10.9,.85)
    # Stage 5 (judge fix): Half-octagonal bay enlarged/raised with concave-mansard cone + balustrade rail, west porch given sloped mansard roof and spindle rails N/W, patterned-gable brackets/bargeboard bands added; planar openings.
    s.roof_shed_u(R[0]-2.2,R[0]+.1,R[2]+.08*(R[3]-R[2]),R[2]+.62*(R[3]-R[2]),4.15,4.75,over=.15)  # west mansard porch roof
    s.rail(((R[0]+.6,R[3]+2.0),(R[1]-.6,R[3]+2.0)),.7,1.6,n=15)
    s.rail(((R[0]-1.8,R[2]+1.0),(R[0]-1.8,R[2]+.58*(R[3]-R[2]))),.7,1.6,n=11)
    s.brackets(((R[0],R[2]),(R[1],R[2])),6.25,n=10)  # patterned gable/bargeboard rhythm, south
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6 m, total 10.2 m scaled from Section 7/photos vs footprint; Overture height 7.299117565155029 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
