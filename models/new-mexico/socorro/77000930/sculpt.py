#!/usr/bin/env python3
"""Val Verde Hotel (77000930), 203 Manzanares St., Socorro.
Evidence: Section 7 + photo patio/mid-section viewed. 1919, 140x140ft U-shaped yellow concrete brick, Spanish Mission Revival, three-story central section flanked by one-story wings forming patio, arcade enclosing patio three sides, high arched facade above upper story with flagpole/weathervane, two silver cement domes over portal ends, flat roof canales, French-door entry blue sash, 6/3 windows blue sash.
MATCH: Top candidate score 61.1 name exact dist 3.9m area 1289.1m2 45x44m fits 140ft square; accepted. U modelled with open patio void.
Anchor = footprint ring vertex-mean (-106.89006792,34.05790993), never NRHP point [-106.88998735299998, 34.05786012400006].
Frame: u 44.8m at 96.4deg, v depth 43.1m, front S. Gaps: Patio arcade simplified to arch row; canales/urns not modelled.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000930"; NAME='Val Verde Hotel'; GERS="b2769f3c-8009-4c95-ad2d-43ec760502f1"
ANG=96.37; EAVE=4.2; TOTAL=11.0; W=44.8; D=43.1; OU=-5.67; OV=0.57
WALL=[0.82, 0.72, 0.52, 1]; ROOF=[0.72, 0.73, 0.75, 1]; ACCENT=[0.15, 0.25, 0.6, 1]; TEXTURE="stucco"
ANCHOR=(-106.89006792,34.05790993)
FOOTPRINTS=[
 {'gersId': 'b2769f3c-8009-4c95-ad2d-43ec760502f1', 'version': 2, 'outline': [[-106.8901358, 34.0580494], [-106.8903255, 34.0580319], [-106.8902725, 34.0576367], [-106.8901489, 34.0576481], [-106.8901882, 34.0579418], [-106.8901305, 34.0579471], [-106.8901222, 34.0578852], [-106.8900021, 34.0578962], [-106.8900104, 34.0579581], [-106.8899602, 34.0579627], [-106.8899207, 34.0576685], [-106.8898081, 34.0576788], [-106.8898611, 34.0580746], [-106.8900315, 34.058059], [-106.8900324, 34.0580652], [-106.8901366, 34.0580556], [-106.8901358, 34.0580494]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000011000000ec7f25fcf7b85ac0b646a9296e074140df52ce17fbb85ac0f84fdc966d074140cd018239fab85ac052c6aea36007414081841733f8b85ac099165003610741403f92edd7f8b85ac023090ca36a07414004abeae5f7b85ac0f3b281cf6a074140639c1ac3f7b85ac0127640c868074140c4375ecbf5b85ac006c886246907414064462eeef5b85ac0e704c82b6b074140776fa01bf5b85ac0a5715e526b07414024a2f375f4b85ac033c170ae61074140d14dac9df2b85ac015d6d70462074140e39ef87bf3b85ac038dd0dfd6e0741403b3aae46f6b85ac0861e317a6e0741405898744af6b85ac0928433ae6e074140407e80fff7b85ac0c2acab5d6e074140ec7f25fcf7b85ac0b646a9296e074140',-106.89006792,34.05790993)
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
    M(-28.07,-13.73,-20.98,22.12,0,3.85); FLAT(-28.07,-13.73,-20.98,22.12,3.85,par=0.45)
    M(2.39,16.73,-20.98,22.12,0,3.85); FLAT(2.39,16.73,-20.98,22.12,3.85,par=0.45)
    M(-13.73,2.39,2.73,22.12,0,9.4); FLAT(-13.73,2.39,2.73,22.12,9.4,par=0.5)
    # High arched Mission facade over the patio face of the centre block
    M(-13.73,2.39,2.3,2.73,9.4,10.5)
    M(-10.5,-0.8,2.3,2.73,10.5,11.6); M(-8.5,-2.8,2.3,2.73,11.6,12.4)
    s.box(-13.73,2.39,2.18,2.3,10.32,10.5,mat="trim"); s.box(-8.5,-2.8,2.18,2.3,12.22,12.4,mat="trim")
    s.column(-5.67,2.5,12.4,15.2,0.05)
    s.box(-5.72,-5.62,2.5,3.7,14.3,14.95,mat="accent")
    for t in (0.2,0.4,0.6,0.8):
        WIN(-5.67,12,S(-13.73,2.73,2.39,2.73),t,2.05,0.15,3.7,"arch")
    for t in (0.25,0.5,0.75):
        WIN(-5.67,12,S(-13.73,2.73,2.39,2.73),t,1.6,4.35,7.0,"arch")
    for t in (0.35,0.5,0.65):
        WIN(-5.67,12,S(-13.73,2.73,2.39,2.73),t,1.35,7.5,9.15,"arch")
    WIN(-5.67,12,S(-13.73,2.73,2.39,2.73),0.5,1.2,10.65,11.8,"disc")
    # Arcade enclosing the patio on three sides: arched openings on the
    # inner wing walls, porch roofs and columns along the patio edges
    for t in (0.15,0.35,0.55,0.75,0.92):
        WIN(-20.9,0,S(-13.73,-20.98,-13.73,2.73),t,1.7,0.2,3.5,"arch")
        WIN(9.56,0,S(2.39,2.73,2.39,-20.98),t,1.7,0.2,3.5,"arch")
    FLAT(-13.73,-11.7,-20.98,2.73,3.55); FLAT(0.4,2.39,-20.98,2.73,3.55)
    FLAT(-13.73,2.39,0.7,2.73,3.55)
    for v in (-19.5,-14.5,-9.5,-4.5,0.5):
        s.column(-11.85,v,0,3.55,0.14); s.column(0.55,v,0,3.55,0.14)
    for u in (-11.0,-7.5,-4.0,-0.5):
        s.column(u,0.85,0,3.55,0.14)
    # Silver domes over the portal ends
    for u in (-13.73,2.39):
        s.cyl(u,0.7,1.6,3.55,4.7,mat="wall",seg=14)
        s.cone(u,0.7,1.9,4.7,6.6,mat="roof",seg=14)
        s.column(u,0.7,6.6,7.4,0.05)
    # Regular blue-sash windows on outer wing walls; canales at parapet
    for seg,c in ((S(-13.73,-20.98,-28.07,-20.98),-20.9),(S(16.73,-20.98,2.39,-20.98),9.56)):
        for t in (0.2,0.4,0.6,0.8): WIN(c,0,seg,t,1.1,1.0,3.3,"arch")
    for seg,c in ((S(-28.07,22.12,-13.73,22.12),-20.9),(S(2.39,22.12,16.73,22.12),9.56),
                  (S(-13.73,22.12,2.39,22.12),-5.67)):
        for t in (0.25,0.5,0.75): WIN(c,12,seg,t,1.1,1.0,3.3,"arch")
    for u in (-25.0,-19.0,-16.0,5.0,9.0,14.0):
        s.box(u,u+0.35,-21.45,-20.98,3.85,4.1,mat="accent")
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Three-story central Mission facade raised (centre block 8.6 to 9.4m, parapet tiers and flagpole shifted up, facade arches enlarged) and patio wings demoted 4.2 to 3.85m so the centre dominates as in the photo.
    for u in (-12.6,-9.2,-2.1,1.3): s.box(u-0.3,u+0.3,2.42,2.73,0,9.4,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 11.0m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
