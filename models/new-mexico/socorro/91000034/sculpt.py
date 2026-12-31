#!/usr/bin/env python3
"""Eaton, Nestor P., House (91000034), 313 McCutcheon Ave., Socorro.
Evidence: Section 7 + photo west/south viewed. One-story brick front gable intersecting side gables, flat front porch three chamfered posts low wall, smaller porch el east, rectangular flat bay long double-hung east gable, rear adobe corrugated addition, white-painted brick asphalt roof, casement replacements segmental keystone lintels discernible, west el porch enclosed.
MATCH: Top candidate score 108.1 point-in 'Eaton/Darr House' 206.4m2; accepted. Far 'Nestor P. Eaton House' candidate rejected (duplicate name elsewhere).
Anchor = footprint ring vertex-mean (-106.89534652,34.05520209), never NRHP point [-106.89534635499996, 34.05525275000008].
Frame: u 23.6m at -85.5deg, v depth 10.2m, front S. Gaps: White paint over brick palette.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000034"; NAME='Eaton, Nestor P., House'; GERS="9b998bc9-f74f-4a0e-b38f-7bd043e843e5"
ANG=-85.51; EAVE=3.9; TOTAL=6.4; W=23.6; D=10.2; OU=-3.62; OV=-1.35
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.42, 0.38, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-106.89534652,34.05520209)
FOOTPRINTS=[
 {'gersId': '9b998bc9-f74f-4a0e-b38f-7bd043e843e5', 'version': 2, 'outline': [[-106.8953341, 34.0553425], [-106.8954294, 34.0553364], [-106.8954139, 34.0551718], [-106.8953958, 34.055173], [-106.8953913, 34.0551253], [-106.8953208, 34.0551298], [-106.8953239, 34.0551629], [-106.8953061, 34.0551641], [-106.8953074, 34.0551786], [-106.8953035, 34.0551789], [-106.8953085, 34.0552314], [-106.8953236, 34.0552304], [-106.8953341, 34.0553425]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000979f65274db95ac019ca8976150741401f381db74eb95ac0a2235e431507414090381a764eb95ac0aa549ade0f074140737e2f2a4eb95ac0a54fabe80f074140dea74f174eb95ac0525788580e0741406ddb9cef4cb95ac07c04487e0e074140f0749dfc4cb95ac0ecb9f1930f07414032daf4b14cb95ac0e6b4029e0f07414079b768b74cb95ac03338a51710074140a31f0da74cb95ac0f276291a100741402cd505bc4cb95ac02c5b90d21107414091555bfb4cb95ac05cdf2cca11074140979f65274db95ac019ca897615074140',-106.89534652,34.05520209)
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
    # Front gable intersecting side gables; no garbled hip slab
    M(-15.42,8.18,-6.45,3.75,0,3.9); GABLE(-15.42,8.18,-6.45,3.75,3.9,5.65,axis="u",over=0.18)
    M(-1.5,4.5,-7.6,0.5,0,3.9); GABLE(-1.5,4.5,-7.6,0.5,3.9,5.9,axis="v",over=0.2)
    WIN(1.5,-3,S(4.5,-7.62,-1.5,-7.62),0.5,0.85,4.4,5.5)
    # Flat front porch, three chamfered posts, low wall
    s.box(-14.71,7.47,-8.45,-6.45,0.12,0.3,mat="trim"); FLAT(-14.71,7.47,-8.45,-6.45,3.3)
    for u in (-12.0,-7.8,-3.6,0.8,5.5):
        s.column(u,-8.3,0.3,3.3,0.16)
        s.box(u-0.26,u+0.26,-8.56,-8.04,2.9,3.3,mat="accent")
    M(-14.71,7.47,-8.55,-8.3,0.3,1.0,mat="wall")
    # Smaller porch in the east el; rectangular flat bay east gable
    s.box(4.5,8.18,-8.45,-6.45,0.12,0.3,mat="trim")
    C(-3.62,-1.35); s.prism([(8.18,-4.5),(8.18,-0.5),(9.5,-1.2),(9.5,-3.8)],0.25,3.5,mat="wall",cap="roof")
    WIN(-3.62,-1.35,S(9.5,-3.8,9.5,-1.2),0.5,1.6,0.95,3.2,"arch")
    # Segmental keystone windows regular on actual walls; front door
    WIN(1.5,-3,S(4.5,-7.6,-1.5,-7.6),0.5,1.4,0.15,3.2,"door")
    for t in (0.15,0.85):
        WIN(-3.62,-1.35,S(8.18,-6.45,-15.42,-6.45),t,1.1,0.95,3.25,"arch")
    for seg in (S(-15.42,3.75,8.18,3.75),S(-15.42,3.75,-15.42,-6.45)):
        for t in (0.18,0.42,0.66,0.88): WIN(-3.62,-1.35,seg,t,1.25,0.85,3.3,"arch")
    # Rear adobe addition, corrugated shed roof
    M(-12.0,-4.0,3.75,6.8,0,3.0); s.roof_shed_v(-12.0,-4.0,3.75,6.8,3.0,3.6,over=0.25)
    s.chimney(-5.98,-0.33,5.4,7.0,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Gable roof mass lowered (ridges 6.2/6.4 to 5.65/5.9m), windows densified with keystone blocks, porch posts supplemented; white-brick colour carried by baseColorFactor without diamond texture.
    for u in (-12.0,-5.0,2.0): s.box(u-0.26,u+0.26,3.75,4.02,3.08,3.62,mat="trim")
    for u in (-11.9,5.3): s.box(u-0.26,u+0.26,-6.72,-6.45,3.08,3.62,mat="trim")
    WIN(-3.62,-1.35,S(8.18,-6.45,-15.42,-6.45),0.42,1.25,0.85,3.3,"arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
