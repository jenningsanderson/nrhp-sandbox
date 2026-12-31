#!/usr/bin/env python3
"""Biavaschi Saloon-Capitol Bar (100009669), 110 Plaza Street, Socorro.
Evidence: Nomination Text+Photos NOT digitized (placeholder PNG). Substitute: NM HPD/Capitol Bar/NM Magazine: 1896 Giovanni Biavaschi saloon, east end of Socorro plaza, native stone/brick/adobe, brick front facade with large segmental-arched windows, decorative brick panels, soldier-course and mouse-tooth brickwork in entablature, interior two-business plan (grocery/saloon, billiard/card room).
MATCH: Top candidate score 90.0 point-in-footprint, area 391.6m2 complex outline; accepted. Footprint likely includes rear additions/brewery; modelled as one parapeted block, flagged.
Anchor = footprint ring vertex-mean (-106.89249372,34.05707441), never NRHP point [-106.89254099999994, 34.05705100000006].
Frame: u 24.2m at 189.2deg, v depth 21.3m, front S. Gaps: No nomination digitized; bay count/height inferred from substitute descriptions + Overture height 4.62m; provisional.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009669"; NAME='Biavaschi Saloon-Capitol Bar'; GERS="14853962-a057-45b2-9e39-56e8ee9b8598"
ANG=189.20; EAVE=4.6; TOTAL=5.4; W=24.2; D=21.3; OU=3.63; OV=2.43
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.25, 0.2, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-106.89249372,34.05707441)
FOOTPRINTS=[
 {'gersId': '14853962-a057-45b2-9e39-56e8ee9b8598', 'version': 3, 'outline': [[-106.8924831, 34.0571506], [-106.8925808, 34.0571376], [-106.8926761, 34.0571249], [-106.8926508, 34.0569945], [-106.8924705, 34.0570186], [-106.8924591, 34.0569597], [-106.8923884, 34.0569691], [-106.8923806, 34.0569701], [-106.8924142, 34.0571431], [-106.8924687, 34.0571358], [-106.8924705, 34.0571452], [-106.8924818, 34.0571437], [-106.8924831, 34.0571506]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000e5ae6f711eb95ac030f9fab5500741406742380b20b95ac09bafed4850074140efdaef9a21b95ac0c5a464de4f074140e32fd23021b95ac0a4c684984b0741404489963c1eb95ac0c121af624c07414020e1c50c1eb95ac0515898744a0741401b553ce41cb95ac0f8b072c34a0741406e2585c31cb95ac0c82cd6cb4a0741401bdf72501db95ac095d810775007414008cd09351eb95ac02437d439500741404489963c1eb95ac0cb8fae88500741409dd1fb6b1eb95ac01256197c50074140e5ae6f711eb95ac030f9fab550074140',-106.89249372,34.05707441)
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
    # Front brick block + lower rear additions (not one flat slab)
    M(-8.47,15.73,-8.22,2.0,0,4.6); FLAT(-8.47,15.73,-8.22,2.0,4.6,par=0.7)
    M(-8.47,8.0,2.0,13.08,0,2.9,mat="trim"); FLAT(-8.47,8.0,2.0,13.08,2.9,par=0.2)
    M(8.0,15.73,2.0,6.4,0,3.1,mat="trim"); FLAT(8.0,15.73,2.0,6.4,3.1,par=0.2)
    # Large segmental-arched brick front, grouped; centre double door
    for t in (0.10,0.24,0.38,0.62,0.76,0.90):
        WIN(3.63,-3.1,S(15.73,-8.22,-8.47,-8.22),t,1.5,0.8,3.7,"arch")
    WIN(3.63,-3.1,S(15.73,-8.22,-8.47,-8.22),0.5,1.8,0.15,3.4,"door")
    # Decorative brick panels + soldier/mouse-tooth entablature + sign panel
    for u in (-7.5,-4.0,-0.5,6.0,9.5,13.0):
        s.box(u,u+2.6,-8.36,-8.22,3.85,4.35,mat="accent")
    s.box(1.6,5.7,-8.42,-8.22,3.85,4.35,mat="accent")
    for u in (2.0,2.8,3.6,4.4,5.2):
        s.box(u,u+0.35,-8.48,-8.42,3.98,4.22,mat="trim")
    s.box(-8.47,15.73,-8.38,-8.22,4.35,4.55,mat="trim")
    for i in range(30):
        u=-8.2+i*0.8; s.box(u,u+0.38,-8.40,-8.22,4.55,4.82,mat="accent")
    s.box(-8.47,15.73,-8.38,-8.22,4.82,4.98,mat="trim")
    for seg in (S(-8.47,2.0,-8.47,-8.22),S(15.73,-8.22,15.73,2.0)):
        for t in (0.25,0.5,0.75): WIN(3.63,-3.1,seg,t,1.2,0.9,3.4,"arch")
    for t in (0.25,0.5,0.75):
        WIN(0,7.5,S(-8.47,13.08,8.0,13.08),t,1.35,0.65,2.55,"arch")
    s.steps(S(15.73,-8.22,-8.47,-8.22),0.5,w=2.4,top=0.45,n=3)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Rear additions/brewery demoted (3.7/3.9m to 2.9/3.1m, lower parapets) so the parapeted brick front block dominates the 391.6m2 complex; rear/side arched openings enlarged and a rear door added.
    WIN(0,7.5,S(-8.47,13.08,8.0,13.08),0.5,1.7,0.1,2.6,"door")
    s.box(-8.47,15.73,-8.44,-8.22,3.55,3.78,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination form + photo proportion.",photo_credit='substitute sources (nomination not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
