#!/usr/bin/env python3
"""Hilton, August Holver, House (91000031), 601 Park St., Socorro.
Evidence: Section 7 + photo east facade viewed. 1912 A.H. Hilton 1.5-story bungalow interlocking concrete block cast cut-stone, side gable exposed rafters extends over porch entire main facade, central low shed dormer three paired windows small balcony railing, second walls under side gables stuccoed gray, porch low block wall four square posts raised bases, central door sidelites, sets of three long narrow windows six-pane uppers, rear one-story shed porch west, block garage NW.
MATCH: Top candidate score 37.7 name 'August Holver Hilton House' dist20.6m 254.4m2; accepted.
Anchor = footprint ring vertex-mean (-106.89403749,34.05170135), never NRHP point [-106.89374594499998, 34.05149016000007].
Frame: u 17.1m at 93.2deg, v depth 16.8m, front E. Gaps: Dormer balcony simplified.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000031"; NAME='Hilton, August Holver, House'; GERS="a94a8c88-1278-471b-8b25-816b61e2e110"
ANG=93.21; EAVE=3.9; TOTAL=6.8; W=17.1; D=16.8; OU=-2.2; OV=-2.43
WALL=[0.76, 0.7, 0.62, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.42, 0.44, 0.42, 1]; TEXTURE="stucco"
ANCHOR=(-106.89403749,34.05170135)
FOOTPRINTS=[
 {'gersId': 'a94a8c88-1278-471b-8b25-816b61e2e110', 'version': 2, 'outline': [[-106.8939138, 34.0516097], [-106.893923, 34.0517443], [-106.8940431, 34.0517386], [-106.8940444, 34.0517585], [-106.8940909, 34.0517564], [-106.8940871, 34.0517014], [-106.8941022, 34.0517007], [-106.8940954, 34.0516012], [-106.8939138, 34.0516097]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000005c1c3ae235b95ac004d48a259b0641401a89d00836b95ac09120a68e9f064140baed8c0038b95ac06d78d55e9f06414001cb000638b95ac01f65c405a0064140adc909c938b95ac0eaad26f49f064140a19119b938b95ac02614c7269e06414007126ff838b95ac014d7e7209e06414042a0e9db38b95ac099373dde9a0641405c1c3ae235b95ac004d48a259b064140',-106.89403749,34.05170135)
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
    # Side-gable bungalow: ridge along v, exposed rafter tails at eaves
    M(-10.75,6.35,-10.83,5.97,0,3.9); GABLE(-10.75,6.35,-10.83,5.97,3.9,6.15,axis="v",over=0.32)
    TRIV(6.37,-10.83,5.97,3.9,6.1,gmat="accent")
    TRIV(-10.77,-10.83,5.97,3.9,6.1,gmat="accent")
    for seg in (S(6.35,-10.83,6.35,5.97),S(-10.75,5.97,-10.75,-10.83)):
        s.brackets(seg,3.78,n=12)
    # Full front porch under the extended roof slope (+u side)
    s.box(6.35,8.6,-10.33,5.47,0.12,0.3,mat="trim")
    s.roof_shed_u(6.35,8.75,-10.5,5.65,4.35,3.35,over=0.15)
    for v in (-9.44,-6.63,-3.82,-1.04,1.77,4.58):
        s.column(8.42,v,0.3,3.35,0.16)
        s.box(8.14,8.7,v-0.28,v+0.28,0.3,0.95,mat="wall")
    M(8.3,8.62,-10.33,5.47,0.3,0.95,mat="wall")
    # Central shed dormer with three paired windows + balcony rail
    M(3.6,6.6,-5.4,0.6,4.3,6.0); s.roof_shed_u(3.6,6.75,-5.55,0.75,6.35,5.95,over=0.15)
    for t in (0.22,0.5,0.78):
        WIN(5,-2.43,S(6.6,-5.4,6.6,0.6),t,1.15,4.55,5.85)
    s.rail(S(6.85,-5.3,6.85,0.5),4.3,5.05,n=11)
    # Central door with sidelites; triple long narrow windows flanking
    WIN(-2.2,-2.43,S(6.35,-10.83,6.35,5.97),0.5,1.5,0.15,3.2,"door")
    for t in (0.405,0.595):
        WIN(-2.2,-2.43,S(6.35,-10.83,6.35,5.97),t,0.5,0.9,3.1)
    for t in (0.14,0.22,0.30,0.70,0.78,0.86):
        WIN(-2.2,-2.43,S(6.35,-10.83,6.35,5.97),t,0.88,0.7,3.4)
    for seg in (S(-10.75,5.97,6.35,5.97),S(6.35,-10.83,-10.75,-10.83),
                S(-10.75,5.97,-10.75,-10.83)):
        for t in (0.3,0.7): WIN(-2.2,-2.43,seg,t,1.05,0.9,3.2)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Roof ridge lowered 6.8 to 6.15m with tighter overhang, exposed rafter tails added under both eaves, triple windows widened with trim hoods.
    for i in range(12):
        v=-10.2+i*1.45; s.box(6.35,7.05,v,v+0.22,3.62,3.88,mat="accent"); s.box(-11.45,-10.75,v,v+0.22,3.62,3.88,mat="accent")
    for v in (-7.6,-4.9,1.4,4.1): s.box(6.35,6.6,v-0.62,v+0.62,3.4,3.66,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.8m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
