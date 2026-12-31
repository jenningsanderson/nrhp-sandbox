#!/usr/bin/env python3
"""Fitch, James Gurden, House (91000035), 311 McCutcheon Ave., Socorro.
Evidence: Section 7 + photo south facade viewed. One-story brick side gable, gabled three-sided bay cutaway corners main south off-centre west decorative patterned shingles front gable, east of bay el flat porch four fluted Corinthian columns, segmental windows Italianate hoods, low stone wall, enlargements 1898-1913, white-painted brick asphalt roof.
MATCH: Top candidate score 106 point-in 'Juan Gurden Fitch House' (James Gurden variant) 262.5m2; accepted.
Anchor = footprint ring vertex-mean (-106.89512460,34.05526882), never NRHP point [-106.89512975399998, 34.05525609000006].
Frame: u 19.7m at -87.2deg, v depth 16.8m, front S. Gaps: Bay/porch within footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000035"; NAME='Fitch, James Gurden, House'; GERS="d05479e4-2236-42e2-9727-d146918d04d0"
ANG=-87.21; EAVE=3.9; TOTAL=6.2; W=19.7; D=16.8; OU=-0.5; OV=-0.02
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.45, 0.4, 0.36, 1]; TEXTURE="stucco"
ANCHOR=(-106.89512460,34.05526882)
FOOTPRINTS=[
 {'gersId': 'd05479e4-2236-42e2-9727-d146918d04d0', 'version': 2, 'outline': [[-106.8950414, 34.055366], [-106.8951547, 34.0553614], [-106.8951515, 34.0553087], [-106.8951238, 34.0553099], [-106.8951224, 34.0552869], [-106.895162, 34.0552853], [-106.8951629, 34.0553018], [-106.8952176, 34.0552995], [-106.8952158, 34.0552679], [-106.8952077, 34.0552682], [-106.8952029, 34.0551876], [-106.8951634, 34.0551892], [-106.895163, 34.0551826], [-106.8951061, 34.0551849], [-106.8951065, 34.0551921], [-106.8950296, 34.0551953], [-106.8950346, 34.0552799], [-106.8950428, 34.0552795], [-106.8950449, 34.0553147], [-106.8950384, 34.055315], [-106.8950414, 34.055366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000150000003a64b95b48b95ac0b9a7ab3b160741401657f0364ab95ac0fb3a151516074140c85d84294ab95ac096d7005b14074140c2b755b549b95ac090d2116514074140b17a76af49b95ac0d8b221a413074140cea78e554ab95ac08bb9b59613074140ec0555594ab95ac079341f21140741406eb3c23e4bb95ac019fed30d1407414033f735374bb95ac06182bf041307414027a83c154bb95ac020c143071307414033b21a014bb95ac08692246310074140e0e46d5b4ab95ac0d48b907010074140b665c0594ab95ac07527333910074140cf7c186b49b95ac0d45d7e4c10074140f8fbc56c49b95ac0b03fe48810074140ed3c3b2a48b95ac04b32bca31007414076f2333f48b95ac026506969130741404ca1986148b95ac0d2510e6613074140e77c676a48b95ac078be558d14074140822a244f48b95ac037fdd98f140741403a64b95b48b95ac0b9a7ab3b16074140',-106.89512460,34.05526882)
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
    # Side gable main roof; gabled three-sided bay off-centre west
    M(-10.35,9.35,-8.42,8.38,0,3.9); GABLE(-10.35,9.35,-8.42,8.38,3.9,5.7,axis="u",over=0.18)
    M(-5.6,-0.4,-9.6,-3.0,0,3.9); GABLE(-5.6,-0.4,-9.6,-3.0,3.9,5.6,axis="v",over=0.2)
    TRI(-5.6,-0.4,-9.62,3.9,5.55,gmat="accent")
    C(-0.5,-0.02); s.prism([(-5.03,-9.6),(-0.97,-9.6),(-1.7,-10.7),(-4.3,-10.7)],0.25,3.5,mat="wall")
    s.pyramid(-3.0,-10.15,1.85,0.8,3.5,4.2,mat="roof")
    WIN(-3,-6,S(-4.3,-10.7,-1.7,-10.7),0.5,1.5,0.95,3.2,"arch")
    # El flat porch east of the bay, four fluted columns, rail
    s.box(0.8,8.76,-10.42,-8.42,0.12,0.3,mat="trim"); FLAT(0.8,8.76,-10.42,-8.42,3.3)
    for u in (1.6,3.9,6.2,8.3):
        s.column(u,-10.27,0.3,3.3,0.14)
        s.box(u-0.24,u+0.24,-10.51,-10.03,2.95,3.3,mat="trim")
    s.rail(S(0.8,-10.35,8.76,-10.35),0.3,1.1,n=13)
    WIN(4,-6,S(8.76,-8.42,0.8,-8.42),0.35,1.4,0.15,3.2,"door")
    # Segmental windows with Italianate hoods, regular on wall planes
    for t in (0.12,0.62,0.85):
        WIN(-0.5,-0.02,S(9.35,-8.42,-10.35,-8.42),t,1.1,0.95,3.25,"arch")
    for seg in (S(-10.35,8.38,9.35,8.38),S(-10.35,8.38,-10.35,-8.42),S(9.35,-8.42,9.35,8.38)):
        for t in (0.18,0.42,0.66,0.88): WIN(-0.5,-0.02,seg,t,1.25,0.85,3.3,"arch")
    s.chimney(2.45,1.66,5.2,6.8,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Side/rear fenestration densified to three hooded segmental windows per wall, patterned-shingle gable given horizontal shingle courses, roof ridge lowered; white-brick colour via baseColorFactor, no diamond texture.
    for h,w in ((4.25,4.4),(4.7,3.5),(5.12,2.5)): s.box(-3.0-w/2,-3.0+w/2,-9.78,-9.62,h,h+0.15,mat="trim")
    for u in (-6.0,0.0,6.0): s.box(u-0.72,u+0.72,8.38,8.64,3.3,3.62,mat="accent")
    for v in (-4.0,1.0,5.5):
        s.box(-10.61,-10.35,v-0.72,v+0.72,3.3,3.62,mat="accent"); s.box(9.35,9.61,v-0.72,v+0.72,3.3,3.62,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.2m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
