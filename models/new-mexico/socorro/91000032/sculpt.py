#!/usr/bin/env python3
"""House at 303 Eaton Avenue (91000032), 303 Eaton Ave., Socorro.
Evidence: Section 7 + photo east facade viewed. One-story adobe two sections face east extend north/south front line: main south symmetrical centre-hall truncated hip Territorial/Victorian, north linear flat-roof Spanish-Pueblo wing; portal entire main front white chamfered posts scrolled brackets corner posts, low centre gable round vent, four Territorial windows two each side central entrance molded crowns, dark brown wood, asphalt truncated hip cresting fleur-de-lys, two symmetrical Victorian brick chimneys, north wing flat corrugated metal multiple doors irregular metal casements.
MATCH: Top candidate 'Abeytia Aniceto House' 478.2m2 dist10.4m complex outline fits two-section property; accepted, name is alternate owner. Flagged merged sections.
Anchor = footprint ring vertex-mean (-106.89793450,34.05543934), never NRHP point [-106.89768284799999, 34.05557738400006].
Frame: u 35.8m at 14.1deg, v depth 30.2m, front E. Gaps: Section split approximate within merged footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000032"; NAME='House at 303 Eaton Avenue'; GERS="abfd11a2-a881-4b15-b1e4-4b4cb0baae66"
ANG=14.08; EAVE=4.0; TOTAL=6.2; W=35.8; D=30.2; OU=0.07; OV=4.31
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.26, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-106.89793450,34.05543934)
FOOTPRINTS=[
 {'gersId': 'abfd11a2-a881-4b15-b1e4-4b4cb0baae66', 'version': 2, 'outline': [[-106.8979168, 34.0553424], [-106.8977171, 34.0553842], [-106.8977525, 34.0555005], [-106.8977794, 34.0554949], [-106.8978246, 34.0556433], [-106.8978864, 34.0556304], [-106.8978412, 34.055482], [-106.897938, 34.0554617], [-106.8979432, 34.0554788], [-106.8979969, 34.0554676], [-106.8979916, 34.0554505], [-106.8981284, 34.0554219], [-106.8981114, 34.0553663], [-106.898056, 34.0553779], [-106.8980509, 34.0553611], [-106.8979869, 34.0553745], [-106.897992, 34.0553912], [-106.8979289, 34.0554044], [-106.8979207, 34.0553773], [-106.8979271, 34.0553759], [-106.8979168, 34.0553424]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000015000000dba1067877b95ac0840ab37515074140d6636c3274b95ac089db57d416074140bed9e6c674b95ac0b134f0a31a0741407181ba3775b95ac0224cf6741a074140d6a24ff575b95ac0eaded4511f0741407ce184f876b95ac0ea549ee51e07414017c0ef3a76b95ac022c2bf081a0741407bf5f1d077b95ac01dd7755e19074140996ac1e677b95ac088cfe7ed19074140335afdc778b95ac06afef38f190741404b85c2b178b95ac0ff05820019074140f7668aef7ab95ac0b8fd9710180741408cca3ca87ab95ac078e62f3e16074140807edfbf79b95ac0e9b57e9f160741402d697baa79b95ac03cfc90121607414022ef0b9e78b95ac02444f98216074140750470b378b95ac03c3e100f1707414087e8c6aa77b95ac0fa06cb7d17074140b139628877b95ac06c38769a160741404c2c3aa377b95ac048beb78e16074140dba1067877b95ac0840ab37515074140',-106.89793450,34.05543934)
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
    # Two sections on the footprint outline: main south truncated-hip,
    # north flat-roof wing, low west rear arm
    M(-1.0,18.0,-10.8,2.5,0,4.0); HIP(-1.0,18.0,-10.8,2.5,4.0,5.75,7.0,over=0.18)
    s.box(5.5,11.5,-5.9,-2.4,5.62,5.82,mat="roof")
    M(9.4,15.4,2.5,19.4,0,3.05,mat="trim"); FLAT(9.4,15.4,2.5,19.4,3.05,par=0.28)
    M(-17.8,0.3,-3.9,2.5,0,2.85,mat="trim"); FLAT(-17.8,0.3,-3.9,2.5,2.85,par=0.25)
    # Portal the entire main east front: posts, brackets, roof slab
    s.box(18.0,20.3,-10.6,2.3,0.1,0.28,mat="trim"); FLAT(18.0,20.45,-10.75,2.45,3.35)
    for v in (-10.0,-7.6,-5.2,-2.8,-0.4,1.9):
        s.column(20.15,v,0.28,3.35,0.15)
        s.box(19.9,20.4,v-0.25,v+0.25,2.95,3.35,mat="accent")
    # Low centre gable on the east front with round vent
    M(17.6,20.45,-6.9,-1.4,3.35,4.35); GABLE(17.6,20.45,-6.9,-1.4,4.35,5.35,axis="u",over=0.2)
    WIN(18,-4.15,S(20.45,-6.9,20.45,-1.4),0.5,0.95,4.15,5.1,"disc")
    # Four Territorial windows, two each side of the central entrance
    WIN(8,-4.15,S(18.0,-10.8,18.0,2.5),0.5,1.5,0.15,3.25,"door")
    for t in (0.14,0.31,0.69,0.86):
        WIN(8,-4.15,S(18.0,-10.8,18.0,2.5),t,1.1,0.85,3.3)
        s.box(18.0,18.22,-10.8+13.3*t-0.7,-10.8+13.3*t+0.7,3.32,3.55,mat="accent")
    # North wing: flat roof, multiple doors + irregular casements east
    for t in (0.18,0.5,0.82):
        WIN(12.4,11,S(15.4,2.5,15.4,19.4),t,1.35,0.1,2.85,"door")
    for t in (0.34,0.66):
        WIN(12.4,11,S(15.4,2.5,15.4,19.4),t,1.15,0.8,2.7)
    for t in (0.3,0.7):
        WIN(12.4,11,S(15.4,19.4,9.4,19.4),t,1.15,0.8,2.7)
        WIN(-8,-0.7,S(-17.8,2.5,0.3,2.5),t,1.05,0.9,3.0)
    s.chimney(4.0,-4.15,5.2,7.0,0.75); s.chimney(13.0,-4.15,5.2,7.0,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # North and west wings demoted (trim, lower) against the main truncated-hip block (ridge lowered), north wing given west-face doors/windows and canales so it no longer reads blank.
    for t in (0.22,0.55,0.85): WIN(12.4,11,S(9.4,19.4,9.4,2.5),t,1.2,0.75,2.75)
    WIN(12.4,11,S(9.4,19.4,9.4,2.5),0.4,1.35,0.1,2.85,"door")
    for v in (5.0,9.0,13.0,17.0): s.box(15.4,15.95,v,v+0.34,2.78,3.02,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 6.2m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
