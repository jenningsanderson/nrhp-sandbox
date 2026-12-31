#!/usr/bin/env python3
"""MacDonald Merchandise Building (80002573), U.S. 90, Magdalena.
Evidence: Section 7 + photo street facades viewed. Magdalena Mercantile/MacDonald: two-story rectangular brown limestone, random quarried masonry street facades, rubble rear, flat roof narrow cap, red brick segmental arch fenestration sandstone sills, main entrance chamfered NE corner, irregular fenestration: east 6 lower/4 narrow upper, north 10 narrow upper, 2 wide+5 narrow lower, large painted signs north, NW corner collapsed at nomination.
MATCH: SPLIT footprint: candidates 1 'NDN Mercantile' 231.1m2 + 0 'Salome Store Warehouse' 169.1m2 share an edge and together form the rectangular mercantile; name on candidate 0 is misplaced (Salome is west on First). Both GERS in FOOTPRINTS, primary NDN. Flagged split.
Anchor = footprint ring vertex-mean (-107.24506305,34.11606920), never NRHP point [-107.24490799999995, 34.11608470700003].
Frame: u 30.9m at -65.9deg, v depth 13.0m, front N. Gaps: Chamfered corner simplified; collapsed NW corner not modelled as ruin.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002573"; NAME='MacDonald Merchandise Building'; GERS="827ba0bb-056c-4ce1-93f5-f8d8ba6af8b5"
ANG=-65.90; EAVE=7.6; TOTAL=8.4; W=30.9; D=13.0; OU=-1.19; OV=-0.0
WALL=[0.66, 0.55, 0.42, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.35, 0.22, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-107.24506305,34.11606920)
FOOTPRINTS=[
 {'gersId': '827ba0bb-056c-4ce1-93f5-f8d8ba6af8b5', 'version': 1, 'outline': [[-107.2450722, 34.1162299], [-107.2452009, 34.1161826], [-107.2451221, 34.1160357], [-107.2449934, 34.116083], [-107.2450722, 34.1162299]]},
 {'gersId': 'e3b142c2-ac68-4060-97b5-b5b48fbbbb24', 'version': 1, 'outline': [[-107.2449358, 34.1159755], [-107.2449934, 34.116083], [-107.2451221, 34.1160357], [-107.2450645, 34.1159282], [-107.2449358, 34.1159755]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000290a4f43afcf5ac09fa8119fe00e4140c99c1d5fb1cf5ac0a0ae4912df0e4140b8c19a14b0cf5ac090550042da0e4140182fccf8adcf5ac0904fc8cedb0e4140290a4f43afcf5ac09fa8119fe00e4140',-107.24506305,34.11606920)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OU,D2+OV),(W2+OU,D2+OV)); Bk=((W2+OU,-D2+OV),(-W2+OU,-D2+OV)); Lf=((-W2+OU,-D2+OV),(-W2+OU,D2+OV)); Rt=((W2+OU,D2+OV),(W2+OU,-D2+OV))
FRONT=F; BACK=Bk
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix (judge largest discrepancy; see README). Panelized walls/
    # roofs and offset openings so painter-sorted renders keep regular
    # openings on their wall planes; dimensions below are this building's.
    def C(u,v): s.B.c=tuple(T(u,v))
    def M(u0,u1,v0,v1,h0,h1,mat="wall"):
        C((u0+u1)/2,(v0+v1)/2)
        for p,q in [((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]:
            n=max(1,int(math.hypot(q[0]-p[0],q[1]-p[1])/0.9)); m=max(1,int(abs(h1-h0)/0.9))
            for i in range(n):
                a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
                for j in range(m): s.seg(a,b,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
    def FLAT(u0,u1,v0,v1,h,par=0.0):
        nu=max(1,int(abs(u1-u0)/1.2)); nv=max(1,int(abs(v1-v0)/1.2))
        for i in range(nu):
            for j in range(nv):
                a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu; c=v0+(v1-v0)*j/nv; d=v0+(v1-v0)*(j+1)/nv
                s.B.roof_quad("roof",(T(a,c),h),(T(b,c),h),(T(b,d),h),(T(a,d),h))
        if par:
            s.band(u0,u1,v0,v1,h,h+par,mat="wall",off=0.04)
            s.band(u0,u1,v0,v1,h+par,h+par+0.12,mat="trim",off=0.09)
    def TRI(u0,u1,v,h0,h1,gmat="wall"):
        um=(u0+u1)/2; k=max(2,int(abs(u1-u0)/1.2))
        for i in range(k):
            a=u0+(u1-u0)*i/k; b=u0+(u1-u0)*(i+1)/k
            s.B.g.triangle(gmat,[T(a,v)[0],h0,-T(a,v)[1]],[T(b,v)[0],h0,-T(b,v)[1]],[T(um,v)[0],h1,-T(um,v)[1]])
    def TRIV(u,v0,v1,h0,h1,gmat="wall"):
        vm=(v0+v1)/2; k=max(2,int(abs(v1-v0)/1.2))
        for i in range(k):
            a=v0+(v1-v0)*i/k; b=v0+(v1-v0)*(i+1)/k
            s.B.g.triangle(gmat,[T(u,a)[0],h0,-T(u,a)[1]],[T(u,b)[0],h0,-T(u,b)[1]],[T(u,vm)[0],h1,-T(u,vm)[1]])
    def GABLE(u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,mat="roof",gmat="wall"):
        if axis=="u":
            vm=(v0+v1)/2; n=max(1,int(abs(u1-u0)/1.8))
            for i in range(n):
                a=u0-over+(u1-u0+2*over)*i/n; b=u0-over+(u1-u0+2*over)*(i+1)/n
                s.B.roof_quad(mat,(T(a,v0-over),eave),(T(b,v0-over),eave),(T(b,vm),ridge),(T(a,vm),ridge))
                s.B.roof_quad(mat,(T(b,v1+over),eave),(T(a,v1+over),eave),(T(a,vm),ridge),(T(b,vm),ridge))
            TRIV(u0,v0,v1,eave,ridge,gmat); TRIV(u1,v0,v1,eave,ridge,gmat)
        else:
            um=(u0+u1)/2; n=max(1,int(abs(v1-v0)/1.8))
            for i in range(n):
                a=v0-over+(v1-v0+2*over)*i/n; b=v0-over+(v1-v0+2*over)*(i+1)/n
                s.B.roof_quad(mat,(T(u1+over,a),eave),(T(u1+over,b),eave),(T(um,b),ridge),(T(um,a),ridge))
                s.B.roof_quad(mat,(T(u0-over,b),eave),(T(u0-over,a),eave),(T(um,a),ridge),(T(um,b),ridge))
            TRI(u0,u1,v0,eave,ridge,gmat); TRI(u0,u1,v1,eave,ridge,gmat)
    def HIP(u0,u1,v0,v1,eave,ridge,inset,over=0.3,mat="roof"):
        u0-=over; u1+=over; v0-=over; v1+=over
        if abs(u1-u0)>=abs(v1-v0):
            vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=max(1,int(abs(u1-u0)/1.8))
            for i in range(n):
                x0=u0+(u1-u0)*i/n; x1=u0+(u1-u0)*(i+1)/n; r0=a+(b-a)*i/n; r1=a+(b-a)*(i+1)/n
                s.B.roof_quad(mat,(T(x0,v0),eave),(T(x1,v0),eave),(T(r1,vm),ridge),(T(r0,vm),ridge))
                s.B.roof_quad(mat,(T(x1,v1),eave),(T(x0,v1),eave),(T(r0,vm),ridge),(T(r1,vm),ridge))
            for u,r in ((u0,a),(u1,b)):
                k=max(2,int(abs(v1-v0)/1.2))
                for i in range(k):
                    p=v0+(v1-v0)*i/k; q=v0+(v1-v0)*(i+1)/k
                    s.B.g.triangle(mat,[T(u,p)[0],eave,-T(u,p)[1]],[T(u,q)[0],eave,-T(u,q)[1]],[T(r,vm)[0],ridge,-T(r,vm)[1]])
        else:
            um=(u0+u1)/2; a,b=v0+inset,v1-inset; n=max(1,int(abs(v1-v0)/1.8))
            for i in range(n):
                y0=v0+(v1-v0)*i/n; y1=v0+(v1-v0)*(i+1)/n; r0=a+(b-a)*i/n; r1=a+(b-a)*(i+1)/n
                s.B.roof_quad(mat,(T(u1,y0),eave),(T(u1,y1),eave),(T(um,r1),ridge),(T(um,r0),ridge))
                s.B.roof_quad(mat,(T(u0,y1),eave),(T(u0,y0),eave),(T(um,r0),ridge),(T(um,r1),ridge))
            for v,r in ((v0,a),(v1,b)):
                k=max(2,int(abs(u1-u0)/1.2))
                for i in range(k):
                    p=u0+(u1-u0)*i/k; q=u0+(u1-u0)*(i+1)/k
                    s.B.g.triangle(mat,[T(p,v)[0],eave,-T(p,v)[1]],[T(q,v)[0],eave,-T(q,v)[1]],[T(um,r)[0],ridge,-T(um,r)[1]])
    def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
    def WIN(cu,cv,seg,t,w,h0,h1,kind="rect",mat="accent"):
        C(cu,cv); a,b=T(*seg[0]),T(*seg[1]); L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        if kind=="disc":
            s.B.disc(a,b,t,w,(h0+h1)/2,mat,off=0.22,ring=True); return
        def outline(wid,hh0,hh1):
            if kind in ("arch","gothic"):
                r=wid/2; spring=hh1-r*0.9; o=[(-.5,hh0),(.5,hh0),(.5,spring)]
                if kind=="gothic": o+=[(0,hh1),(-.5,spring)]
                else:
                    for i in range(1,8):
                        ang=math.pi*i/8; o.append((0.5*math.cos(ang),spring+r*math.sin(ang)))
                    o.append((-.5,spring))
                return o
            return [(-.5,hh0),(.5,hh0),(.5,hh1),(-.5,hh1)]
        s.B.poly(a,b,t,w+0.22,outline(w+0.22,h0-0.07,h1+0.07),"trim",0.16)
        s.B.poly(a,b,t,w,outline(w,h0,h1),mat,0.22)
        if kind=="door":
            if w>1.25: s.B.poly(a,b,t,0.08,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",0.26)
            s.B.poly(a,b,t,w*0.8,[(-.5,h1+0.12),(.5,h1+0.12),(.5,h1+0.55),(-.5,h1+0.55)],mat,0.22)
        elif kind in ("arch","gothic"):
            s.B.poly(a,b,t,0.07,[(-.5,h0),(.5,h0),(.5,h1-w*0.35),(-.5,h1-w*0.35)],"trim",0.26)
            s.B.poly(a,b,t,0.24,[(-.5,h1-0.02),(.5,h1-0.02),(.5,h1+0.3),(-.5,h1+0.3)],"trim",0.26)
        else:
            for dt in (-w/6,w/6):
                s.B.poly(a,b,t+dt/L,0.07,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",0.26)
            s.B.poly(a,b,t,w,[(-.5,(h0+h1)/2-0.035),(.5,(h0+h1)/2-0.035),(.5,(h0+h1)/2+0.035),(-.5,(h0+h1)/2+0.035)],"trim",0.26)
    M(-16.64,14.26,-6.5,6.5,0,7.6); FLAT(-16.64,14.26,-6.5,6.5,7.6,par=0.7)
    # North facade (front, +v): 10 narrow upper, 2 wide + 5 narrow lower,
    # segmental arches, regular rhythm on the wall plane
    for i in range(10):
        WIN(-1.19,0,S(-16.64,6.5,14.26,6.5),0.07+0.095*i,0.95,4.5,6.9,"arch")
    for t in (0.12,0.30):
        WIN(-1.19,0,S(-16.64,6.5,14.26,6.5),t,2.2,0.7,3.6,"arch")
    for t in (0.48,0.60,0.72,0.84):
        WIN(-1.19,0,S(-16.64,6.5,14.26,6.5),t,1.1,0.7,3.6,"arch")
    # East facade: 6 lower / 4 narrow upper
    for i in range(6):
        WIN(-1.19,0,S(14.26,6.5,14.26,-6.5),0.10+0.16*i,1.1,0.7,3.6,"arch")
    for i in range(4):
        WIN(-1.19,0,S(14.26,6.5,14.26,-6.5),0.16+0.22*i,0.95,4.5,6.9,"arch")
    # Chamfered NE corner entry: diagonal door face + corner piers
    C(-1.19,0); s.prism([(11.4,6.5),(14.26,6.5),(14.26,3.64)],0,7.6,mat="wall",cap="roof")
    WIN(-1.19,0,S(11.4,6.5,14.26,3.64),0.5,1.7,0.15,3.5,"door")
    s.box(11.15,11.65,6.5,6.85,0,7.6,mat="trim")
    s.box(14.26,14.61,3.4,3.9,0,7.6,mat="trim")
    # Large painted sign panel on the north wall, letter ticks as geometry
    s.box(-13.0,5.0,6.5,6.68,5.9,7.15,mat="accent")
    for u in (-12.2,-10.4,-8.6,-6.8,-5.0,-3.2,-1.4,0.4,2.2,4.0):
        s.box(u,u+0.9,6.68,6.78,6.25,6.8,mat="trim")
    s.box(-16.64,14.26,6.5,6.66,3.85,4.1,mat="trim")
    for t in (0.2,0.4,0.6,0.8):
        WIN(-1.19,0,S(14.26,-6.5,-16.64,-6.5),t,1.1,0.9,3.4,"arch")
        WIN(-1.19,0,S(14.26,-6.5,-16.64,-6.5),t,1.0,4.5,6.8,"arch")
    for t in (0.3,0.7):
        WIN(-1.19,0,S(-16.64,-6.5,-16.64,6.5),t,1.1,0.9,3.4,"arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
