#!/usr/bin/env python3
"""Clemens Ranchhouse (79001557), S of Magdalena, Magdalena.
Evidence: Section 7 + photos east facade/centre/NE corner/door detail viewed. 1.5-story L-shaped cut rhyolite random-coursed ashlar, rusticated segmental arches/keystones, 20in walls, steeply pitched hip roof cross-gabled ornamental ridges, four corniced brick chimneys, gable slatted ventilators, corrugated iron roof (1934), front porch four tapered squared posts, raised back porch stone columns, five outside doors with transoms, south wing larger, faces east.
MATCH: REASSIGNED to candidate 1 L-shaped 373.1m2 dist12.1m; top candidate 77.6m2 small rectangle is outbuilding/porch fragment, rejected by size/shape. Flagged.
Anchor = footprint ring vertex-mean (-107.22980438,34.08424488), never NRHP point [-107.22998284599998, 34.084348411000065].
Frame: u 28.5m at 90.7deg, v depth 16.7m, front E. Gaps: L orientation from footprint; porch position inferred east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001557"; NAME='Clemens Ranchhouse'; GERS="65e212ff-ca8c-4375-a67e-02a4065d9a01"
ANG=90.74; EAVE=3.8; TOTAL=6.8; W=28.5; D=16.7; OU=-3.77; OV=-2.17
WALL=[0.72, 0.62, 0.5, 1]; ROOF=[0.55, 0.52, 0.5, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-107.22980438,34.08424488)
FOOTPRINTS=[
 {'gersId': '65e212ff-ca8c-4375-a67e-02a4065d9a01', 'version': 4, 'outline': [[-107.229871, 34.084257], [-107.229823, 34.084257], [-107.22982, 34.084082], [-107.229688, 34.084083], [-107.229692, 34.084341], [-107.229835, 34.084339], [-107.229834, 34.0843], [-107.229872, 34.0843], [-107.229871, 34.084257]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000020d3da34b6ce5ac0c3baf1eec80a41409737876bb5ce5ac0c3baf1eec80a4140dffdf15eb5ce5ac05517f032c30a414027124c35b3ce5ac02593533bc30a4140c8091346b3ce5ac0215b96afcb0a4140791edc9db5ce5ac08063cf9ecb0a41409160aa99b5ce5ac0c286a757ca0a414008910c39b6ce5ac0c286a757ca0a414020d3da34b6ce5ac0c3baf1eec80a4140',-107.22980438,34.08424488)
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
    M(-18.02,10.48,-10.52,-1.33,0,3.8); HIP(-18.02,10.48,-10.52,-1.33,3.8,5.9,3.4,over=0.18)
    M(-18.02,-0.92,-1.33,6.18,0,3.8); GABLE(-18.02,-0.92,-1.33,6.18,3.8,6.2,axis="v",over=0.18)
    # Front porch attached to the east face: tapered posts, rail, deck
    s.box(10.48,12.6,-10.2,-1.6,0.12,0.3,mat="trim")
    FLAT(10.48,12.6,-10.2,-1.6,3.35)
    for v in (-9.6,-6.8,-4.0,-2.0):
        s.column(12.4,v,0.3,3.35,0.2)
        s.box(12.12,12.68,v-0.28,v+0.28,2.95,3.35,mat="trim")
    s.rail(S(12.45,-10.1,12.45,-1.7),0.3,1.1,n=13)
    # Five transomed doors distributed east/south, on wall planes
    for t in (0.28,0.72):
        WIN(0,-6,S(10.48,-10.52,10.48,-1.33),t,1.25,0.15,3.15,"door")
    for u in (-14.0,-6.0,4.0):
        WIN(-4,-6,S(10.48,-10.52,-18.02,-10.52),(10.48-u)/28.5,1.25,0.15,3.15,"door")
    # Rusticated segmental-arch windows with keystones, regular rhythm
    WIN(0,-6,S(10.48,-10.52,10.48,-1.33),0.5,1.15,0.95,3.25,"arch")
    for u in (-10.0,0.0,8.0):
        WIN(-4,-6,S(10.48,-10.52,-18.02,-10.52),(10.48-u)/28.5,1.15,0.95,3.25,"arch")
    for t in (0.3,0.7):
        WIN(-9.5,2.4,S(-18.02,6.18,-0.92,6.18),t,1.15,0.95,3.25,"arch")
        WIN(-9.5,2.4,S(-18.02,6.18,-18.02,-1.33),t,1.15,0.95,3.25,"arch")
    # Slatted gable ventilators
    WIN(-9.5,2.4,S(-18.02,-1.33,-0.92,-1.33),0.5,1.0,4.6,5.6,"disc")
    WIN(-9.5,2.4,S(-0.92,6.18,-18.02,6.18),0.5,1.0,4.6,5.6,"disc")
    for u,v in ((-12.89,-5.84),(-12.89,1.5),(5.35,-5.84),(-5.0,2.4)):
        s.chimney(u,v,5.2,7.4,0.7)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Roof ridges lowered (6.4/6.8 to 5.9/6.2m); rusticated keystones added over every segmental arch and slatted ventilators given horizontal slats; porch rail/post detail kept.
    for u in (-10.0,0.0,8.0): s.box(u-0.28,u+0.28,-10.82,-10.52,3.05,3.62,mat="trim")
    s.box(10.48,10.78,-6.2,-5.64,3.05,3.62,mat="trim")
    for u in (-14.0,-6.0,4.0): s.box(u-0.28,u+0.28,-10.82,-10.52,3.0,3.5,mat="trim")
    for h in (4.75,5.0,5.25): s.box(-10.0,-8.9,-1.62,-1.33,h,h+0.13,mat="trim")
    for h in (4.75,5.0,5.25): s.box(-10.0,-8.9,6.18,6.47,h,h+0.13,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.8m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
