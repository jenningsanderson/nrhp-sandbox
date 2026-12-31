#!/usr/bin/env python3
"""Casino Theatre (78 S. Main St., Gunnison).
Evidence: 1912 Casino Theatre, Beaux Arts 2-part commercial block, narrow west end to Main, parapet roof sloping rear, plain brick sides/rear, symmetrical stucco facade: fluted columns, arched pediments, heavy modillion/dentil cornice, foliation/cherubs, large round arch over recessed central entrance, round-arch 2nd-story windows, flanking storefronts. Photo p.1 facade viewed.
MATCH: Named Casino Star Theatre score 111.2 point-in 520 m2 margin 75; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="89001416"; NAME='Casino Theatre'; GERS="b3dfbed3-71e9-4fff-a310-81dcf9020ade"
ANG=0; EAVE=9.6; TOTAL=11.2
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.81871605, 39.1539614)
FOOTPRINTS=[
 {'gersId': 'b3dfbed3-71e9-4fff-a310-81dcf9020ade', 'version': 1, 'outline': [[-111.8184915, 39.1538951], [-111.8184904, 39.1540279], [-111.8186679, 39.1540276], [-111.8189026, 39.1540273], [-111.8189023, 39.1538955], [-111.8188416, 39.153895], [-111.8184915, 39.1538951]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000074232c2a62f45bc0e0c1aad5b2934340c2058f2562f45bc0f695ac2fb79343403d320c0e65f45bc03757282db7934340006773e668f45bc07918a42ab7934340a14731e568f45bc033c005d9b2934340ad2699e667f45bc04b02d4d4b293434074232c2a62f45bc0e0c1aad5b2934340",-111.81871605,39.1539614)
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
    R=F(.03,.97,.05,.95); s.box(R[0]-.15,R[1]+.15,R[2]-.15,R[3]+.15,0,.4,mat='trim'); s.walls(*R,.4,9.6); s.box(R[0]+.3,R[1]-.3,R[2]+.3,R[3]-.3,9.6,9.85,mat='roof'); s.walls(R[0],R[0]+1.2,R[2],R[3],9.6,11.2)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[.16,.84],1.7,.4,3.9); WIN('W',[.16,.84],1.5,5.6,8.6,'arch'); WIN('W',[.5],3.4,.4,7.6,'arch'); WIN('N',[.25,.5,.75],1.2,2.0,5.2); WIN('S',[.25,.5,.75],1.2,2.0,5.2); WIN('E',[.3,.7],1.3,2.0,5.6)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for t in (.06,.32,.68,.94): s.cyl(R[0]-.35,R[2]+t*(R[3]-R[2]),.42,.4,9.4,mat='trim',seg=12); s.box(R[0]-.85,R[0]+.15,R[2]+t*(R[3]-R[2])-.55,R[2]+t*(R[3]-R[2])+.55,9.0,9.45,mat='trim')
    s.band(R[0],R[0]+1.2,R[2],R[3],8.9,9.6,mat='trim',off=.16); s.brackets(((R[0],R[2]),(R[0],R[3])),8.9,n=11); s.box(R[0]-1.5,R[0]+.2,CV-2.2,CV+2.2,4.3,4.75,mat='trim')
    # Stage 5 (judge fix): Beaux-Arts west facade sculpted: fluted columns enlarged with capitals, large round arch retained, arched pediments over upper windows, modillion/dentil cornice brackets, recessed entrance canopy + storefronts with mullion rhythm, cherub/foliation discs; planar openings.
    for t in (.16,.84): s.roof_gable(R[0]-.55,R[0]+.1,R[2]+t*(R[3]-R[2])-1.15,R[2]+t*(R[3]-R[2])+1.15,8.65,9.45,axis='u',over=.08)  # arched pediments (gablet approx.)
    for t in (.16,.84):
        for dv in (-.55,0,.55): s.box(R[0]-.30,R[0]-.12,R[2]+t*(R[3]-R[2])+dv-.05,R[2]+t*(R[3]-R[2])+dv+.05,.4,3.9,mat='trim')  # storefront mullions proud of glazing
    for t in (.19,.5,.81): W(((R[0],R[3]),(R[0],R[2])),[t],.85,9.75,10.6,'disc')  # foliation/cherub roundels on parapet
    s.brackets(((R[0],R[2]),(R[0],R[3])),8.9,n=15)  # modillions
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6 m, total 11.2 m scaled from Section 7/photos vs footprint; Overture height None m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
