#!/usr/bin/env python3
"""House at 405 Park Street (91000030), 405 Park St., Socorro.
Evidence: Section 7 + photo east facade viewed. One-story hip-roof interlocking concrete block cast design, porch inset under main roof across north half east main facade two square posts low block wall, low gable dormer centre main facade, large single-hung window leaded squares/diamonds upper flanked double-hung many-pane tops, south large window similar, two square windows under dormer, north two fixed many-pane, rear shed addition, washhouse/garage outbuildings.
MATCH: REASSIGNED to candidate 1 'Keith House' 270.8m2 dist15m south, adjacent to Vigil 407 Park (this is 405 Park); top 'Socorro Public Library' 637.6m2 rejected as library building. Provisional, flagged.
Anchor = footprint ring vertex-mean (-106.89421053,34.05458842), never NRHP point [-106.89403471799994, 34.054731934000074].
Frame: u 18.1m at 4.1deg, v depth 15.3m, front E. Gaps: Identity provisional; leaded glass simplified.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000030"; NAME='House at 405 Park Street'; GERS="b90f147b-feec-42da-b4cd-d64d3449a939"
ANG=4.06; EAVE=3.8; TOTAL=6.0; W=18.1; D=15.3; OU=-2.13; OV=-1.67
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.4, 0.45, 1]; TEXTURE="stucco"
ANCHOR=(-106.89421053,34.05458842)
FOOTPRINTS=[
 {'gersId': 'b90f147b-feec-42da-b4cd-d64d3449a939', 'version': 2, 'outline': [[-106.8941691, 34.0546451], [-106.8943362, 34.0546352], [-106.8943243, 34.0544971], [-106.8941283, 34.0545087], [-106.8941382, 34.0546231], [-106.8941671, 34.0546213], [-106.8941691, 34.0546451]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000006608113ab95ac07eb1529cfe06414040a8e6cd3cb95ac0ef9a4649fe0641402821fd9b3cb95ac0091dcfc2f906414066bbe76539b95ac07aec1d24fa064140adc66d8f39b95ac0960dc6e3fd06414030eaa4083ab95ac01f95acd4fd064140006608113ab95ac07eb1529cfe064140',-106.89421053,34.05458842)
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
    M(-11.18,6.92,-9.32,5.98,0,3.8); HIP(-11.18,6.92,-9.32,5.98,3.8,5.35,6.2,over=0.18)
    # Inset porch across the north half of the east facade only:
    # two square posts, low block wall, roof slab under the main eave
    s.box(6.92,8.92,-0.2,5.52,0.12,0.3,mat="trim"); FLAT(6.92,8.92,-0.2,5.52,3.3)
    for v in (0.4,5.0): s.column(8.72,v,0.3,3.3,0.16)
    M(8.55,8.92,-0.2,5.52,0.3,1.05,mat="wall")
    WIN(-2.13,-1.67,S(6.92,-0.2,6.92,5.52),0.55,1.4,0.15,3.2,"door")
    # Low gable dormer centre of the main (east) facade
    s.dormer(6.92,-1.67,"E",3.3,w=2.1,h=1.75,depth=1.8)
    # Leaded large window south part of east facade + flankers; south
    # large window; two square windows under the dormer
    WIN(-2.13,-1.67,S(6.92,-9.32,6.92,-0.2),0.5,2.0,0.85,3.25)
    s.box(7.0,7.14,-6.6,-2.9,2.45,3.25,mat="accent")
    for t in (0.14,0.86):
        WIN(-2.13,-1.67,S(6.92,-9.32,6.92,-0.2),t,1.0,0.9,3.2)
    WIN(-2.13,-1.67,S(6.92,-9.32,-11.18,-9.32),0.35,1.9,0.85,3.25)
    s.box(-2.2,1.4,-9.46,-9.32,2.45,3.25,mat="accent")
    for t in (0.62,0.85):
        WIN(-2.13,-1.67,S(6.92,-9.32,-11.18,-9.32),t,1.05,0.9,3.2)
    for seg in (S(-11.18,5.98,6.92,5.98),S(-11.18,5.98,-11.18,-9.32)):
        for t in (0.3,0.7): WIN(-2.13,-1.67,seg,t,1.05,0.9,3.2)
    # Rear shed addition
    M(-11.18,-7.0,5.98,8.2,0,2.45,mat="trim"); s.roof_shed_v(-11.18,-7.0,5.98,8.2,2.45,2.95,over=0.15)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Hip roof flattened/shrunk (ridge 6.0 to 5.35m, larger inset), dormer enlarged, leaded panels given mullion strips, rear shed demoted.
    for v in (-5.7,-4.75,-3.8): s.box(7.0,7.2,v,v+0.14,2.45,3.25,mat="trim")
    for u in (-1.3,-0.4,0.5): s.box(u,u+0.14,-9.52,-9.32,2.45,3.25,mat="trim")
    s.band(-11.18,6.92,-9.32,5.98,3.52,3.78,mat="trim",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
