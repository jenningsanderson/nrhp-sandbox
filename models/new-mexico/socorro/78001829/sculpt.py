#!/usr/bin/env python3
"""Atchison, Topeka and Santa Fe Railway Depot (78001829), Off U.S. 60, Magdalena.
Evidence: Section 7 + photo looking southeast viewed. c.1915 long narrow one-story frame depot, pitched roof, Frame Depot No.3 with extra-large freight room, 125x25ft, concrete foundation, shiplap siding painted yellow, red asphalt roof sheeting, single corbeled brick chimney, brackets under gable ends, Santa Fe emblem/Magdalena letters east end, plank freight platform, projecting bay with small gable breaking roofline.
MATCH: REASSIGNED to candidate 1 'Magdalena Village Hall' 444.8m2 40.9x12.9m: nomination says village bought depot for municipal offices/library; length fits 125ft. Top Market Place candidate rejected (Bank/Main St block). Score 4.9/dist35.1m, identity by use+size, flagged provisional.
Anchor = footprint ring vertex-mean (-107.24342805,34.11825260), never NRHP point [-107.24387212499994, 34.117906928000025].
Frame: u 40.5m at -156.9deg, v depth 11.0m, front S. Gaps: Footprint wider than 25ft (platform/additions); lettering not modelled.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001829"; NAME='Atchison, Topeka and Santa Fe Railway Depot'; GERS="a28f22e4-e6fc-45f1-a09d-1c697dd10002"
ANG=-156.90; EAVE=3.6; TOTAL=5.8; W=40.5; D=11.0; OU=0.0; OV=0.0
WALL=[0.85, 0.72, 0.45, 1]; ROOF=[0.55, 0.3, 0.25, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-107.24342805,34.11825260)
FOOTPRINTS=[
 {'gersId': 'a28f22e4-e6fc-45f1-a09d-1c697dd10002', 'version': 2, 'outline': [[-107.2432499, 34.1183699], [-107.2436535, 34.1182264], [-107.2436062, 34.1181353], [-107.2432026, 34.1182788], [-107.2432499, 34.1183699]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005650076891cf5ac057aab0be260f41409483d90498cf5ac00cc3ec0a220f41409586753e97cf5ac06700b90e1f0f41405753a3a190cf5ac0b2e77cc2230f41405650076891cf5ac057aab0be260f4140',-107.24342805,34.11825260)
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
    # Depot body narrower than the footprint; platform takes the front strip
    M(-11.0,11.0,-3.8,5.5,0,4.0); GABLE(-11.0,11.0,-3.8,5.5,4.0,6.2,axis="u",over=0.35)
    M(-20.25,-11.0,-3.8,5.5,0,2.7,mat="trim"); FLAT(-20.25,-11.0,-3.8,5.5,2.7,par=0.18)
    M(11.0,20.25,-3.8,5.5,0,2.7,mat="trim"); FLAT(11.0,20.25,-3.8,5.5,2.7,par=0.18)
    # Projecting operator bay with small gable breaking the roofline
    M(-3.0,3.0,-5.6,-3.8,0,3.3); GABLE(-3.0,3.0,-5.6,-3.8,3.3,4.7,axis="v",over=0.25)
    for t in (0.3,0.7): WIN(0,0.85,S(3.0,-5.6,-3.0,-5.6),t,1.1,1.0,3.0)
    WIN(0,0.85,S(3.0,-5.6,-3.0,-5.6),0.5,1.2,0.85,3.1,"door")
    # Plank freight platform + steps along the front
    s.box(-19.0,19.0,-6.3,-3.8,0,0.7,mat="trim")
    s.steps(S(19.0,-6.3,-19.0,-6.3),0.08,w=3.0,top=0.7,n=4)
    # Regular windows and large freight doors on the front wall plane
    for u in (-8.5,-5.5,5.5,8.5):
        WIN(0,0.85,S(20.25,-3.8,-20.25,-3.8),(20.25-u)/40.5,1.5,0.9,3.45)
    for u in (-16.5,16.5):
        WIN(0,0.85,S(20.25,-3.8,-20.25,-3.8),(20.25-u)/40.5,3.2,0.7,2.55,"door")
    for t in (0.3,0.42,0.58,0.7):
        WIN(0,0.85,S(-20.25,5.5,20.25,5.5),t,1.5,0.9,3.45)
    # Santa Fe emblem disc + station sign panel with letter ticks, east end
    WIN(0,0.85,S(20.25,-3.8,20.25,5.5),0.5,1.1,3.9,5.0,"disc")
    s.box(20.25,20.42,-2.2,3.8,2.55,3.35,mat="accent")
    for v in (-1.7,-0.7,0.3,1.3,2.3,3.1):
        s.box(20.42,20.52,v,v+0.5,2.78,3.12,mat="trim")
    s.brackets(S(11.0,-3.8,-11.0,-3.8),3.85,n=12)
    s.brackets(S(-11.0,5.5,11.0,5.5),3.85,n=12)
    s.chimney(4.05,0.85,5.0,6.6,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Oversized footprint demoted at both ends: compact taller central depot (22m, ridge 6.2m, operator bay) with low trim freight-shed ends and a narrower platform, so the documented depot reads instead of one 40.5m slab; windows/freight doors enlarged.
    for u in (-16.5,16.5): s.box(u-2.1,u+2.1,-4.05,-3.8,2.55,2.8,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.8m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
