#!/usr/bin/env python3
"""Aragon House (82003327), 2nd and Oak Sts., Magdalena.
Evidence: Section 7 (Magdalena MRA sheet) + photo view NW viewed. NW corner Second/Oak, 1.5-story stucco adobe stone foundation, cross-gable roof front gable bell-cast, fishscale shingles gables, veranda across front round posts spindle balustrade, two doors classicized molding/transom under veranda, front double-hung stained-glass top sash, three small windows front gable.
MATCH: REASSIGNED to candidate 1 named 'Aragon House' exact 235.7m2 dist48m; NRHP point is intersection/rounded NW of house, nearer unnamed footprints rejected. Wikipedia coord 34.11528,-107.24556 falls at named footprint. Flagged.
Anchor = footprint ring vertex-mean (-107.24551950,34.11525923), never NRHP point [-107.24597957799995, 34.115614282000024].
Frame: u 21.1m at 23.7deg, v depth 11.2m, front S. Gaps: Bell-cast/fishscale simplified.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003327"; NAME='Aragon House'; GERS="cec28b28-eb21-40a5-80c0-f80ee2d2f71e"
ANG=23.68; EAVE=3.6; TOTAL=6.6; W=21.1; D=11.2; OU=0.0; OV=0.0
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.38, 0.45, 1]; TEXTURE="stucco"
ANCHOR=(-107.24551950,34.11525923)
FOOTPRINTS=[
 {'gersId': 'cec28b28-eb21-40a5-80c0-f80ee2d2f71e', 'version': 2, 'outline': [[-107.2453904, 34.1152512], [-107.2454397, 34.1153436], [-107.2456486, 34.1152673], [-107.2455993, 34.1151748], [-107.2453904, 34.1152512]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000027b0ef79b4cf5ac09269238dc00e4140f728b748b5cf5ac0c6e63e94c30e4140b9d3e7b4b8cf5ac02ce63114c10e4140e95a20e6b7cf5ac063a93f0cbe0e414027b0ef79b4cf5ac09269238dc00e4140',-107.24551950,34.11525923)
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
    # Cross-gable: main ridge along u, bell-cast front gable projecting
    M(-10.55,10.55,-5.6,5.6,0,3.6); GABLE(-10.55,10.55,-5.6,5.6,3.6,5.7,axis="u",over=0.18)
    M(-3.2,3.2,-6.9,-1.0,0,3.6); GABLE(-3.2,3.2,-6.9,-1.0,3.6,6.1,axis="v",over=0.3)
    # Fishscale gable field + three small gable windows
    TRI(-3.2,3.2,-6.92,3.6,6.05,gmat="accent")
    for t in (0.3,0.5,0.7):
        WIN(0,0,S(3.2,-6.92,-3.2,-6.92),t,0.7,4.1,5.2)
    # Veranda across the front, round posts + spindle rail
    s.box(-9.92,9.92,-8.6,-5.6,0.12,0.3,mat="trim")
    FLAT(-9.92,9.92,-8.6,-5.6,3.3)
    for u in (-9.2,-6.1,-3.1,0.0,3.1,6.1,9.2): s.column(u,-8.4,0.3,3.3,0.12)
    s.rail(S(-9.92,-8.45,9.92,-8.45),0.3,1.1,n=19)
    # Two doors + stained-glass-top-sash windows under the veranda,
    # on the front wall / front-gable projection planes
    for u in (-6.5,6.5):
        WIN(0,0,S(10.55,-5.6,-10.55,-5.6),(10.55-u)/21.1,1.3,0.15,3.1,"door")
    for u in (-8.8,-4.6,4.6,8.8):
        WIN(0,0,S(10.55,-5.6,-10.55,-5.6),(10.55-u)/21.1,1.05,0.9,3.15)
        s.box(u-0.45,u+0.45,-5.78,-5.6,2.55,3.15,mat="accent")
    WIN(0,-3,S(3.2,-6.9,-3.2,-6.9),0.5,1.4,0.15,3.1,"door")
    for seg in (S(-10.55,5.6,10.55,5.6),S(-10.55,5.6,-10.55,-5.6),S(10.55,-5.6,10.55,5.6)):
        for t in (0.22,0.5,0.78): WIN(0,0,seg,t,1.25,0.8,3.25)
    s.chimney(5.5,0,5.4,7.0,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Hip/gable roof mass reduced (ridges 6.4/6.6 to 5.7/6.1m, tighter overhang) and side/rear fenestration densified to three larger windows per wall.
    for h in (4.35,4.8,5.25): s.box(-2.6,2.6,-7.06,-6.92,h,h+0.14,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.6m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
