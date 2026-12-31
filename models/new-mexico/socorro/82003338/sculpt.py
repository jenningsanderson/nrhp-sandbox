#!/usr/bin/env python3
"""Salome Warehouse (82003338), 1st St., Magdalena.
Evidence: Own Text+Photos NOT digitized; substitute Salome sheet in 82003337 + its warehouse photo viewed. North side First across from store, 1.5-story stuccoed adobe metal gable roof, two gabled dormers one each side, brick chimney, metal false front three sections centre tallest, centre double door transoms, newer door/fixed window left smaller right, two double-hung above, side double-hung, NW wood loading dock, rear storage barns non-contributing.
MATCH: REASSIGNED to candidate 1 unnamed 182.4m2 north side First dist11.7m; top e3b142c2 named footprint is MacDonald half east, rejected. Provisional, flagged.
Anchor = footprint ring vertex-mean (-107.24559075,34.11637200), never NRHP point [-107.24573253399996, 34.116520442000024].
Frame: u 14.1m at -72.4deg, v depth 13.0m, front S. Gaps: Own PDFs not digitized; footprint shorter than boundary 10x40m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003338"; NAME='Salome Warehouse'; GERS="e1041c49-e41f-4607-bd4f-60d5af9b740e"
ANG=-72.36; EAVE=4.6; TOTAL=7.2; W=14.1; D=13.0; OU=0.0; OV=0.0
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.45, 0.48, 0.5, 1]; TEXTURE="stucco"
ANCHOR=(-107.24559075,34.11637200)
FOOTPRINTS=[
 {'gersId': 'e1041c49-e41f-4607-bd4f-60d5af9b740e', 'version': 4, 'outline': [[-107.2456809, 34.116415], [-107.2456347, 34.1162939], [-107.2455006, 34.116329], [-107.2455468, 34.1164501], [-107.2456809, 34.116415]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000001eb0613cb9cf5ac0c6e1ccafe60e4140d1d09a7ab8cf5ac0b69cf0b7e20e41407f092648b6cf5ac0c74961dee30e4140cce8ec09b7cf5ac0d78e3dd6e70e41401eb0613cb9cf5ac0c6e1ccafe60e4140',-107.24559075,34.11637200)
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
    M(-7.05,7.05,-6.5,6.5,0,4.6); GABLE(-7.05,7.05,-6.5,6.5,4.6,7.2,axis="v")
    # Metal false front in three sections, centre tallest, front (-v)
    s.box(-7.05,-2.4,-6.9,-6.5,4.3,6.55,mat="accent")
    s.box(2.4,7.05,-6.9,-6.5,4.3,6.55,mat="accent")
    s.box(-2.4,2.4,-6.95,-6.5,4.3,7.65,mat="accent")
    s.box(-2.4,2.4,-7.02,-6.5,7.65,7.95,mat="trim")
    s.box(-7.05,7.05,-6.95,-6.5,6.45,6.65,mat="trim")
    # Sign panel on the centre false-front section, letter ticks
    s.box(-2.05,2.05,-7.1,-6.95,5.95,6.95,mat="trim")
    for u in (-1.6,-0.8,0.0,0.8):
        s.box(u,u+0.5,-7.2,-7.1,6.28,6.65,mat="accent")
    # Centre double door, flanking door/window, two windows above
    WIN(0,0,S(7.05,-6.5,-7.05,-6.5),0.5,2.2,0.15,3.4,"door")
    WIN(0,0,S(7.05,-6.5,-7.05,-6.5),0.22,1.25,0.15,3.2,"door")
    WIN(0,0,S(7.05,-6.5,-7.05,-6.5),0.8,1.25,1.0,3.2)
    for t in (0.38,0.62):
        WIN(0,0,S(7.05,-6.5,-7.05,-6.5),t,1.05,3.75,5.15)
    # Gabled dormers on both roof slopes (not floating on the front)
    s.dormer(-3.52,-6.5,"S",4.1,w=1.75,h=1.85,depth=1.8)
    s.dormer(3.52,6.5,"N",4.1,w=1.75,h=1.85,depth=1.8)
    # Loading dock at the front-west, deck + canopy + posts
    s.box(-7.05,-1.0,-8.9,-6.5,0,0.85,mat="trim")
    FLAT(-7.05,-1.0,-9.0,-6.5,3.6)
    for u in (-6.7,-4.0,-1.4): s.column(u,-8.8,0.85,3.6,0.13)
    for seg in (S(-7.05,6.5,7.05,6.5),S(-7.05,6.5,-7.05,-6.5),S(7.05,-6.5,7.05,6.5)):
        for t in (0.2,0.5,0.8): WIN(0,0,seg,t,1.3,0.85,3.4)
    s.chimney(0,1.95,6.2,7.8,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # False front raised (centre 7.0 to 7.65m, sides to 6.55m) with larger sign panel, dormers enlarged, side/rear windows densified and widened.
    for u in (-5.6,-4.4,3.8,5.0): s.box(u,u+0.18,-7.0,-6.9,4.3,6.45,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.2m from nomination form + photo proportion.",photo_credit='substitute sources (nomination not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
