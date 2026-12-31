#!/usr/bin/env python3
"""Hilton House (82003331), US 60, Magdalena.
Evidence: Section 7 + photo view SW viewed. East edge town terraced hill, 1.5-story brick hip roof, gable extension front, gabled dormers each side aluminum siding, wood double-hung segmental arches brick sills, front broad fixed pane stained-glass panel flanked double-hung under one arch, segmental doorway transom oval-window door, front extension diagonal corners, veranda north/east classicized posts, rear porch enclosed.
MATCH: Candidate 0 named 'Hilton House' exact 247.8m2 dist116.5m (NRHP point west in town); nearer 415.9m2 unnamed rejected by name+hilltop size. Flagged.
Anchor = footprint ring vertex-mean (-107.23307099,34.12019504), never NRHP point [-107.23419154899995, 34.12078846500003].
Frame: u 21.5m at 109.0deg, v depth 12.9m, front E. Gaps: Terrace/retaining wall not modelled.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003331"; NAME='Hilton House'; GERS="c79abb96-e936-4156-b250-df763cdb7d57"
ANG=109.04; EAVE=4.0; TOTAL=7.0; W=21.5; D=12.9; OU=0.18; OV=-0.37
WALL=[0.62, 0.36, 0.3, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.35, 0.3, 0.45, 1]; TEXTURE="stucco"
ANCHOR=(-107.23307099,34.12019504)
FOOTPRINTS=[
 {'gersId': 'c79abb96-e936-4156-b250-df763cdb7d57', 'version': 2, 'outline': [[-107.2331555, 34.120231], [-107.233096, 34.120087], [-107.2330077, 34.120112], [-107.2330216, 34.1201456], [-107.2329774, 34.1201581], [-107.2330396, 34.1203084], [-107.2331433, 34.120279], [-107.2331268, 34.1202392], [-107.2331555, 34.120231]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000007bd80b05ecce5ac0917bbaba630f414005357c0bebce5ac05ed6c4025f0f4140d6cd2099e9ce5ac0b7ed7bd45f0f4140bed06dd3e9ce5ac0106157ee600f4140416d0a1ae9ce5ac0bcec3257610f4140112bed1eeace5ac090b70144660f41400432e0d1ebce5ac0a2b2614d650f41408d74ab8cebce5ac03ed983ff630f41407bd80b05ecce5ac0917bbaba630f4140',-107.23307099,34.12019504)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OU,D2+OV),(W2+OU,D2+OV)); Bk=((W2+OU,-D2+OV),(-W2+OU,-D2+OV)); Lf=((-W2+OU,-D2+OV),(-W2+OU,D2+OV)); Rt=((W2+OU,D2+OV),(W2+OU,-D2+OV))
FRONT=Rt; BACK=Lf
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
    # Main block with lower, less dominant hip; front gable extension
    M(-10.57,6.20,-6.82,6.08,0,4.0); HIP(-10.57,6.20,-6.82,6.08,4.0,5.65,5.4,over=0.18)
    C(-2,-0.37); s.prism([(6.2,-4.5),(6.2,3.76),(10.93,2.4),(10.93,-3.1)],0,3.6,mat="wall")
    GABLE(6.2,10.93,-4.5,3.76,3.6,5.6,axis="u",over=0.3)
    TRIV(10.95,-3.1,2.4,3.6,5.55,gmat="wall")
    # Stained-glass front panel flanked by double-hung under one arch
    WIN(8.5,-0.37,S(10.93,-3.1,10.93,2.4),0.5,1.7,1.0,3.3,"arch")
    for t in (0.16,0.84):
        WIN(8.5,-0.37,S(10.93,-3.1,10.93,2.4),t,0.95,0.95,3.2,"arch")
    # Veranda wrapping front (+u) and north (+v) sides, attached
    s.box(10.93,12.93,-6.43,5.69,0.12,0.3,mat="trim")
    FLAT(10.93,12.93,-6.43,5.69,3.3)
    for v in (-5.75,-3.6,-1.44,0.7,2.86,5.01): s.column(12.78,v,0.3,3.3,0.12)
    s.rail(S(12.85,-6.3,12.85,5.6),0.3,1.1,n=15)
    s.box(-6.0,10.93,6.08,8.08,0.12,0.3,mat="trim")
    FLAT(-6.0,10.93,6.08,8.08,3.3)
    for u in (-5.0,-1.5,2.0,5.5,9.0,10.7): s.column(u,7.93,0.3,3.3,0.12)
    s.rail(S(-6.0,7.98,10.93,7.98),0.3,1.1,n=17)
    # Segmental-arch windows regular on main walls; oval-window door
    for seg in (S(6.2,-6.82,-10.57,-6.82),S(-10.57,6.08,6.2,6.08)):
        for t in (0.2,0.45,0.7,0.9): WIN(-2,-0.37,seg,t,1.05,0.95,3.3,"arch")
    WIN(-2,-0.37,S(-10.57,6.08,-10.57,-6.82),0.5,1.3,0.15,3.2,"door")
    WIN(-2,-0.37,S(-10.57,6.08,-10.57,-6.82),0.5,0.6,2.1,2.95,"disc")
    for u in (-6.0,0.0):
        s.dormer(u,-6.82,"S",3.45,w=1.65,h=1.7,depth=1.7)
        s.dormer(u,6.08,"N",3.45,w=1.65,h=1.7,depth=1.7)
    s.chimney(-3.04,-0.37,5.4,7.0,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Hip roof flattened and shrunk (ridge 6.3 to 5.7m, larger inset), dormers enlarged, terrace steps added at the veranda so the hilltop silhouette is less slab-like.
    s.box(12.93,14.1,-2.2,1.6,0,0.18,mat="trim"); s.box(12.93,13.65,-1.9,1.3,0.18,0.34,mat="trim")
    s.band(-10.57,6.20,-6.82,6.08,3.72,3.98,mat="trim",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 7.0m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
