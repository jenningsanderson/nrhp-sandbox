#!/usr/bin/env python3
"""Brown Hall (88001550), New Mexico Institute of Mining and Technology, Socorro.
Evidence: Section 7 + photo eastern facade viewed. 1929 George Williamson, two-story symmetrical pitched mission tile roofs bracketed overhangs, masonry/stucco California Mission + Spanish Colonial Baroque, I-shaped curvilinear gables ends of cross sections, small circular window centre each gable, second-floor windows under gables decorative recessed arches, central entrance twisted columns dentil entablature arch, 6/6 windows.
MATCH: REASSIGNED to candidate 1 named 'Brown Hall' exact 901.1m2 I-shaped dist76m; point-in 'Wells Hall' rejected (different hall). Boundary 100x200ft. Flagged.
Anchor = footprint ring vertex-mean (-106.90423581,34.06637301), never NRHP point [-106.90518307099995, 34.066372218000026].
Frame: u 45.1m at -89.9deg, v depth 27.5m, front E. Gaps: Curvilinear gables as mission gablet + disc.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001550"; NAME='Brown Hall'; GERS="b2b2281c-73be-4dfd-be7c-99d1a3f7dd34"
ANG=-89.86; EAVE=7.4; TOTAL=9.4; W=45.1; D=27.5; OU=0.02; OV=-3.5
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.62, 0.38, 0.3, 1]; ACCENT=[0.3, 0.34, 0.4, 1]; TEXTURE="stucco"
ANCHOR=(-106.90423581,34.06637301)
FOOTPRINTS=[
 {'gersId': 'b2b2281c-73be-4dfd-be7c-99d1a3f7dd34', 'version': 2, 'outline': [[-106.9042315, 34.0665768], [-106.9043346, 34.0665766], [-106.9043342, 34.0664437], [-106.9043342, 34.0664356], [-106.9044231, 34.0664355], [-106.9044227, 34.0663259], [-106.9043355, 34.0663261], [-106.9043354, 34.0662973], [-106.9043351, 34.0661686], [-106.9042295, 34.0661688], [-106.904124, 34.066169], [-106.9041243, 34.066279], [-106.9041611, 34.0662789], [-106.9041613, 34.0663449], [-106.9041614, 34.0663551], [-106.9041614, 34.0663706], [-106.9041613, 34.066386], [-106.9041614, 34.0663953], [-106.9041616, 34.0664612], [-106.9041291, 34.0664613], [-106.9041294, 34.066577], [-106.9042315, 34.0665768]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000016000000d520cceddeb95ac00f56ad96850841400ae93a9ee0b95ac0e5d6ff9485084140e0698d9ce0b95ac03b43273a81084140e0698d9ce0b95ac023a534f680084140ce0f6d11e2b95ac08ee55df580084140a490bf0fe2b95ac05bb0f95d7d084140284701a2e0b95ac0842fa75f7d0841405de795a1e0b95ac014a80f6e7c084140fec753a0e0b95ac0d48272367808414005a568e5deb95ac0fe01203878084140d6e1e82addb95ac02881cd397808414036012b2cddb95ac0afb48cd47b0841402fb484c6ddb95ac01af5b5d37b084140c4735bc7ddb95ac0d1e05bfd7d0841408fd3c6c7ddb95ac01f36ec527e0841408fd3c6c7ddb95ac03c35f2d47e084140c4735bc7ddb95ac0c57421567f0841408fd3c6c7ddb95ac0d70d25a47f08414023939dc8ddb95ac0f939f4cc810841402af74c40ddb95ac08ef9cacd8108414089168f41ddb95ac039d55a9885084140d520cceddeb95ac00f56ad9685084140',-106.90423581,34.06637301)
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
    M(-22.53,-13.51,-17.25,10.25,0,7.4); GABLE(-22.53,-13.51,-17.25,10.25,7.4,9.2,axis="v")
    M(13.55,22.57,-17.25,10.25,0,7.4); GABLE(13.55,22.57,-17.25,10.25,7.4,9.2,axis="v")
    M(-13.51,13.55,-11.20,4.20,0,7.4); GABLE(-13.51,13.55,-11.20,4.20,7.4,9.4,axis="u")
    # Curvilinear gable on the east cross-section facade (+u end)
    s.box(22.57,23.0,-8.45,1.45,6.9,8.6,mat="wall")
    s.box(22.57,23.0,-6.7,-0.3,8.6,9.5,mat="wall")
    s.box(22.57,23.0,-5.2,-1.8,9.5,10.2,mat="wall")
    s.cyl(22.8,-3.5,1.55,9.9,10.55,mat="wall",seg=12)
    WIN(18,-3.5,S(23.0,-8.45,23.0,1.45),0.5,1.15,8.15,9.3,"disc")
    # Recessed-arch second-floor windows under the gable, regular rows
    for t in (0.22,0.5,0.78):
        WIN(18,-3.5,S(22.57,-17.25,22.57,10.25),t,1.25,4.3,6.8,"arch")
        WIN(18,-3.5,S(22.57,-17.25,22.57,10.25),t,1.15,0.95,3.3)
    # Central entrance: twisted-column porch, dentil entablature, arch
    s.box(22.57,24.6,-6.2,-0.8,0,0.3,mat="trim")
    FLAT(22.57,24.6,-6.2,-0.8,3.9)
    for v in (-5.7,-1.3):
        s.column(24.35,v,0.3,3.9,0.17,mat="accent")
        s.box(24.12,24.58,v-0.23,v+0.23,1.9,2.15,mat="trim")
    s.box(22.57,24.6,-6.2,-0.8,3.55,3.9,mat="trim")
    for i in range(7):
        v=-5.9+i*0.8; s.box(24.45,24.65,v,v+0.4,3.3,3.55,mat="trim")
    WIN(18,-3.5,S(22.57,-17.25,22.57,10.25),0.5,1.9,0.15,3.4,"arch")
    # Regular 6/6 windows on centre and cross-section walls (actual planes)
    for seg in (S(-13.51,4.2,13.55,4.2),S(13.55,-11.2,-13.51,-11.2)):
        for i in range(7):
            t=0.1+0.133*i
            WIN(0,-3.5,seg,t,1.28,0.85,3.4); WIN(0,-3.5,seg,t,1.28,4.2,6.8)
    for seg,c in ((S(-22.53,10.25,-13.51,10.25),-18),(S(13.55,10.25,22.57,10.25),18),
                  (S(-13.51,-17.25,-22.53,-17.25),-18),(S(22.57,-17.25,13.55,-17.25),18)):
        for t in (0.3,0.7):
            WIN(c,-3.5,seg,t,1.1,0.95,3.3); WIN(c,-3.5,seg,t,1.1,4.3,6.7)
    s.brackets(S(22.57,-17.25,22.57,10.25),7.25,n=14)
    s.brackets(S(-22.53,10.25,-22.53,-17.25),7.25,n=14)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # West curvilinear gable built to mirror the east (stepped tiers, round top, circular window), bracketed overhang rows added on both cross-section ends, windows widened.
    s.box(-23.0,-22.53,-8.45,1.45,6.9,8.6,mat="wall")
    s.box(-23.0,-22.53,-6.7,-0.3,8.6,9.5,mat="wall")
    s.box(-23.0,-22.53,-5.2,-1.8,9.5,10.2,mat="wall")
    s.cyl(-22.8,-3.5,1.55,9.9,10.55,mat="wall",seg=12)
    WIN(-18,-3.5,S(-23.0,1.45,-23.0,-8.45),0.5,1.15,8.15,9.3,"disc")
    for t in (0.22,0.5,0.78):
        WIN(-18,-3.5,S(-22.53,10.25,-22.53,-17.25),t,1.25,4.3,6.8,"arch")
    s.brackets(S(13.55,10.25,22.57,10.25),7.25,n=8); s.brackets(S(-22.53,-17.25,-13.51,-17.25),7.25,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.4m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
