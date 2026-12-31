#!/usr/bin/env python3
"""Sagrada Familia de Lemitar Church, Los Dulces Nombres (83001631), Off I-25, Lemitar.
Evidence: Section 7 + photos interior/entrance viewed. Early/mid-1830s modified cruciform adobe, flat earth roof covered pitched corrugated galvanized metal 1940s, sacristy north/west, adobe plaster walls 3ft, concrete footing, compound wall/camposanto south, twin bell towers concrete cupolas wooden Latin crosses c.1960, scalloped parapet facade 21ft, central cross, double-storied towers slatted vents blue false Roman arches, rectangular stained casement above double entrance, low concrete porch, tall narrow stained windows nave/transept, long axis 80ft+ transept 54ft, apse tapers north.
MATCH: Candidate 0 named exact 236.6m2 dist84.5m, cruciform-ish outline fits 80x54ft; nearer 109m2 rectangle rejected. Flagged.
Anchor = footprint ring vertex-mean (-106.90765081,34.16073752), never NRHP point [-106.90848436699997, 34.16032506400006].
Frame: u 26.4m at -80.4deg, v depth 15.5m, front S. Gaps: Apse taper/sacristy simplified; compound wall not modelled.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001631"; NAME='Sagrada Familia de Lemitar Church, Los Dulces Nombres'; GERS="412d9854-d54e-4e65-9b1d-bb6cf5340b74"
ANG=-80.44; EAVE=6.4; TOTAL=8.6; W=26.4; D=15.5; OU=2.66; OV=-0.11
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.58, 0.56, 0.54, 1]; ACCENT=[0.35, 0.45, 0.65, 1]; TEXTURE="stucco"
ANCHOR=(-106.90765081,34.16073752)
FOOTPRINTS=[
 {'gersId': '412d9854-d54e-4e65-9b1d-bb6cf5340b74', 'version': 1, 'outline': [[-106.9076953, 34.1607736], [-106.9077435, 34.1607669], [-106.9077318, 34.1607092], [-106.907683, 34.160716], [-106.9076578, 34.1605913], [-106.9075849, 34.1606014], [-106.9076099, 34.1607254], [-106.9075653, 34.1607315], [-106.907577, 34.1607893], [-106.9076223, 34.160783], [-106.907633, 34.1608364], [-106.9077059, 34.1608263], [-106.9076953, 34.1607736]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000e80e07ae17ba5ac0b407b53a94144140056a317818ba5ac0c0e380029414414082a21e4718ba5ac04a157b1e92144140a708707a17ba5ac0d3f885579214414065bdbd1017ba5ac0d5c276418e144140fbf5f9de15ba5ac08d5830968e144140a781d54716ba5ac0795160a692144140019fc48c15ba5ac0f0f78bd9921441408466d7bd15ba5ac0fb8568be94144140b3e7d77b16ba5ac05b608f89941441404ef1b8a816ba5ac0d100834996144140b8b87cda17ba5ac0186bc9f495144140e80e07ae17ba5ac0b407b53a94144140',-106.90765081,34.16073752)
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
    M(-10.54,15.86,-4.45,4.23,0,6.4); GABLE(-10.54,15.86,-4.45,4.23,6.4,7.9,axis="u",over=0.15)
    M(3.98,12.69,-7.86,7.64,0,6.8); GABLE(3.98,12.69,-7.86,7.64,6.8,7.65,axis="v",over=0.15)
    # Scalloped parapet facade at the nave front (-u end)
    M(-11.3,-10.54,-4.45,4.23,0,7.6)
    for i in range(6):
        v=-4.45+i*1.45
        s.cyl(-10.92,v+0.72,0.86,7.6,8.45,mat="wall",seg=12)
    M(-11.35,-10.54,-1.6,1.4,7.6,8.7)
    s.column(-10.95,-0.11,8.7,10.1,0.06)
    s.box(-11.01,-10.89,-0.61,0.39,9.55,9.7,mat="trim")
    # Twin towers flanking the facade, cupolas, crosses, slatted vents,
    # blue false arches on the tower fronts
    for v0,v1 in ((-7.6,-3.9),(3.7,7.4)):
        M(-12.6,-9.4,v0,v1,0,8.3)
        s.band(-12.6,-9.4,v0,v1,4.0,4.25,mat="trim",off=0.06)
        s.cone(-11.0,(v0+v1)/2,1.95,8.3,10.4,mat="roof",seg=12)
        s.column(-11.0,(v0+v1)/2,10.4,11.3,0.05)
        s.box(-11.06,-10.94,(v0+v1)/2-0.4,(v0+v1)/2+0.4,10.85,11.0,mat="trim")
        WIN(-11.0,(v0+v1)/2,S(-12.6,v1,-12.6,v0),0.5,1.15,5.2,7.6,"arch")
        for h in (6.0,6.45,6.9):
            s.box(-12.78,-12.6,(v0+v1)/2-0.45,(v0+v1)/2+0.45,h,h+0.18,mat="trim")
        WIN(-11.0,(v0+v1)/2,S(-12.6,v1,-12.6,v0),0.5,1.0,1.2,3.4,"arch")
    # Double entrance + stained casement above, low porch
    WIN(-8,-0.11,S(-11.3,4.23,-11.3,-4.45),0.5,2.0,0.1,3.6,"door")
    WIN(-8,-0.11,S(-11.3,4.23,-11.3,-4.45),0.5,1.25,4.3,6.9,"arch")
    s.box(-12.6,-11.3,-2.4,2.2,0,0.35,mat="trim")
    FLAT(-12.6,-11.3,-2.4,2.2,3.9)
    for v in (-2.1,1.9): s.column(-12.45,v,0.35,3.9,0.13)
    # Tall narrow stained windows nave + transept, on wall planes
    for seg in (S(15.86,-4.45,-10.54,-4.45),S(-10.54,4.23,15.86,4.23)):
        for t in (0.22,0.45,0.68,0.88): WIN(2.66,-0.11,seg,t,1.0,1.8,5.6,"arch")
    for seg in (S(3.98,-7.86,12.69,-7.86),S(12.69,7.64,3.98,7.64)):
        WIN(8.3,-0.11,seg,0.5,1.1,1.8,5.8,"arch")
    WIN(8.3,-0.11,S(15.86,-4.45,15.86,4.23),0.5,1.1,1.8,5.4,"arch")
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Nave/transept roof planes lowered and tightened (ridges 8.6/8.2 to 7.9/7.7m), scalloped parapet enlarged with trim coping, tapered apse prism added at the east end.
    C(8,-0.11); s.prism([(15.86,-4.45),(15.86,4.23),(17.9,2.2),(17.9,-2.4)],0,5.6,mat="wall",cap="roof")
    WIN(8,-0.11,S(17.9,-2.4,17.9,2.2),0.5,1.15,1.8,4.9,"arch")
    s.box(-11.42,-10.42,-4.45,4.23,7.42,7.62,mat="trim")
    s.band(-10.54,15.86,-4.45,4.23,6.12,6.4,mat="trim",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
