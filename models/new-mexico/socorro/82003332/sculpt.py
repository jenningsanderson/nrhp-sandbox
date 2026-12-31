#!/usr/bin/env python3
"""Ilfeld Warehouse (82003332), Main St., Magdalena.
Evidence: Section 7 + photo view NW viewed. North end Main, 1913 two-story red brick stone foundation gable roof, east street facade stepped parapet following roofline, centre door symmetrically placed double-hung, large painted Ilfeld sign, covered wood loading dock east + north, 6/4 windows concrete sills/lintels, west blank small eave windows, two brick chimneys, wooden hip-roof pavilion centre, rear hip.
MATCH: Top candidate score 106.3 point-in-footprint name 'Charles Ilfield Company Warehouse' 976.7m2; accepted (spelling variant).
Anchor = footprint ring vertex-mean (-107.24447490,34.11833163), never NRHP point [-107.24442579199996, 34.11834762400008].
Frame: u 40.6m at 24.9deg, v depth 25.1m, front E. Gaps: Loading dock as platform; sign lettering not modelled.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003332"; NAME='Ilfeld Warehouse'; GERS="1d70516b-5c6c-4ed6-96b7-b9e65d5ffa5d"
ANG=24.93; EAVE=7.4; TOTAL=9.6; W=40.6; D=25.1; OU=0.76; OV=-3.96
WALL=[0.6, 0.33, 0.27, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.25, 0.28, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-107.24447490,34.11833163)
FOOTPRINTS=[
 {'gersId': '1d70516b-5c6c-4ed6-96b7-b9e65d5ffa5d', 'version': 2, 'outline': [[-107.2441923, 34.1182762], [-107.2442935, 34.118455], [-107.2444182, 34.1184067], [-107.2444334, 34.1184336], [-107.2447063, 34.1183278], [-107.2446906, 34.1183], [-107.24459, 34.1181221], [-107.2441923, 34.1182762]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000008000000d79bbdd8a0cf5ac09472adac230f414006483481a2cf5ac01a868f88290f414005e33b8ca4cf5ac04b1064f3270f414035c3fccba4cf5ac0b05f0bd5280f414003e89c44a9cf5ac0949a875d250f4140df28c302a9cf5ac0f38e5374240f41406fbbd05ca7cf5ac0a937fe9f1e0f4140d79bbdd8a0cf5ac09472adac230f4140',-107.24447490,34.11833163)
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
    M(-19.54,21.06,-16.51,8.59,0,7.4)
    # Gable roof, ridge along u so the east street facade is the gable end
    GABLE(-19.54,21.06,-16.51,8.59,7.4,9.9,axis="u")
    # Stepped east parapet following the roofline
    s.box(21.06,21.45,-16.51,8.59,7.1,7.9,mat="wall")
    s.box(21.06,21.45,-12.5,4.6,7.9,8.7,mat="wall")
    s.box(21.06,21.45,-8.5,0.6,8.7,9.5,mat="wall")
    s.box(21.06,21.45,-5.5,-2.4,9.5,10.15,mat="wall")
    # East facade: centre door, symmetric double-hung windows both floors
    for t in (0.16,0.34,0.66,0.84):
        WIN(0.76,-3.96,S(21.06,-16.51,21.06,8.59),t,1.15,0.95,3.3)
        WIN(0.76,-3.96,S(21.06,-16.51,21.06,8.59),t,1.15,4.2,6.7)
    WIN(0.76,-3.96,S(21.06,-16.51,21.06,8.59),0.5,1.8,0.15,3.4,"door")
    # Large painted sign panel on the east facade, letter ticks
    s.box(21.06,21.28,-11.0,3.1,5.55,6.6,mat="accent")
    for v in (-10.2,-8.4,-6.6,-4.8,-3.0,-1.2,0.6,2.2):
        s.box(21.28,21.38,v,v+0.95,5.85,6.3,mat="trim")
    # Covered loading docks east + north: decks, canopy roofs, posts
    s.box(21.06,23.5,-15.3,7.3,0,0.85,mat="trim")
    FLAT(21.06,23.7,-15.3,7.3,3.7)
    for v in (-14.0,-9.0,-4.0,1.0,6.0): s.column(23.5,v,0.85,3.7,0.13)
    s.box(-10.0,18.0,8.59,10.9,0,0.85,mat="trim")
    FLAT(-10.0,18.0,8.59,11.1,3.7)
    for u in (-8.0,-2.0,4.0,10.0,16.0): s.column(u,10.9,0.85,3.7,0.13)
    # Long side windows regular; west blank wall with small eave windows
    for seg in (S(-19.54,8.59,21.06,8.59),S(21.06,-16.51,-19.54,-16.51)):
        for i in range(7):
            t=0.1+0.133*i
            WIN(0.76,-3.96,seg,t,1.1,1.0,3.3); WIN(0.76,-3.96,seg,t,1.1,4.2,6.7)
    for t in (0.3,0.5,0.7):
        WIN(0.76,-3.96,S(-19.54,8.59,-19.54,-16.51),t,0.9,5.6,6.9)
    # Wooden hip-roof pavilion at the centre of the roof
    M(-0.84,2.36,-5.56,-2.36,9.3,10.5)
    s.pyramid(0.76,-3.96,1.9,1.9,10.5,11.7,mat="roof")
    s.chimney(-10.61,-3.96,8.4,10.3,0.75); s.chimney(12.13,-3.96,8.4,10.3,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.6m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
