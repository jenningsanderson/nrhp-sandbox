#!/usr/bin/env python3
"""Vigil, Rufina, House (91000028), 407 Park St., Socorro.
Evidence: Section 7 + photo viewed. Large two-story red brick, round three-story conical-roof tower NE corner arrow weathervane Casa de Flecha, low-pitched basically hipped asphalt roof bracketed eaves, one-story main porch low hip Doric-ish posts, large 1/1 windows lug sills square arched hoods keystones, wall projections east/north, cutaway SE corner one-story bay, Queen Anne + Italianate.
MATCH: REASSIGNED to candidate 1 named 'Rufina Vigil House' 471.1m2 dist22.3m south; point-in 'Keith House' rejected (adjacent 405 Park candidate). Flagged.
Anchor = footprint ring vertex-mean (-106.89420772,34.05426448), never NRHP point [-106.89413900699998, 34.05454998100004].
Frame: u 32.2m at 2.1deg, v depth 17.1m, front N. Gaps: Tower corner from text NE; weathervane not modelled.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000028"; NAME='Vigil, Rufina, House'; GERS="3ceaae78-af8a-4114-a78c-24021da5ac4a"
ANG=2.13; EAVE=7.0; TOTAL=9.0; W=32.2; D=17.1; OU=-7.72; OV=-1.86
WALL=[0.58, 0.32, 0.27, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.22, 0.26, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-106.89420772,34.05426448)
FOOTPRINTS=[
 {'gersId': '3ceaae78-af8a-4114-a78c-24021da5ac4a', 'version': 3, 'outline': [[-106.8941345, 34.0541723], [-106.8941226, 34.0541852], [-106.8941386, 34.0541954], [-106.8941389, 34.0542048], [-106.8941183, 34.0542053], [-106.8941208, 34.0542743], [-106.8941428, 34.0542737], [-106.8941429, 34.0542779], [-106.8941329, 34.0542812], [-106.8941249, 34.0542872], [-106.89412, 34.0542952], [-106.8941188, 34.0543041], [-106.8941216, 34.0543128], [-106.8941278, 34.0543201], [-106.8941368, 34.0543251], [-106.8941473, 34.0543271], [-106.894158, 34.0543259], [-106.8941675, 34.0543216], [-106.8941746, 34.0543149], [-106.8941783, 34.0543064], [-106.8941781, 34.0542975], [-106.8942154, 34.054296], [-106.8942166, 34.0543176], [-106.894409, 34.05431], [-106.8944639, 34.0542172], [-106.8944609, 34.0542004], [-106.8944523, 34.054185], [-106.8944386, 34.0541723], [-106.8944212, 34.0541634], [-106.8941345, 34.0541723]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001e0000006ceee87f39b95ac0af6c301eef0641405467ff4d39b95ac0aff6668aef064140d7451b9139b95ac0fc4bf7dfef06414036655d9239b95ac0a3a4d12ef00641405450f63b39b95ac08b620333f006414018ab724639b95ac0b4c1d375f20641400cfdb8a239b95ac03744cb70f2064140d75c24a339b95ac0a2b20694f2064140c5f1327939b95ac0d164b5aff20641408302a55739b95ac0b34b0ae2f2064140c5ac174339b95ac0362a2625f3064140482f0f3e39b95ac0f5c4ce6ff30641406ca9cd4939b95ac089e0c9b8f306414072dcce6339b95ac0fa8106f6f30641409b898e8939b95ac00cedf71ff4064140a1d398b539b95ac0ade4be30f40641403cdd79e239b95ac0b3e9ad26f40641405969520a3ab95ac0b3bb9b02f40641407dfa19283ab95ac0bf9767caf3064140bed29e373ab95ac054fb1983f30641402a13c8363ab95ac095607138f306414017a53ad33ab95ac0dd26dc2bf3064140942243d83ab95ac071cc0de1f3064140e00f3fff3db95ac042ec4ca1f3064140f87c83e53eb95ac0ba70d696f00641403f43eed83eb95ac00eb7e809f00641403f15dcb43eb95ac08577b988ef064140ecd1657b3eb95ac0af6c301eef06414057b66a323eb95ac0f1d187d3ee0641406ceee87f39b95ac0af6c301eef064140',-106.89420772,34.05426448)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OU,D2+OV),(W2+OU,D2+OV)); Bk=((W2+OU,-D2+OV),(-W2+OU,-D2+OV)); Lf=((-W2+OU,-D2+OV),(-W2+OU,D2+OV)); Rt=((W2+OU,D2+OV),(W2+OU,-D2+OV))
FRONT=F; BACK=Bk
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
    # House mass concentrated at the east end; west part lower service
    # wing so the house no longer stretches the full merged footprint
    M(-8.0,8.38,-10.41,6.69,0,7.0); HIP(-8.0,8.38,-10.41,6.69,7.0,8.65,5.6,over=0.18)
    M(-23.82,-8.0,-8.5,4.5,0,3.5,mat="trim"); HIP(-23.82,-8.0,-8.5,4.5,3.5,5.05,5.2,over=0.15)
    # Round three-story tower NE corner, conical roof, arrow weathervane
    s.cyl(4.52,7.09,2.05,0,9.4,mat="wall",seg=16)
    s.cone(4.52,7.09,2.35,9.4,12.0,mat="roof",seg=16)
    s.column(4.52,7.09,12.0,13.0,0.04)
    s.box(4.47,4.57,6.45,7.75,12.62,12.78,mat="trim")
    s.box(4.35,4.7,7.62,7.78,12.5,12.9,mat="trim")
    for h0,h1 in ((1.0,3.2),(4.0,6.2),(7.0,8.9)):
        WIN(4.52,7.09,S(6.57,5.9,6.57,8.28),0.5,1.0,h0,h1,"arch")
    # Main porch low hip across the front (+v), Doric posts, rail
    s.box(-7.5,7.9,6.69,8.9,0.12,0.3,mat="trim")
    HIP(-7.5,7.9,6.69,8.9,3.35,4.15,1.1,over=0.15)
    for u in (-7.0,-4.2,-1.4,1.4,4.2,7.0): s.column(u,8.72,0.3,3.35,0.14)
    s.rail(S(-7.5,8.8,7.9,8.8),0.3,1.1,n=19)
    # Cutaway SE bay, one story
    C(0,-1.86); s.prism([(5.0,-10.41),(8.38,-10.41),(8.38,-6.5),(6.6,-8.6)],0.25,3.6,mat="wall",cap="roof")
    WIN(0,-1.86,S(8.38,-10.41,8.38,-6.5),0.5,1.3,0.95,3.2,"arch")
    # Large 1/1 windows with hooded arches, regular both floors
    for seg in (S(-8.0,6.69,8.38,6.69),S(8.38,-10.41,-8.0,-10.41)):
        for t in (0.16,0.38,0.62,0.86):
            WIN(0.2,-1.86,seg,t,1.2,0.95,3.35,"arch")
            WIN(0.2,-1.86,seg,t,1.2,4.2,6.5,"arch")
    WIN(0.2,-1.86,S(-8.0,6.69,8.38,6.69),0.5,1.6,0.15,3.3,"door")
    for t in (0.25,0.55,0.85):
        WIN(-16,-2,S(-23.82,4.5,-8.0,4.5),t,1.25,0.75,3.05,"arch")
    s.band(-8.0,8.38,-10.41,6.69,6.65,6.95,mat="trim",off=0.07)
    s.chimney(-4.0,-1.86,8.2,9.9,0.75); s.chimney(1.3,-1.86,8.2,9.9,0.75)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Service wing demoted (4.2 to 3.5m, trim, lower hip) and main hip ridge lowered so the two-story block and round tower dominate the merged footprint.
    for t in (0.25,0.55,0.85): WIN(-16,-2,S(-8.0,-8.5,-23.82,-8.5),t,1.25,0.75,3.05,"arch")
    s.box(-8.35,-7.65,4.5,6.69,0,7.0,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.0m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
