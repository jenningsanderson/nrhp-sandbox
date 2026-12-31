#!/usr/bin/env python3
"""Cortesy, Anthony, House (91000033), 327 McCutcheon Ave., Socorro.
Evidence: Section 7 + photo south/west viewed. Two-story light-buff brick low front-gable intersecting side wing flat rear, two-story porches south main screened + west enclosed small panes, west two-story three-sided bay triangular roof panels, large 1/1 rough stone sills/lintels, standing-seam metal roof bracketed eaves, low stone wall, largest brick residence McCutcheon only two-story remaining.
MATCH: REASSIGNED to candidate 3 named 'Anthony Cortsey House' 160.8m2 dist33.5m; top 'Chambon House' and Bursum candidates are neighbouring houses, rejected. Footprint small (porches/bay outside), flagged.
Anchor = footprint ring vertex-mean (-106.89634581,34.05514663), never NRHP point [-106.89664997499995, 34.05541298300005].
Frame: u 13.8m at 93.8deg, v depth 13.3m, front S. Gaps: Footprint excludes porches; modelled within it.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000033"; NAME='Cortesy, Anthony, House'; GERS="787a5e84-c3da-4076-a295-fed11be192e4"
ANG=93.83; EAVE=6.8; TOTAL=9.4; W=13.8; D=13.3; OU=0.48; OV=-1.58
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.4, 0.44, 0.46, 1]; TEXTURE="stucco"
ANCHOR=(-106.89634581,34.05514663)
FOOTPRINTS=[
 {'gersId': '787a5e84-c3da-4076-a295-fed11be192e4', 'version': 3, 'outline': [[-106.8963205, 34.0552107], [-106.8963864, 34.055207], [-106.8963832, 34.0551669], [-106.8963931, 34.0551599], [-106.8963992, 34.0551504], [-106.8964004, 34.0551397], [-106.8963966, 34.0551294], [-106.8963884, 34.0551211], [-106.896377, 34.0551159], [-106.8963749, 34.0550898], [-106.8963112, 34.0550933], [-106.896311, 34.0550905], [-106.896252, 34.0550937], [-106.8962561, 34.0551447], [-106.896262, 34.0552182], [-106.8963209, 34.0552149], [-106.8963205, 34.0552107]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000011000000008fa8505db95ac0d471eb2411074140112510655eb95ac051c1e10511074140c42ba4575eb95ac02ea97fb50f0741400b372a815eb95ac07b46c77a0f074140470ac09a5eb95ac0402e162b0f074140c487c89f5eb95ac00a1b54d10e074140b84fd88f5eb95ac02806ed7a0e074140e2a0736d5eb95ac0e7e84c350e074140bef8a23d5eb95ac0abfead090e074140231dd4345eb95ac0edabbc2e0d07414077c2a6295db95ac047dd184c0d074140e202d0285db95ac0ffe89b340d074140603e59315cb95ac09adb734f0d074140cb958b425cb95ac01c8645fb0e07414071a94a5b5cb95ac06e92d563110741402a0e56525db95ac03fe0264811074140008fa8505db95ac0d471eb2411074140',-106.89634581,34.05514663)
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
    M(-6.42,7.38,-8.23,5.07,0,6.8); GABLE(-6.42,7.38,-8.23,5.07,6.8,9.4,axis="v")
    M(-6.42,1.0,2.0,6.6,0,6.2); FLAT(-6.42,1.0,2.0,6.6,6.2,par=0.3)
    # West two-story three-sided bay with triangular roof panels
    C(0.48,-1.58); s.prism([(-6.42,-5.5),(-6.42,-0.5),(-8.3,-1.6),(-8.3,-4.4)],0.25,6.5,mat="wall")
    s.pyramid(-7.35,-3.0,1.15,2.7,6.5,7.7,mat="roof")
    for h0,h1 in ((0.95,3.2),(3.9,6.1)):
        WIN(0.48,-1.58,S(-8.3,-4.4,-8.3,-1.6),0.5,1.4,h0,h1)
    # South two-story screened porch; west enclosed porch
    for hdeck,hroof in ((0.12,3.4),(3.55,6.7)):
        s.box(-6.01,6.97,-10.23,-8.23,hdeck,hdeck+0.18,mat="trim")
        FLAT(-6.01,6.97,-10.23,-8.23,hroof)
        for u in (-5.27,-2.97,-0.67,1.63,3.93,6.23):
            s.column(u,-10.08,hdeck+0.18,hroof,0.12)
        s.rail(S(-6.01,-10.2,6.97,-10.2),hdeck+0.18,hdeck+1.05,n=19)
        s.box(-6.01,6.97,-10.28,-10.12,hroof-0.62,hroof-0.25,mat="trim")
        for u in (-4.12,-1.82,0.48,2.78,5.08): s.box(u-0.07,u+0.07,-10.26,-10.14,hdeck+0.18,hroof-0.25,mat="trim")
    s.box(-8.42,-6.42,-8.23,-5.6,0.12,0.3,mat="trim"); FLAT(-8.42,-6.42,-8.23,-5.6,3.4)
    s.rail(S(-8.42,-8.23,-8.42,-5.6),0.3,1.15,n=7)
    for v in (-8.1,-6.9,-5.75): s.column(-8.42,v,0.3,3.4,0.11)
    s.box(-8.5,-8.34,-8.23,-5.6,2.95,3.3,mat="trim")
    for t in (0.3,0.7):
        WIN(-7.4,-6.9,S(-8.5,-8.23,-8.5,-5.6),t,0.95,1.0,2.95)
    # Large 1/1 windows, rough stone sills/lintels as trim bars
    for seg in (S(7.38,-8.23,-6.42,-8.23),S(-6.42,5.07,7.38,5.07),S(7.38,5.07,7.38,-8.23)):
        for t in (0.25,0.55,0.85):
            for h0,h1 in ((0.95,3.25),(3.95,6.2)):
                WIN(0.48,-1.58,seg,t,1.2,h0,h1)
    s.band(-6.42,7.38,-8.23,5.07,3.45,3.7,mat="trim",off=0.06)
    s.brackets(S(7.38,-8.23,-6.42,-8.23),6.65,n=12)
    WIN(0.48,-1.58,S(7.38,-8.23,-6.42,-8.23),0.4,1.5,0.15,3.25,"door")
    s.chimney(1.86,-0.25,8.4,10.0,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Screened porch solid dark slabs removed: both storeys rebuilt as open screen bays (posts, rails, thin mullions, light transom strip only); west enclosed porch likewise opened with posts/rail instead of a solid accent wall.
    s.box(-6.01,6.97,-10.3,-10.12,3.32,3.55,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
