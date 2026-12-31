#!/usr/bin/env python3
"""Nielson, N. S., House (179 West Main St., Mt. Pleasant).
Evidence: Victorian eclectic T-plan: central 2-story square tower with bell-cast mansard/ogee roof + iron cresting projecting from north facade, tripartite tower window, pedimented classical portico with balcony + round-arch entrance on triple columns, facade porch ending NW in circular conical-roof porch, Tuscan columns, garland frieze, leaded windows under limestone segmental arches. Photo p.1 viewed.
MATCH: Score 90 point-in 198 m2 margin 55.3; accepted (adjacent 194 m2 trace south rejected, point in chosen).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="82004160"; NAME='Nielson, N. S., House'; GERS="310b8aac-840e-4de3-bf01-1758ed520e54"
ANG=0; EAVE=6.8; TOTAL=11.6
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.4587425, 39.54645025)
FOOTPRINTS=[
 {'gersId': '310b8aac-840e-4de3-bf01-1758ed520e54', 'version': 2, 'outline': [[-111.458663, 39.546385], [-111.458661, 39.546514], [-111.458822, 39.546516], [-111.458824, 39.546386], [-111.458663, 39.546385]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a8380ebc5add5bc0320395f1efc54340d8bcaab35add5bc03067b62bf4c54340dc2bf3565ddd5bc0d05e7d3cf4c54340ada7565f5ddd5bc0027ff8f9efc54340a8380ebc5add5bc0320395f1efc54340",-111.4587425,39.54645025)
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
    R=F(.08,.92,.14,.92); s.box(R[0]-.15,R[1]+.15,R[2]-.15,R[3]+.15,0,.65,mat='trim'); s.walls(*R,.65,6.8); s.roof_hip(*R,6.8,9.8,3.2,over=.55); s.walls(CU-2.3,CU+2.3,R[3]-.4,R[3]+2.2,.65,9.4); s.pyramid(CU,R[3]+.9,2.7,1.7,9.4,11.0); s.pyramid(CU,R[3]+.9,1.7,1.05,11.0,12.6); s.cyl(R[0]+.6,R[3]+.4,2.2,.65,3.9,mat='wall',seg=10); s.cone(R[0]+.6,R[3]+.4,2.6,3.9,6.4,seg=10)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('N',[.16,.84],1.5,1.3,4.3,'arch'); WIN('N',[.16,.84],1.1,5.0,6.6); W(((CU-2.3,R[3]+2.2),(CU+2.3,R[3]+2.2)),[.5],1.8,.65,4.1,'arch'); W(((CU-2.3,R[3]+2.2),(CU+2.3,R[3]+2.2)),[.30,.5,.70],.95,5.2,8.2); WIN('W',[.35,.7],1.05,1.3,4.1); WIN('E',[.35,.7],1.05,1.3,4.1); WIN('S',[.3,.65],1.05,1.3,4.1)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('N',2.1,.65,4.2,cols=6,span=(.06,.94)); s.band(*R,6.4,6.8,mat='trim',off=.12); CHIM(R[1]-2.2,CV-2.0,8.2,10.4,.85); s.cyl(CU,R[3]+.9,.12,12.4,13.4,mat='trim',seg=8)
    # Stage 5 (judge fix): Central square tower enlarged/projected full scale with two-tier bell-cast/ogee pyramid + cresting finials, tripartite tower window, pedimented portico with balcony rail and triple entrance columns, circular conical porch enlarged; planar segmental-arch openings.
    s.roof_gable(CU-3.1,CU+3.1,R[3]+.4,R[3]+2.6,4.2,5.5,axis='v',over=.15)  # pedimented portico
    for dx in (-1.5,0,1.5): s.column(CU+dx,R[3]+2.45,.65,4.2,.13)  # triple entrance columns
    s.rail(((CU-2.8,R[3]+2.45),(CU+2.8,R[3]+2.45)),4.2,5.05,n=13)  # balcony balusters
    for dx in (-1.6,1.6): s.cyl(CU+dx,R[3]+.9,.08,11.0,11.9,mat='trim',seg=6)  # cresting
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8 m, total 11.6 m scaled from Section 7/photos vs footprint; Overture height 5.04845666885376 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
