#!/usr/bin/env python3
"""Baca, A. B., House (91000036), 201 School of Mines Rd., Socorro.
Evidence: Section 7 + photo east/north viewed. One-story rectangular adobe white emborregado plaster smooth border, green metal hip roof topped gable, hip dormer centre each facade, front porch three square posts lattice balustrade spindle frieze under main roof more than half main facade, large 1/1 windows, stone wall street, north small flat white trailer-apartment WWII, rear porch room pre-1920, two rear corner additions.
MATCH: Top candidate unnamed 267.6m2 dist11.5m south of point accepted; candidate 1 north is trailer-apartment described in text, rejected. Flagged assumptive nearest.
Anchor = footprint ring vertex-mean (-106.89446280,34.05851480), never NRHP point [-106.89439371799995, 34.05869400600005].
Frame: u 18.5m at 1.1deg, v depth 15.2m, front E. Gaps: Emborregado texture simplified stucco.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000036"; NAME='Baca, A. B., House'; GERS="73cb4cd1-82c0-4555-9baf-4766a163ba74"
ANG=1.06; EAVE=3.9; TOTAL=6.6; W=18.5; D=15.2; OU=2.19; OV=-0.65
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.3, 0.5, 0.38, 1]; ACCENT=[0.25, 0.4, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-106.89446280,34.05851480)
FOOTPRINTS=[
 {'gersId': '73cb4cd1-82c0-4555-9baf-4766a163ba74', 'version': 4, 'outline': [[-106.894538, 34.0584388], [-106.8943369, 34.0584419], [-106.89434, 34.0585797], [-106.8945116, 34.058577], [-106.8945104, 34.0585259], [-106.8945399, 34.0585255], [-106.894538, 34.0584388]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000dfc14f1c40b95ac0a3682fec7a074140c946d6d03cb95ac0a99b30067b0741404ce0d6dd3cb95ac0d1da238a7f07414021f994ad3fb95ac01ea67d737f074140a47b8ca83fb95ac0073cd5c67d074140e5dd472440b95ac0b43d7ac37d074140dfc14f1c40b95ac0a3682fec7a074140',-106.89446280,34.05851480)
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
    M(-7.06,11.44,-8.25,6.95,0,3.9); HIP(-7.06,11.44,-8.25,6.95,3.9,6.3,4.86)
    # Hip roof topped by a small gable at the ridge
    M(-1.5,5.5,-2.9,1.6,5.9,6.7); GABLE(-1.5,5.5,-2.9,1.6,6.7,7.5,axis="u",over=0.2)
    # One hip dormer centred on each facade
    s.dormer(11.44,-0.65,"E",3.35,w=1.5,h=1.5,depth=1.6)
    s.dormer(-7.06,-0.65,"W",3.35,w=1.5,h=1.5,depth=1.6)
    s.dormer(2.19,-8.25,"S",3.35,w=1.5,h=1.5,depth=1.6)
    s.dormer(2.19,6.95,"N",3.35,w=1.5,h=1.5,depth=1.6)
    # Front porch more than half the east facade: three square posts,
    # lattice balustrade, spindle frieze under the main roof
    s.box(11.44,13.44,-7.79,2.2,0.12,0.3,mat="trim"); FLAT(11.44,13.44,-7.79,2.2,3.3)
    for v in (-7.2,-2.8,1.6):
        s.column(13.29,v,0.3,3.3,0.16)
    s.box(11.44,13.44,-7.9,-7.72,2.85,3.3,mat="trim")
    s.box(13.26,13.44,-7.79,2.2,2.85,3.3,mat="trim")
    for i in range(16):
        v=-7.6+i*0.62; s.box(13.3,13.42,v,v+0.16,0.3,1.15,mat="trim")
    s.box(13.28,13.44,-7.79,2.2,1.05,1.22,mat="trim")
    # Large 1/1 windows regular, dark green accent; front door
    WIN(2.19,-0.65,S(11.44,-8.25,11.44,6.95),0.35,1.5,0.15,3.2,"door")
    for t in (0.12,0.62,0.85):
        WIN(2.19,-0.65,S(11.44,-8.25,11.44,6.95),t,1.25,0.85,3.25)
    for seg in (S(11.44,6.95,-7.06,6.95),S(-7.06,-8.25,11.44,-8.25),S(-7.06,6.95,-7.06,-8.25)):
        for t in (0.25,0.55,0.85): WIN(2.19,-0.65,seg,t,1.25,0.85,3.25)
    # Stone wall along the street (east)
    M(14.6,15.0,-8.25,6.95,0,0.85,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.6m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
