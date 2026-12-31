#!/usr/bin/env python3
"""Mount Pleasant National Guard Armory (10 N. State, Mount Pleasant).
Evidence: 1936-37 Mount Pleasant National Guard Armory, PWA Moderne: 2-story flat-roof long rectangular main block + flanking side wings, front in 3 sections by low-relief pilasters, center 3 recessed door panels + raised parapet, wings taller stepped parapets, vertical window panels at ends, plastered brick, rear NE garage addition. Photo p.1 viewed.
MATCH: Named Memorial Hall Recreation Center score 90 point-in 1439 m2; trace incl wings/garage, model armory inset not filled; portion placement assumptive, identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="86000740"; NAME='Mount Pleasant National Guard Armory'; GERS="6f433ed1-f106-4b4d-a209-5ceb11efead6"
ANG=0; EAVE=8.6; TOTAL=9.4
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.45468499, 39.54710824)
FOOTPRINTS=[
 {'gersId': '6f433ed1-f106-4b4d-a209-5ceb11efead6', 'version': 2, 'outline': [[-111.4544977, 39.5471481], [-111.4542747, 39.5471491], [-111.4542757, 39.5472921], [-111.4546487, 39.5472891], [-111.4546477, 39.5472071], [-111.4548627, 39.5472051], [-111.4548617, 39.5471551], [-111.4550107, 39.5471541], [-111.4550087, 39.5470041], [-111.4548577, 39.5470051], [-111.4548567, 39.5469511], [-111.4546447, 39.5469521], [-111.4546457, 39.5470011], [-111.4544967, 39.5470021], [-111.4544977, 39.5471481]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000dd66857d16dd5bc0c6c8edf208c643409df930d612dd5bc0964451fb08c6434085b762da12dd5bc0f96de3aa0dc64340d06adcf618dd5bc088fab8910dc64340e7acaaf218dd5bc0cb51dbe10ac64340e62a71781cdd5bc02a5a14d10ac64340fd6c3f741cdd5bc0782ba62d09c6434020f532e51edd5bc0a8af422509c643404f79cfdc1edd5bc09323f83a04c643405d7578631cdd5bc0639f5b4304c6434074b7465f1cdd5bc070815f7e02c643402f7315e618dd5bc040fdc28602c64340173147ea18dd5bc022b0cd2104c64340f5a8537916dd5bc0f22b312a04c64340dd66857d16dd5bc0c6c8edf208c64340",-111.45468499,39.54710824)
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
    M=F(.36,.64,.36,.72); L=F(.14,.36,.40,.68); Rr=F(.64,.86,.40,.68); s.box(F(.13,.87,.35,.73)[0],F(.13,.87,.35,.73)[1],F(.13,.87,.35,.73)[2],F(.13,.87,.35,.73)[3],0,.6,mat='trim');
    for Q,e in ((M,8.6),(L,9.4),(Rr,9.4)):
     s.walls(*Q,.6,e); s.box(Q[0]+.3,Q[1]-.3,Q[2]+.3,Q[3]-.3,e,e+.25,mat='roof'); s.walls(*Q,e,e+.7)
    R=M
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('N',[.14,.30,.70,.86],1.35,1.5,4.2); WIN('N',[.14,.30,.70,.86],1.35,5.1,7.8); WIN('N',[.42,.5,.58],1.25,.6,4.3,'door'); WIN('N',[.42,.5,.58],1.15,5.1,7.8); WIN('N',[.3,.7],1.3,1.5,7.9,r=L); WIN('N',[.3,.7],1.3,1.5,7.9,r=Rr); WIN('S',[.2,.4,.6,.8],1.3,1.5,4.2); WIN('S',[.2,.4,.6,.8],1.3,5.1,7.8)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for t in (.22,.38,.62,.78): s.box(M[0]+t*(M[1]-M[0])-.28,M[0]+t*(M[1]-M[0])+.28,M[3]-.05,M[3]+.28,.6,8.7,mat='trim')
    s.band(*M,8.15,8.6,mat='trim',off=.12)
    # Stage 5 (judge fix): Identity still held (merged trace incl. wings/garage; cache cannot prove armory portion). Model cut to main block + flanking wings only (~45 m, garage excluded/not filled), pilaster sections widened, 3 recessed doors with recess frames, raised/stepped parapets, vertical end panels; planar openings, subdivided flat roofs.
    for t in (.40,.5,.60): s.box(M[0]+t*(M[1]-M[0])-.85,M[0]+t*(M[1]-M[0])+.85,M[3]-.05,M[3]+.22,.6,4.55,mat='trim')  # recessed door frames
    s.box(M[0]+.32*(M[1]-M[0]),M[0]+.68*(M[1]-M[0]),M[3]-.1,M[3]+.25,8.6,9.7,mat='wall')  # raised center parapet
    for Q in (L,Rr): s.band(*Q,8.9,9.4,mat='trim',off=.12)  # stepped wing parapets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m, total 9.4 m scaled from Section 7/photos vs footprint; Overture height 5.636661052703857 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
