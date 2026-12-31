#!/usr/bin/env python3
"""Garcia, Juan Nepomuceno, House (91000027), 108 Bernard St., Socorro.
Evidence: Section 7 + photo west/south facades viewed. One-story flat-roof adobe rectangle of rooms around open interior courtyard placita, 20in walls, long Territorial portal entire main west facade chamfered posts, tall 2/2 windows assortment doors lights/sidelights, 1886 Sanborn rectangle single-file rooms placita, some openings closed/new, added rooms enclosed some placita, two small rear corner additions, faces west former plaza south of Juan Jose Baca House.
MATCH: Top candidate score 55.2 name 'Juan Nepomuceno Garcia House' dist3.5m area 1209.3m2 merged placita complex; accepted, modelled as courtyard ring. Opera House footprint north rejected (separate ref).
Anchor = footprint ring vertex-mean (-106.89300280,34.05820296), never NRHP point [-106.89281327599997, 34.05826749400006].
Frame: u 43.0m at -175.4deg, v depth 40.1m, front W. Gaps: Placita partly enclosed in reality; ring simplified.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000027"; NAME='Garcia, Juan Nepomuceno, House'; GERS="d2b8ad50-c21a-417c-8421-c47668d443a5"
ANG=-175.39; EAVE=3.8; TOTAL=4.4; W=43.0; D=40.1; OU=-2.2; OV=-0.78
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.5, 0.45, 0.4, 1]; ACCENT=[0.35, 0.26, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-106.89300280,34.05820296)
FOOTPRINTS=[
 {'gersId': 'd2b8ad50-c21a-417c-8421-c47668d443a5', 'version': 3, 'outline': [[-106.892749, 34.058168], [-106.8928563, 34.0581629], [-106.8928626, 34.0583001], [-106.8927647, 34.0583057], [-106.8927591, 34.0583059], [-106.8927677, 34.0584076], [-106.8931764, 34.0583801], [-106.8931939, 34.0583789], [-106.8932113, 34.0583778], [-106.8932091, 34.0583236], [-106.8932088, 34.0583131], [-106.8932082, 34.0583021], [-106.8931974, 34.0580432], [-106.8931929, 34.0580435], [-106.893181, 34.0580441], [-106.8931701, 34.0580447], [-106.8931646, 34.058045], [-106.8928546, 34.0580615], [-106.8928569, 34.0580395], [-106.8927327, 34.0580464], [-106.8927415, 34.0581685], [-106.892749, 34.058168]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000020000001600000059a2b3cc22b95ac03dd68c0c72074140c421c08e24b95ac096abc4e17107414094b42ca924b95ac0406daf60760741407d618d0e23b95ac0cf55a98f76074140366d10f722b95ac0f9d4569176074140359b221b23b95ac03feb75e679074140c7e358cd29b95ac05d1ec6ff78074140265fbf162ab95ac06323b5f578074140bb7aba5f2ab95ac0fee77aec78074140563f80562ab95ac0e14ad12577074140f61f3e552ab95ac0d5b6bccd7607414038e1b9522ab95ac0e164767176074140d3776d252ab95ac0aae0a6f56d0741403ea18d122ab95ac0681f2bf86d074140261aa4e029b95ac0e59c33fd6d074140f750ecb229b95ac0631a3c026e0741407abcda9b29b95ac02159c0046e07414053c59e8724b95ac00fd4298f6e0741408260449124b95ac027309dd66d07414077a4558822b95ac045d37e106e0741400c923ead22b95ac02594be107207414059a2b3cc22b95ac03dd68c0c7207414005000000a441c01028b95ac0c0e8f2e670074140f151353028b95ac06415809076074140cf25660726b95ac0114537b1760741408115f1e725b95ac002d8800871074140a441c01028b95ac0c0e8f2e670074140',-106.89300280,34.05820296)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OU,D2+OV),(W2+OU,D2+OV)); Bk=((W2+OU,-D2+OV),(-W2+OU,-D2+OV)); Lf=((-W2+OU,-D2+OV),(-W2+OU,D2+OV)); Rt=((W2+OU,D2+OV),(W2+OU,-D2+OV))
FRONT=Lf; BACK=Rt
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
    # Courtyard placita ring, parapeted flat roofs per range
    M(-23.70,-15.96,-20.83,19.27,0,3.8); FLAT(-23.70,-15.96,-20.83,19.27,3.8,par=0.45)
    M(11.56,19.30,-20.83,19.27,0,3.3,mat="trim"); FLAT(11.56,19.30,-20.83,19.27,3.3,par=0.3)
    M(-15.96,11.56,-20.83,-13.61,0,3.3,mat="trim"); FLAT(-15.96,11.56,-20.83,-13.61,3.3,par=0.3)
    M(-15.96,11.56,12.05,19.27,0,3.3,mat="trim"); FLAT(-15.96,11.56,12.05,19.27,3.3,par=0.3)
    # Long Territorial portal the entire main west facade: deep roof,
    # chamfered posts at close spacing, viga ends, rail
    s.box(-26.5,-23.70,-20.2,18.7,0.1,0.28,mat="trim")
    FLAT(-26.7,-23.70,-20.4,18.9,3.35)
    for i in range(13):
        v=-19.3+i*3.15
        s.column(-26.35,v,0.28,3.35,0.17)
        s.box(-26.62,-26.08,v-0.27,v+0.27,2.95,3.35,mat="accent")
    s.rail(S(-26.45,-20.2,-26.45,18.7),0.28,1.05,n=27)
    for i in range(19):
        v=-19.5+i*2.05; s.box(-24.15,-23.70,v,v+0.32,3.45,3.72,mat="accent")
    # Tall 2/2 windows and doors alternating on the west wall plane
    for i in range(7):
        t=0.09+0.135*i
        if i%2==0: WIN(-19.8,-0.78,S(-23.70,19.27,-23.70,-20.83),t,1.5,0.6,3.4)
        else: WIN(-19.8,-0.78,S(-23.70,19.27,-23.70,-20.83),t,1.65,0.1,3.35,"door")
    # Courtyard-facing openings on the inner ring walls
    for seg,c in ((S(-15.96,-13.61,-15.96,12.05),-19.8),(S(11.56,12.05,11.56,-13.61),15.4)):
        for t in (0.2,0.45,0.7,0.9):
            WIN(c,-0.78,seg,t,1.4,0.6,3.05)
    for seg in (S(-15.96,-13.61,11.56,-13.61),S(11.56,12.05,-15.96,12.05)):
        for t in (0.25,0.5,0.75): WIN(-2.2,-0.78,seg,t,1.4,0.6,3.05)
    for seg in (S(-23.70,-20.83,19.30,-20.83),S(19.30,19.27,-23.70,19.27)):
        for i in range(6):
            WIN(-2.2,-0.78,seg,0.1+0.16*i,1.4,0.6,3.05)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Placita openings enlarged throughout (west tall windows/doors and courtyard openings), later east/north/south ranges demoted to 3.3m trim so the west portal range dominates the merged complex.
    s.box(-23.95,-23.7,-20.83,19.27,3.42,3.66,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 4.4m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
