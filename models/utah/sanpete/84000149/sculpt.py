#!/usr/bin/env python3
"""Ephraim Carnegie Library (30 S. Main St., Ephraim).
Evidence: 1914-15 Ephraim Carnegie Library: 1-story brick, raised basement, flat roof, Beaux-Arts Classical, 5-bay facade pilasters + central projecting entrance pavilion, terra-cotta tile basement, modillion cornice + parapet, paired long windows per bay, raised brick edging, corbelled sills. Photo p.1 viewed.
MATCH: Score 35.8, 4.2 m, 196 m2 but margin only 4.2 over adjacent trace; accepted on distance/size, identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="84000149"; NAME='Ephraim Carnegie Library'; GERS="ad94efc3-3489-47b5-9734-b497eb11a6b7"
ANG=0; EAVE=6.4; TOTAL=7.2
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.58748555, 39.36822093)
FOOTPRINTS=[
 {'gersId': 'ad94efc3-3489-47b5-9734-b497eb11a6b7', 'version': 3, 'outline': [[-111.5875973, 39.3682678], [-111.587599, 39.3681766], [-111.5873738, 39.368174], [-111.5873721, 39.3682653], [-111.5875973, 39.3682678]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f2adb4319be55bc0be95366623af4340630ad6389be55bc084132c6920af4340be61478897e55bc0679e5c5320af43404d05268197e55bc035e03d5123af4340f2adb4319be55bc0be95366623af4340",-111.58748555,39.36822093)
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
    R=F(.04,.96,.06,.94); s.box(R[0],R[1],R[2],R[3],0,1.5,mat='trim'); s.walls(*R,1.5,6.4); s.box(R[0]+.3,R[1]-.3,R[2]+.3,R[3]-.3,6.4,6.65,mat='roof'); s.walls(*R,6.4,7.2); s.walls(R[0]-1.6,R[0]+.2,CV-2.6,CV+2.6,1.5,7.0); s.box(R[0]-1.6,R[0]+.2,CV-2.6,CV+2.6,7.0,7.35,mat='trim')
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[.10,.20,.80,.90],1.15,2.2,5.6); W(((R[0]-1.6,CV-2.6),(R[0]-1.6,CV+2.6)),[.5],1.8,1.5,4.9,'door'); W(((R[0]-1.6,CV-2.6),(R[0]-1.6,CV+2.6)),[.22,.5,.78],1.1,5.2,6.3); WIN('N',[.3,.55,.8],1.3,2.2,5.6); WIN('S',[.3,.55,.8],1.3,2.2,5.6); WIN('E',[.3,.7],1.3,2.2,5.6); WIN('W',[.14,.32,.68,.86],1.2,.35,1.35)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.band(*R,5.9,6.4,mat='trim',off=.14); s.brackets(((R[0],R[2]),(R[0],R[3])),5.9,n=10); s.steps(((R[0]-1.6,CV-2.6),(R[0]-1.6,CV+2.6)),.5,w=3.2,top=1.5,n=6); CHIM(R[1]-2.2,CV+2.2,6.4,8.3,.8)
    # Stage 5 (judge fix): Identity still held (4.2 margin over adjacent trace; cache cannot prove it). Central entrance pavilion projected full scale (1.6 m, wider, taller parapet), pilasters on west facade, paired long windows, terra-cotta basement palette (roof-mat), modillion brackets; planar openings, basement windows unburied by shrinking plinth to building.
    for t in (.04,.36,.64,.96): s.box(R[0]-.22,R[0]+.05,R[2]+t*(R[3]-R[2])-.3,R[2]+t*(R[3]-R[2])+.3,1.5,6.4,mat='trim')  # pilasters
    s.band(R[0],R[1],R[2],R[3],.15,1.5,mat='roof',off=.03)  # terra-cotta basement facing
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m, total 7.2 m scaled from Section 7/photos vs footprint; Overture height None m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
