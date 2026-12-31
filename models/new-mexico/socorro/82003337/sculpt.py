#!/usr/bin/env python3
"""Salome Store (82003337), 1st St., Magdalena.
Evidence: Section 7 sheet Bldgs 32+65 read; Photos PDF first photo is warehouse, store described: south side First between Elm/Oak, one-story adobe gable roof, front red brick Dutch gable parapet masking gable, Mission Revival, standard commercial front centre inset door flanking display windows transoms, pressed-metal ceilings, additions west brick flat-roof + concrete block, rear concrete-block gable addition.
MATCH: REASSIGNED to candidate 3 'Darrell's Valero Services' 175.7m2 south side of First dist28.9m (store+additions merged along street); top e3b142c2 footprint is half of MacDonald Mercantile east, name misplaced, rejected. Provisional, flagged.
Anchor = footprint ring vertex-mean (-107.24530645,34.11602410), never NRHP point [-107.24572061999999, 34.11606984000008].
Frame: u 22.7m at -157.1deg, v depth 7.7m, front N. Gaps: Footprint long along street vs boundary 10x30m; additions merged.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003337"; NAME='Salome Store'; GERS="a7487b09-9a0f-4f49-ad0a-d68b43016720"
ANG=-157.13; EAVE=4.2; TOTAL=6.4; W=22.7; D=7.7; OU=0.0; OV=0.0
WALL=[0.6, 0.34, 0.28, 1]; ROOF=[0.48, 0.45, 0.42, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-107.24530645,34.11602410)
FOOTPRINTS=[
 {'gersId': 'a7487b09-9a0f-4f49-ad0a-d68b43016720', 'version': 1, 'outline': [[-107.2452095, 34.1160961], [-107.2454364, 34.1160163], [-107.2454034, 34.1159521], [-107.2451765, 34.1160319], [-107.2452095, 34.1160961]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c9ca2f83b1cf5ac0b958ac3cdc0e4140dfcfdf3ab5cf5ac0c626439fd90e4140f15476b0b4cf5ac086b3b684d70e4140db4fc6f8b0cf5ac079e51f22da0e4140c9ca2f83b1cf5ac0b958ac3cdc0e4140',-107.24530645,34.11602410)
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
    M(-11.35,11.35,-3.85,3.85,0,4.2); GABLE(-11.35,11.35,-3.85,3.85,4.2,5.55,axis="u",over=0.15)
    # Red-brick Dutch-gable parapet masking the gable, front (+v):
    # stepped/curved profile in wall brick with trim coping
    s.box(-11.35,11.35,3.85,4.3,3.9,5.6,mat="wall")
    s.box(-8.5,8.5,3.85,4.3,5.6,6.55,mat="wall")
    s.box(-5.5,5.5,3.85,4.3,6.55,7.25,mat="wall")
    s.box(-2.8,2.8,3.85,4.3,7.25,7.9,mat="wall")
    s.box(-11.35,11.35,3.85,4.4,5.5,5.68,mat="trim")
    s.box(-5.5,5.5,3.85,4.4,7.15,7.33,mat="trim")
    s.box(-2.8,2.8,3.85,4.4,7.8,7.98,mat="trim")
    # Commercial front: centre inset door, flanking display windows
    WIN(0,0,S(-11.35,3.85,11.35,3.85),0.5,1.7,0.15,3.3,"door")
    s.box(-1.6,1.6,3.85,4.35,3.55,3.95,mat="trim")
    for t in (0.18,0.34,0.66,0.82):
        WIN(0,0,S(-11.35,3.85,11.35,3.85),t,2.3,0.55,3.35)
    # Sign panel in the Dutch gable, letter ticks
    s.box(-4.2,4.2,4.3,4.5,6.05,6.85,mat="accent")
    for u in (-3.6,-2.4,-1.2,0.0,1.2,2.4):
        s.box(u,u+0.7,4.5,4.6,6.3,6.62,mat="trim")
    # Stuccoed side/rear additions read as panels; regular side windows
    s.box(-11.35,-6.0,-4.02,-3.85,0,4.2,mat="trim")
    s.box(6.0,11.35,-4.02,-3.85,0,4.2,mat="trim")
    for t in (0.2,0.4,0.6,0.8):
        WIN(0,0,S(11.35,-3.85,-11.35,-3.85),t,1.05,0.95,3.2)
    for seg in (S(-11.35,3.85,-11.35,-3.85),S(11.35,-3.85,11.35,3.85)):
        WIN(0,0,seg,0.5,1.05,0.95,3.2)
    # Stage 6 fix (second fix round; judge largest discrepancy, see README):
    # Dutch-gable false front raised in taller stepped tiers (top 6.7 to 7.9m) with copings and sign panel lifted to match, masking the lowered roof ridge; stucco additions kept demoted.
    for u in (-9.8,-7.2,6.5,9.1): s.box(u,u+0.8,4.3,4.44,4.55,5.25,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.4m from nomination form + photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
