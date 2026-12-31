#!/usr/bin/env python3
"""MacTavish House (82003334), Elm St., Magdalena.
Evidence: Section 7 + photo view west viewed. West side Oak/Elm between Third/Fourth, two-story wood frame stone foundation Queen Anne, complex hip roof corner tower projecting gable wings elaborate brick chimneys, polygonal three-story tower conical roof, wood double-hung leaded glass front/tower, side bay, stained glass dining, two-story front veranda Doric columns spindle balustrade denticulated cornice, clapboard light/dark details (later aluminum siding, verandas enclosed).
MATCH: REASSIGNED to candidate 1 named 'MacTavish House' exact 198.5m2 dist64.5m; 'MacTavish/Blackburn House' candidate is older house next door (walking tour), unnamed near footprint rejected. Wikipedia 302 Elm coord at named footprint. Flagged.
Anchor = footprint ring vertex-mean (-107.24357330,34.11413145), never NRHP point [-107.24431862699998, 34.11429220700006].
Frame: u 18.7m at 23.7deg, v depth 11.3m, front E. Gaps: Tower round approx of polygonal; enclosed veranda modelled open.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003334"; NAME='MacTavish House'; GERS="20153d77-c2c9-4eda-8a4d-4f87de03ef3e"
ANG=23.66; EAVE=6.6; TOTAL=9.8; W=18.7; D=11.3; OU=-0.96; OV=-1.29
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.36, 0.42, 1]; TEXTURE="stucco"
ANCHOR=(-107.24357330,34.11413145)
FOOTPRINTS=[
 {'gersId': '20153d77-c2c9-4eda-8a4d-4f87de03ef3e', 'version': 1, 'outline': [[-107.2435732, 34.1141743], [-107.2436944, 34.1141301], [-107.2436448, 34.114037], [-107.24346, 34.1141045], [-107.2435019, 34.114183], [-107.2435655, 34.1141598], [-107.2435732, 34.1141743]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000a70b0cb496cf5ac0984572439d0e4140f98d65b098cf5ac09e7eabd09b0e4140caf55be097cf5ac059c4b0c3980e4140967840d994cf5ac0c9e9ebf99a0e4140e340fe8895cf5ac02c616d8c9d0e4140c53bc09396cf5ac04bc2cfc99c0e4140a70b0cb496cf5ac0984572439d0e4140',-107.24357330,34.11413145)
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
    M(-10.31,8.39,-6.94,4.36,0,6.6); HIP(-10.31,8.39,-6.94,4.36,6.6,8.9,4.3,over=0.18)
    # Projecting gable wings front (+u) and side (+v) break the hip slab
    M(5.5,9.6,-4.5,0.5,0,6.6); GABLE(5.5,9.6,-4.5,0.5,6.6,8.75,axis="u",over=0.2)
    M(-6.0,-1.0,2.5,6.2,0,6.6); GABLE(-6.0,-1.0,2.5,6.2,6.6,8.6,axis="v",over=0.2)
    # Polygonal three-story tower, conical roof, leaded windows
    s.cyl(8.79,2.67,1.85,0,8.9,mat="wall",seg=14)
    s.cone(8.79,2.67,2.1,8.9,11.5,mat="roof",seg=14)
    s.column(8.79,2.67,11.5,12.3,0.04)
    for h0,h1 in ((1.0,3.2),(3.9,6.1),(6.8,8.5)):
        WIN(8.79,2.67,S(10.64,1.2,10.64,4.14),0.5,0.95,h0,h1)
    # Two-story front veranda, wider, Doric columns + spindle rails
    for hdeck,hroof in ((0.12,3.4),(3.55,6.7)):
        s.box(9.6,11.9,-6.6,1.2,hdeck,hdeck+0.18,mat="trim")
        FLAT(9.6,11.9,-6.6,1.2,hroof)
        for v in (-6.0,-4.1,-2.2,-0.3,0.9):
            s.column(11.72,v,hdeck+0.18,hroof,0.13)
        s.rail(S(11.8,-6.5,11.8,1.1),hdeck+0.18,hdeck+0.95,n=15)
    # Denticulated cornice band + dentils around the main block
    s.band(-10.31,8.39,-6.94,4.36,6.25,6.6,mat="trim",off=0.08)
    for i in range(16):
        u=-9.8+i*1.15; s.box(u,u+0.4,-7.12,-6.94,5.95,6.25,mat="trim")
    # Regular leaded windows both floors on actual walls; side bay
    for seg in (S(8.39,-6.94,-10.31,-6.94),S(-10.31,4.36,8.39,4.36)):
        for t in (0.18,0.42,0.66,0.88):
            WIN(-1,-1.29,seg,t,1.05,0.95,3.2); WIN(-1,-1.29,seg,t,1.05,3.9,6.1)
    C(-1,-1.29); s.prism([(-10.31,-4.0),(-10.31,0.0),(-11.7,-0.8),(-11.7,-3.2)],0.25,6.2,mat="wall",cap="roof")
    WIN(-1,-1.29,S(-11.7,-3.2,-11.7,-0.8),0.5,1.2,0.95,3.2)
    WIN(-1,-1.29,S(-11.7,-3.2,-11.7,-0.8),0.5,1.2,3.9,6.0)
    WIN(7.5,-2,S(9.6,-4.5,9.6,0.5),0.5,1.4,0.15,3.2,"door")
    s.chimney(-6.2,-1.29,8.2,10.3,0.75); s.chimney(4.28,-1.29,8.2,10.3,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Roof planes eased (hip 9.4 to 8.9m, wing gables lowered), leaded-glass accent panels and a second dentil row added, cornice band deepened.
    for i in range(16):
        u=-9.8+i*1.15; s.box(u,u+0.4,4.36,4.54,5.95,6.25,mat="trim")
    for u in (-7.0,-2.6,1.9,6.2):
        s.box(u-0.5,u+0.5,-7.14,-6.94,5.35,6.05,mat="accent"); s.box(u-0.5,u+0.5,4.36,4.56,5.35,6.05,mat="accent")
    for h in (2.0,5.0): s.band(8.79-1.95,8.79+1.95,2.67-1.95,2.67+1.95,h,h+0.22,mat="trim",off=0.04)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.8m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
