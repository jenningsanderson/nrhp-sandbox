#!/usr/bin/env python3
"""Magdaline House (82003335), 3rd and Chestnut Sts., Magdalena.
Evidence: Text PDF NOT digitized; Block 18 sheet in 82003333 (#93) + photo Third/Chestnut viewed. NW corner Third/Chestnut, gable-roof 1.5-story wood clapboard, shingles gables, rectangular plan inset veranda east+south plain posts, rear low gable section, double-hung plain surrounds, front door top/side lights, stone garage rear contributing.
MATCH: REASSIGNED to candidate 2 named 'Magdalenie House' 237.1m2 dist83m, rejecting point-in unnamed 202.9m2; GeoHack/Wikipedia coord 34.116853,-107.238053 at named footprint. Spelling variant noted, flagged provisional.
Anchor = footprint ring vertex-mean (-107.23806550,34.11687530), never NRHP point [-107.23897252599994, 34.11709477200003].
Frame: u 20.5m at 22.6deg, v depth 12.6m, front S. Gaps: Own text not digitized; garage not modelled.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003335"; NAME='Magdaline House'; GERS="aca507c4-e80c-4bd0-a905-61134712447e"
ANG=22.64; EAVE=3.8; TOTAL=6.6; W=20.5; D=12.6; OU=0.14; OV=-2.43
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.4, 0.36, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-107.23806550,34.11687530)
FOOTPRINTS=[
 {'gersId': 'aca507c4-e80c-4bd0-a905-61134712447e', 'version': 2, 'outline': [[-107.2381093, 34.1168839], [-107.2381767, 34.1168605], [-107.2381295, 34.1167676], [-107.2379253, 34.1168386], [-107.2379725, 34.1169315], [-107.2380447, 34.1169064], [-107.2380507, 34.1169182], [-107.2381153, 34.1168957], [-107.2381093, 34.1168839]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000e717ca2e3dcf5ac0e7f6370df60e4140d44a7c493ecf5ac0dcd8ec48f50e41409fad83833dcf5ac0c09d9f3df20e41400699092b3acf5ac089f43691f40e41403b3602f13acf5ac0a52f849cf70e41401d5fd61f3ccf5ac0b758f6c9f60e41408ed200393ccf5ac052a7f22cf70e4140588bf4473dcf5ac082453470f60e4140e717ca2e3dcf5ac0e7f6370df60e4140',-107.23806550,34.11687530)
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
    M(-10.11,10.39,-8.73,3.87,0,3.8); GABLE(-10.11,10.39,-8.73,3.87,3.8,6.0,axis="u",over=0.18)
    # Rear low gable section
    M(-10.11,-3.0,3.87,7.5,0,2.65,mat="trim"); GABLE(-10.11,-3.0,3.87,7.5,2.65,4.05,axis="u",over=0.18)
    # Inset veranda east + south (L): decks, roofs, plain posts, rails
    s.box(0.0,10.39,-10.73,-8.73,0.12,0.3,mat="trim"); FLAT(0.0,10.39,-10.73,-8.73,3.3)
    s.box(10.39,12.39,-10.73,3.87,0.12,0.3,mat="trim"); FLAT(10.39,12.39,-10.73,3.87,3.3)
    for u in (0.4,3.4,6.4,9.4): s.column(u,-10.58,0.3,3.3,0.12)
    for v in (-9.5,-6.0,-2.5,1.0,3.4): s.column(12.24,v,0.3,3.3,0.12)
    s.rail(S(0.0,-10.65,10.39,-10.65),0.3,1.1,n=13)
    s.rail(S(12.32,-10.65,12.32,3.8),0.3,1.1,n=15)
    # Shingled gable fields
    TRIV(-10.13,-8.73,3.87,3.8,5.95,gmat="accent")
    TRIV(10.41,-8.73,3.87,3.8,5.95,gmat="accent")
    # Front door with top/sidelights; regular double-hung windows
    WIN(0.14,-2.43,S(10.39,-8.73,-10.11,-8.73),0.42,1.4,0.15,3.15,"door")
    for t in (0.355,0.485):
        WIN(0.14,-2.43,S(10.39,-8.73,-10.11,-8.73),t,0.45,0.9,3.0)
    for t in (0.14,0.68,0.88):
        WIN(0.14,-2.43,S(10.39,-8.73,-10.11,-8.73),t,1.05,0.9,3.15)
    for t in (0.2,0.5,0.8):
        WIN(0.14,-2.43,S(10.39,-8.73,10.39,3.87),t,1.3,0.8,3.25)
        WIN(0.14,-2.43,S(-10.11,3.87,10.39,3.87),t,1.05,0.9,3.15)
        WIN(0.14,-2.43,S(-10.11,3.87,-10.11,-8.73),t,1.05,0.9,3.15)
    s.chimney(2.19,-2.43,5.6,7.2,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Main roof ridge lowered 6.6 to 6.0m, rear section demoted, windows enlarged and side/rear walls densified to three openings each.
    WIN(0.14,-2.43,S(-10.11,3.87,10.39,3.87),0.5,1.3,0.8,3.25)
    WIN(0.14,-2.43,S(-10.11,3.87,-10.11,-8.73),0.5,1.3,0.8,3.25)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.6m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
