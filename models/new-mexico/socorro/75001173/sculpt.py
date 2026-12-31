#!/usr/bin/env python3
"""Illinois Brewery (75001173), Neal Ave. and 6th St., Socorro.
Evidence: Section 7 + photo facade viewed. Four contiguous sections: one-story stone office north, two-story brew house, three-story stone centre section, two-story ice factory south (plastered adobe first floor stone-faced west, frame/corrugated-iron second), slender paired windows vertical order west wall slight arches, saddle roof two-story, flat single-story, slant metal wash house, large doors + loading platform.
MATCH: Top candidate 'Hammel Museum' dist 7.3m score 32.7 (museum occupies brewery), area 426.8m2 narrow 35.8x17.1m; accepted as nearest<=25m with identity convergence. Footprint may omit east rear extensions, flagged.
Anchor = footprint ring vertex-mean (-106.89094494,34.06274644), never NRHP point [-106.89085760499995, 34.06289641700005].
Frame: u 35.1m at -84.0deg, v depth 15.1m, front W. Gaps: Section heights stepped per text/photo; east extensions not in footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001173"; NAME='Illinois Brewery'; GERS="52255c86-fc37-4351-a8a7-3b3f55dd689e"
ANG=-84.01; EAVE=7.0; TOTAL=10.5; W=35.1; D=15.1; OU=0.59; OV=-2.07
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-106.89094494,34.06274644)
FOOTPRINTS=[
 {'gersId': '52255c86-fc37-4351-a8a7-3b3f55dd689e', 'version': 1, 'outline': [[-106.8909318, 34.0629017], [-106.8910676, 34.06289], [-106.8910279, 34.0625743], [-106.8909399, 34.0625818], [-106.8909445, 34.0626184], [-106.8908701, 34.0626249], [-106.8908832, 34.0627285], [-106.8909347, 34.0627241], [-106.8909438, 34.0627963], [-106.8909307, 34.0627975], [-106.8909385, 34.0628594], [-106.8909266, 34.0628604], [-106.8909318, 34.0629017]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000dafdcf0605b95ac0702eb4290d0841409d21664007b95ac06b9f8ec70c084140b594e29906b95ac0f908466f02084140e64cc92805b95ac0932930ae020841404583143c05b95ac05d1036e103084140fe1e060404b95ac028b5bc17040841409323f83a04b95ac07903cc7c07084140c8d7f91205b95ac0e415e35707084140bce4243905b95ac0a8678bb50908414027e0320205b95ac0a2629cbf09084140d40fea2205b95ac0839fddc60b084140bc8800f104b95ac0531b41cf0b084140dafdcf0605b95ac0702eb4290d084140',-106.89094494,34.06274644)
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
    # Four stepped sections along the west wall (front at -v)
    M(-16.96,-10.5,-9.62,5.48,0,4.2,mat="trim"); FLAT(-16.96,-10.5,-9.62,5.48,4.2,par=0.4)
    M(-10.5,-2.5,-9.62,5.48,0,7.0); GABLE(-10.5,-2.5,-9.62,5.48,7.0,8.0,axis="u",over=0.18)
    M(-2.5,6.5,-9.62,5.48,0,9.5); GABLE(-2.5,6.5,-9.62,5.48,9.5,10.15,axis="u",over=0.18)
    M(6.5,18.14,-9.62,5.48,0,6.2,mat="accent"); s.roof_shed_v(6.5,18.14,-9.62,5.48,6.2,6.75,over=0.18)
    # Corrugated-iron cladding panel on ice-factory upper west wall
    s.box(6.5,18.14,-9.78,-9.62,3.6,6.2,mat="accent")
    # Slender paired arched windows in vertical order, per section/floor,
    # all on the west wall plane and below each section's eave
    for t in (0.35,0.65): WIN(-13.7,-2,S(-10.5,-9.62,-16.96,-9.62),t,1.05,0.9,3.3,"arch")
    for h0,h1 in ((0.9,3.1),(3.9,6.4)):
        for t in (0.3,0.7): WIN(-6.5,-2,S(-2.5,-9.62,-10.5,-9.62),t,1.05,h0,h1,"arch")
    for h0,h1 in ((0.9,3.1),(3.9,6.1),(6.9,9.0)):
        for t in (0.3,0.7): WIN(2.0,-2,S(6.5,-9.62,-2.5,-9.62),t,1.05,h0,h1,"arch")
    for h0,h1 in ((0.9,3.1),(3.9,5.8)):
        for t in (0.3,0.7): WIN(12.3,-2,S(18.14,-9.62,6.5,-9.62),t,1.05,h0,h1,"arch")
    # Large doors + loading platform along the west front
    WIN(-6.5,-2,S(-2.5,-9.62,-10.5,-9.62),0.5,2.2,0.85,3.5,"door")
    WIN(2.0,-2,S(6.5,-9.62,-2.5,-9.62),0.5,2.2,0.85,3.5,"door")
    s.box(-10.5,14.0,-11.8,-9.62,0,0.85,mat="trim")
    for u in (-9.0,-4.0,1.0,6.0,11.0): s.column(u,-11.6,0.85,2.6,0.12)
    FLAT(-10.5,14.0,-11.9,-9.62,2.75)
    # Painted sign panel on the centre section west wall, letter ticks
    s.box(-1.0,5.5,-9.82,-9.62,8.15,9.05,mat="accent")
    for u in (-0.4,0.6,1.6,2.6,3.6,4.6):
        s.box(u,u+0.45,-9.90,-9.82,8.4,8.8,mat="trim")
    for seg,c in ((S(-16.96,5.48,-10.5,5.48),-13.7),(S(-10.5,5.48,-2.5,5.48),-6.5),
                  (S(-2.5,5.48,6.5,5.48),2.0),(S(6.5,5.48,18.14,5.48),12.3)):
        for t in (0.3,0.7): WIN(c,-2,seg,t,0.9,1.0,3.1,"arch")
    s.chimney(2.0,-2.07,10.2,11.6,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Four sections materially differentiated (stucco-trim section, stone wall sections, corrugated accent cladding with vertical ribs on the ice-factory section), roof ridges lowered, arched windows widened.
    for i in range(14):
        u=7.0+i*0.82; s.box(u,u+0.16,-9.92,-9.78,3.6,6.2,mat="trim")
    s.box(-10.5,-2.5,-9.8,-9.62,3.55,3.8,mat="trim"); s.box(-2.5,6.5,-9.8,-9.62,6.55,6.8,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.5m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
