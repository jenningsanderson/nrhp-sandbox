#!/usr/bin/env python3
"""Gutierrez House (82003329), 3rd and Popular Sts., Magdalena.
Evidence: Text PDF NOT digitized; description from Block 18 sheet in 82003333 text (#94) + photo Third/Poplar viewed. NE corner Third/Poplar, 1.5-story rectangular gable roof, stone walls/foundation now stuccoed, wood porch across front partly enclosed, fishscale gable ends, centre front door oval window top/side lights, double-hung flat brick arches brick sills, side bay window, rear gabled dormer.
MATCH: REASSIGNED to candidate 1 named 'Gutierrez House' exact 284.3m2 dist81.7m; thin split footprints near NRHP point rejected. Wikipedia coord 34.11667,-107.23861 at named footprint. Flagged.
Anchor = footprint ring vertex-mean (-107.23867402,34.11665217), never NRHP point [-107.23951428099997, 34.11708488700003].
Frame: u 17.5m at 24.0deg, v depth 17.0m, front S. Gaps: Own text not digitized; cross-ref sheet used.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003329"; NAME='Gutierrez House'; GERS="b0d3cb9a-272f-4ba6-9b7d-5ecd4fc5ac2a"
ANG=24.01; EAVE=3.8; TOTAL=6.8; W=17.5; D=17.0; OU=-1.89; OV=-1.5
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.45, 0.4, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-107.23867402,34.11665217)
FOOTPRINTS=[
 {'gersId': 'b0d3cb9a-272f-4ba6-9b7d-5ecd4fc5ac2a', 'version': 2, 'outline': [[-107.2386676, 34.1167238], [-107.2388104, 34.1166708], [-107.2387345, 34.1165308], [-107.2385619, 34.1165949], [-107.2386199, 34.1167019], [-107.2386498, 34.1166908], [-107.2386676, 34.1167238]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000005927785446cf5ac01ad533cef00e4140767c6aab48cf5ac0f7329b11ef0e4140537b116d47cf5ac0057d337bea0e414095a4219944cf5ac0b130e994ec0e414030ab668c45cf5ac0c7f07d16f00e41409b8ccf0946cf5ac03edf60b9ef0e41405927785446cf5ac01ad533cef00e4140',-107.23867402,34.11665217)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OU,D2+OV),(W2+OU,D2+OV)); Bk=((W2+OU,-D2+OV),(-W2+OU,-D2+OV)); Lf=((-W2+OU,-D2+OV),(-W2+OU,D2+OV)); Rt=((W2+OU,D2+OV),(W2+OU,-D2+OV))
FRONT=Bk; BACK=F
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
    M(-10.64,6.86,-10.0,7.0,0,3.8); GABLE(-10.64,6.86,-10.0,7.0,3.8,6.0,axis="u",over=0.18)
    # Fishscale gable ends
    TRIV(-10.66,-10.0,7.0,3.8,5.95,gmat="accent")
    TRIV(6.88,-10.0,7.0,3.8,5.95,gmat="accent")
    WIN(-1.89,-1.5,S(-10.66,7.0,-10.66,-10.0),0.5,0.85,4.4,5.5)
    WIN(-1.89,-1.5,S(6.88,-10.0,6.88,7.0),0.5,0.85,4.4,5.5)
    # Front porch across, partly enclosed at one end
    s.box(-10.12,6.33,-12.0,-10.0,0.12,0.3,mat="trim")
    FLAT(-10.12,6.33,-12.0,-10.0,3.3)
    for u in (-9.4,-6.3,-3.2,-0.1,3.0,5.9): s.column(u,-11.85,0.3,3.3,0.12)
    s.rail(S(-10.12,-11.9,1.0,-11.9),0.3,1.1,n=13)
    M(1.2,6.33,-12.0,-11.75,0.3,3.3,mat="accent")
    for t in (0.25,0.5,0.75):
        WIN(3.7,-11,S(6.33,-12.0,1.2,-12.0),t,0.95,1.1,2.9)
    # Centre front door with oval window + sidelights, on front plane
    WIN(-1.89,-1.5,S(6.86,-10.0,-10.64,-10.0),0.5,1.5,0.15,3.15,"door")
    WIN(-1.89,-1.5,S(6.86,-10.0,-10.64,-10.0),0.5,0.62,2.15,3.0,"disc")
    for t in (0.415,0.585):
        WIN(-1.89,-1.5,S(6.86,-10.0,-10.64,-10.0),t,0.5,0.9,3.0)
    for t in (0.16,0.32,0.68,0.84):
        WIN(-1.89,-1.5,S(6.86,-10.0,-10.64,-10.0),t,1.3,0.8,3.25)
    # Side bay window on the east wall
    C(-1.89,-1.5); s.prism([(6.86,-4.5),(6.86,-0.5),(8.1,-1.3),(8.1,-3.7)],0.25,3.4,mat="wall",cap="roof")
    WIN(-1.89,-1.5,S(8.1,-3.7,8.1,-1.3),0.5,1.3,0.95,3.1)
    for seg in (S(-10.64,7.0,6.86,7.0),S(-10.64,7.0,-10.64,-10.0)):
        for t in (0.2,0.5,0.8): WIN(-1.89,-1.5,seg,t,1.3,0.8,3.25)
    s.dormer(-5.39,7.0,"N",3.9,w=1.5,h=1.5,depth=1.5)
    s.chimney(-3.64,-1.5,5.8,7.4,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Roof ridge lowered 6.8 to 6.0m with tighter overhang; openings enlarged (1.05 to 1.35m) and side/rear walls densified to three windows each.
    for h in (4.3,4.75,5.2): s.box(-10.82,-10.66,-6.5,3.5,h,h+0.14,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.8m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
