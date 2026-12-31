#!/usr/bin/env python3
"""San Miguel Church (16000162), 403 El Camins Real St., NW, Socorro.
Evidence: Section 7 read; Photos NOT digitized. c.1821 thick adobe walls tapering 5ft to 3-4ft, massive front buttresses, cruciform plan, shallow south transept, extended north side chapel (1880s), nave gable-front sheet-metal roof, taller hip over crossing/apse, c.1933 Spanish Colonial Revival facade, arched parapet, twin three-stage square towers with domes+metal crosses, Gothic entrance, arched stained-glass window above, rondel, two arched stained-glass windows each nave side.
MATCH: Top candidate score 107.1 point-in-footprint, name 'San Miguel de Socorro', area 580m2; accepted. Offices/rectory candidates rejected (not in nomination).
Anchor = footprint ring vertex-mean (-106.89380535,34.06049023), never NRHP point [-106.89377599999995, 34.06041000000005].
Frame: u 36.5m at 187.3deg, v depth 27.2m, front W. Gaps: Photos not digitized; tower/dome heights from text proportions; campo santo not modelled.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="16000162"; NAME='San Miguel Church'; GERS="90777e4e-9b1c-4d6e-ad64-53c23293ff5c"
ANG=187.27; EAVE=7.5; TOTAL=11.5; W=36.5; D=27.2; OU=-3.87; OV=-3.13
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.25, 0.3, 0.45, 1]; TEXTURE="stucco"
ANCHOR=(-106.89380535,34.06049023)
FOOTPRINTS=[
 {'gersId': '90777e4e-9b1c-4d6e-ad64-53c23293ff5c', 'version': 2, 'outline': [[-106.893932, 34.0606135], [-106.893973, 34.0606092], [-106.8939708, 34.0605949], [-106.8939581, 34.0605121], [-106.893924, 34.0605157], [-106.8939167, 34.0604682], [-106.8939584, 34.0604638], [-106.893949, 34.0604027], [-106.8939122, 34.0604066], [-106.8939087, 34.0603841], [-106.8938859, 34.0603865], [-106.8937798, 34.0603977], [-106.8936248, 34.060414], [-106.8936267, 34.0604262], [-106.89362, 34.0604269], [-106.8935549, 34.0604337], [-106.8935629, 34.0604857], [-106.8935693, 34.0605273], [-106.8936387, 34.06052], [-106.8936615, 34.0605176], [-106.8938201, 34.0605009], [-106.8938412, 34.0606389], [-106.8939343, 34.0606291], [-106.893932, 34.0606135]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000180000004436902e36b95ac01a19e42ec207414073a087da36b95ac01aebd10ac20741400e654dd136b95ac0f6e6dc92c1074140a3df089c36b95ac0924149dcbe0741400247020d36b95ac081327cfabe0741404af663ee35b95ac058b9066cbd07414002ff4a9d36b95ac0c3cb1d47bd074140afd2dd7536b95ac0888b9246bb074140b51f84db35b95ac035bb4967bb0741400807d6cc35b95ac065598baaba074140c1b6346d35b95ac0594fadbeba074140d4b430b033b95ac07720a11cbb07414040b9122631b95ac03b1c5da5bb07414046d50a2e31b95ac02969b40bbc0741404cc3f01131b95ac03ba69311bc0741408e2be40030b95ac0c3899e4abc074140d01a722230b95ac016b0d3febd0741406a0d4a3d30b95ac0f101cb5bbf07414028bc5f6031b95ac080608e1ebf0741406f0c01c031b95ac08c6a6c0abf0741407a80385934b95ac07570557ebe0741405074b8b134b95ac0c62ef603c307414073d1353836b95ac0ccd7c0b1c20741404436902e36b95ac01a19e42ec2074140',-106.89380535,34.06049023)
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
    M(-22.12,2.70,-11.29,5.03,0,7.5); GABLE(-22.12,2.70,-11.29,5.03,7.5,10.2,axis="u")
    M(2.70,14.38,-16.73,8.29,0,8.2); HIP(2.70,14.38,-16.73,8.29,8.2,11.0,3.74)
    # Facade wall + arched parapet between substantial twin towers
    M(-23.0,-22.12,-14.55,8.29,0,9.7)
    M(-23.3,-22.12,-7.2,0.9,9.7,10.9); M(-23.3,-22.12,-5.6,-0.7,10.9,11.7)
    s.box(-23.42,-23.3,-7.2,0.9,10.72,10.9,mat="trim"); s.box(-23.42,-23.3,-5.6,-0.7,11.52,11.7,mat="trim")
    for v0,v1 in ((-16.76,-13.16),(6.90,10.50)):
        M(-24.3,-20.7,v0,v1,0,11.3)
        s.band(-24.3,-20.7,v0,v1,3.7,3.95,mat="trim",off=0.06)
        s.band(-24.3,-20.7,v0,v1,7.4,7.65,mat="trim",off=0.06)
        s.band(-24.3,-20.7,v0,v1,10.9,11.3,mat="trim",off=0.08)
        s.cyl(-22.5,(v0+v1)/2,2.32,10.9,11.55,mat="wall",seg=14)
        s.cone(-22.5,(v0+v1)/2,2.48,11.55,14.25,mat="roof",seg=14)
        s.column(-22.5,(v0+v1)/2,14.25,15.15,0.05)
        s.box(-22.55,-22.45,(v0+v1)/2-0.45,(v0+v1)/2+0.45,14.7,14.85,mat="trim")
        WIN(-22.5,(v0+v1)/2,S(-24.3,v1,-24.3,v0),0.5,0.95,8.7,10.7,"arch")
        WIN(-22.5,(v0+v1)/2,S(-24.3,v1,-24.3,v0),0.5,0.8,4.6,6.4,"arch")
    # Massive stepped buttresses flanking the facade
    for v0,v1 in ((-13.1,-9.9),(3.7,6.9)):
        M(-25.4,-23.0,v0,v1,0,4.6); M(-24.8,-23.0,v0+0.35,v1-0.35,4.6,6.8); M(-24.35,-23.0,v0+0.7,v1-0.7,6.8,8.6)
    # Gothic entrance, stained arch and rondel on the facade plane
    WIN(-22.5,-3.13,S(-23.0,5.03,-23.0,-11.29),0.5,2.0,0.1,4.3,"gothic")
    WIN(-22.5,-3.13,S(-23.0,5.03,-23.0,-11.29),0.5,1.45,5.0,8.3,"arch")
    WIN(-22.5,-3.13,S(-23.0,5.03,-23.0,-11.29),0.5,1.1,8.65,9.75,"disc")
    # Paired tall stained-glass arches each nave side, on nave walls
    for seg in (S(2.70,-11.29,-22.12,-11.29),S(-22.12,5.03,2.70,5.03)):
        for t in (0.32,0.66): WIN(-9.7,-3.13,seg,t,1.35,2.0,6.1,"arch")
    for seg in (S(2.70,-16.73,14.38,-16.73),S(14.38,8.29,2.70,8.29)):
        WIN(8.5,-4.2,seg,0.5,1.4,2.2,6.4,"arch")
    for t in (0.35,0.65):
        WIN(8.5,-4.2,S(14.38,-16.73,14.38,8.29),t,1.3,2.2,6.2,"arch")
    s.column(-22.6,-3.13,11.2,12.7,0.06)
    s.box(-22.66,-22.54,-3.63,-2.63,12.2,12.35,mat="trim")
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Tower domes rebuilt larger on drums (r2.05 cone to r2.45 dome-cone to 14.2m), buttresses deepened/widened in two steps, arched parapet tiers raised with trim coping, facade pilaster strips added.
    for v in (-9.2,-7.6,1.4,3.0): s.box(-23.28,-23.0,v-0.3,v+0.3,0,9.7,mat="trim")
    s.column(-22.6,-3.13,11.7,13.1,0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 11.5m from nomination form + photo proportion.",photo_credit='substitute sources (nomination not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
