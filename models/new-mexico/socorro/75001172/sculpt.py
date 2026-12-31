#!/usr/bin/env python3
"""Bursum House (75001172), 326 Church St., Socorro.
Evidence: Section 7 + photo NE corner viewed. 1887 Eastlake brick, main two-story rectangular, one-story kitchen/porch rear, east wall two-story bay, veranda across front with shed roof + twin secondary gables, steeply pitched roof centre cross gables, copper-plated steel roofing, elaborate wood ornament/finials/filigree, nine turned veranda posts, 1/1 windows plain lintels/lugsills, twin front doors equidistant with stained-glass transoms, dark green doors/trim, white decoration.
MATCH: Top candidate score 50.1, name 'Bursum House' exact, dist 14.9m, area 271.1m2; accepted. Chambon House candidate rejected (different house).
Anchor = footprint ring vertex-mean (-106.89681483,34.05552290), never NRHP point [-106.89665599899996, 34.05568340900004].
Frame: u 18.5m at 1.6deg, v depth 16.5m, front S. Gaps: East bay simplified; filigree not modelled.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001172"; NAME='Bursum House'; GERS="bcb87129-9cc3-4331-8afc-f57bddc05f3b"
ANG=1.57; EAVE=6.4; TOTAL=10.0; W=18.5; D=16.5; OU=-3.87; OV=-0.93
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.55, 0.48, 1]; ACCENT=[0.12, 0.25, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-106.89681483,34.05552290)
FOOTPRINTS=[
 {'gersId': 'bcb87129-9cc3-4331-8afc-f57bddc05f3b', 'version': 2, 'outline': [[-106.896781, 34.0555896], [-106.8969591, 34.0555856], [-106.8969542, 34.0554369], [-106.8968057, 34.0554402], [-106.896807, 34.0554798], [-106.8967718, 34.0554806], [-106.8967735, 34.0555331], [-106.8967571, 34.0555335], [-106.8967584, 34.0555751], [-106.8967805, 34.0555746], [-106.896781, 34.0555896]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000026ab22dc64b95ac0b5ff5c8f1d074140601624c767b95ac07410cf6d1d074140a1c096b267b95ac0ed3e6c8e180741407317bc4365b95ac01df11aaa18074140baf42f4965b95ac0584b4bf619074140673e8cb564b95ac0ff4701fd19074140d89aadbc64b95ac0392c68b51b0741402c3de47764b95ac08d2ac3b81b074140731a587d64b95ac0687cba151d07414032cc09da64b95ac080be88111d07414026ab22dc64b95ac0b5ff5c8f1d074140',-106.89681483,34.05552290)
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
    M(-13.12,2.05,-9.18,7.32,0,6.4); GABLE(-13.12,2.05,-9.18,7.32,6.4,10.0,axis="u")
    # Centre cross gable with finial; twin secondary gables over veranda
    M(-7.5,-3.5,-9.18,-2.0,0,6.4); GABLE(-7.5,-3.5,-9.18,-2.0,6.4,9.4,axis="v",over=0.25)
    s.column(-5.5,-9.3,9.3,10.4,0.06); s.cone(-5.5,-9.3,0.28,9.9,10.5,mat="trim",seg=8)
    M(2.05,5.38,-7.86,6.0,0,3.4); s.roof_shed_v(2.05,5.38,-7.86,6.0,3.4,4.4,over=0.3)
    # Two-story bay on the north wall
    C(-6,0); s.prism([(-8.0,7.32),(-4.0,7.32),(-4.6,8.7),(-7.4,8.7)],0,6.4,mat="wall",cap="roof")
    WIN(-6,4,S(-7.4,8.7,-4.6,8.7),0.5,1.2,0.9,3.1)
    WIN(-6,4,S(-7.4,8.7,-4.6,8.7),0.5,1.2,3.9,6.0)
    # Veranda across the front: nine posts, rail, spindle frieze
    s.box(-12.57,1.5,-11.18,-9.18,0.12,0.3,mat="trim")
    FLAT(-12.57,1.5,-11.18,-9.18,3.35)
    s.box(-12.57,1.5,-11.26,-11.08,2.9,3.35,mat="trim")
    for u in (-12.0,-10.25,-8.5,-6.75,-5.0,-3.25,-1.5,0.25,1.2):
        s.column(u,-11.03,0.3,3.35,0.11)
    s.rail(S(-12.57,-11.05,1.5,-11.05),0.3,1.1,n=17)
    for u0,u1 in ((-9.2,-6.4),(-3.2,-0.4)):
        M(u0,u1,-11.18,-9.18,3.35,4.05); GABLE(u0,u1,-11.18,-9.18,4.05,5.0,axis="v",over=0.15)
        s.column((u0+u1)/2,-11.25,4.9,5.7,0.05)
        WIN((u0+u1)/2,-10,S(u1,-11.18,u0,-11.18),0.5,0.8,3.5,4.35)
    # Twin front doors equidistant; regular dark 1/1 windows both floors
    for t in (0.696,0.300):
        WIN(-5.5,-1,S(2.05,-9.18,-13.12,-9.18),t,1.3,0.15,3.1,"door")
    for t in (0.863,0.500,0.102):
        WIN(-5.5,-1,S(2.05,-9.18,-13.12,-9.18),t,1.0,0.9,3.1)
    for t in (0.863,0.696,0.500,0.300,0.102):
        WIN(-5.5,-1,S(2.05,-9.18,-13.12,-9.18),t,1.0,3.9,6.0)
    for seg in (S(-13.12,7.32,-13.12,-9.18),S(-13.12,7.32,2.05,7.32)):
        for t in (0.3,0.7):
            WIN(-5.5,-1,seg,t,1.0,0.9,3.1); WIN(-5.5,-1,seg,t,1.0,3.9,6.0)
    for t in (0.35,0.65):
        WIN(3.7,-1,S(5.38,-7.86,5.38,6.0),t,0.95,0.9,2.9)
    s.chimney(-10.5,-0.93,8.6,10.4,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.0m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
