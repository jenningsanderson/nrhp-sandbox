#!/usr/bin/env python3
"""Cooney, Captain Michael, House (91000029), 309 McCutcheon Ave., Socorro.
Evidence: Section 7 + photo south/east viewed. One-story red brick front gable intersecting side gables, east entry porch in el arched frieze three chamfered + four square posts turned balusters, 1/1 windows segmental brick lintels stone/wood sills, three-sided bay below front gable south McCutcheon flared metal roof, low stone wall front.
MATCH: Top candidate score 108.8 point-in name exact-ish 140.5m2; accepted.
Anchor = footprint ring vertex-mean (-106.89493521,34.05528291), never NRHP point [-106.89491315299995, 34.055259430000035].
Frame: u 16.9m at 92.6deg, v depth 10.0m, front S. Gaps: Bay/porch positions from text/photo.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000029"; NAME='Cooney, Captain Michael, House'; GERS="b272d5f4-c884-4369-9c26-447509a34165"
ANG=92.59; EAVE=3.9; TOTAL=6.4; W=16.9; D=10.0; OU=-0.86; OV=-0.53
WALL=[0.58, 0.32, 0.27, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.34, 0.38, 1]; TEXTURE="brick"
ANCHOR=(-106.89493521,34.05528291)
FOOTPRINTS=[
 {'gersId': 'b272d5f4-c884-4369-9c26-447509a34165', 'version': 2, 'outline': [[-106.8948995, 34.0552977], [-106.8949025, 34.055353], [-106.8949637, 34.0553507], [-106.8949624, 34.055328], [-106.8949862, 34.0553271], [-106.8949813, 34.0552371], [-106.8949561, 34.055238], [-106.8949539, 34.0551979], [-106.8948706, 34.055201], [-106.8948759, 34.0552986], [-106.8948995, 34.0552977]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000003b6d8d0846b95ac0a285bafe13074140f4a6221546b95ac0245e9ece15074140dca6d31547b95ac0c52753bb1507414094c95f1047b95ac0cc46e7fc14074140c4d7327447b95ac0908a5af5140741400582a55f47b95ac05003610212074140c436f3f546b95ac08cbfed09120741405ffbb8ec46b95ac069a78bb910074140b949568f45b95ac06eda8cd310074140a11e91a545b95ac0de414706140741403b6d8d0846b95ac0a285bafe13074140',-106.89493521,34.05528291)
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
    # Front gable (south, -v) intersecting side gables; no hip slab
    M(-9.31,7.59,-5.53,4.47,0,3.9); GABLE(-9.31,7.59,-5.53,4.47,3.9,6.2,axis="u")
    M(-6.5,-1.0,-6.6,0.5,0,3.9); GABLE(-6.5,-1.0,-6.6,0.5,3.9,6.4,axis="v",over=0.3)
    TRI(-6.5,-1.0,-6.62,3.9,6.35,gmat="accent")
    WIN(-3.75,-3,S(-1.0,-6.62,-6.5,-6.62),0.5,0.85,4.4,5.5)
    # Three-sided bay below the front gable, flared metal roof
    C(-0.86,-0.53); s.prism([(-5.76,-6.6),(-1.74,-6.6),(-2.4,-7.9),(-5.1,-7.9)],0.25,3.5,mat="wall")
    s.pyramid(-3.75,-7.25,2.15,0.85,3.5,4.15,mat="roof")
    WIN(-3.75,-3,S(-5.1,-7.9,-2.4,-7.9),0.5,1.5,0.95,3.2,"arch")
    # East entry porch in the el: arched frieze, chamfered+square posts
    s.box(0.5,7.59,-7.53,-5.53,0.12,0.3,mat="trim"); FLAT(0.5,7.59,-7.53,-5.53,3.3)
    s.box(0.5,7.59,-7.62,-7.42,2.75,3.3,mat="accent")
    for u in (1.2,3.4,5.6,7.2):
        s.column(u,-7.38,0.3,3.3,0.13)
        WIN(4,-6,S(u-0.85,-7.64,u+0.85,-7.64),0.5,1.1,2.72,3.32,"arch")
    s.rail(S(0.5,-7.45,7.59,-7.45),0.3,1.1,n=11)
    WIN(4,-3,S(7.59,-5.53,0.5,-5.53),0.45,1.4,0.15,3.2,"door")
    # Segmental-lintel windows regular on actual walls
    for t in (0.18,0.82):
        WIN(-0.86,-0.53,S(7.59,-5.53,-9.31,-5.53),t,1.1,0.95,3.25,"arch")
    for seg in (S(-9.31,4.47,7.59,4.47),S(-9.31,4.47,-9.31,-5.53),S(7.59,-5.53,7.59,4.47)):
        for t in (0.3,0.7): WIN(-0.86,-0.53,seg,t,1.1,0.95,3.25,"arch")
    s.chimney(-2.55,0.47,5.6,7.1,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
