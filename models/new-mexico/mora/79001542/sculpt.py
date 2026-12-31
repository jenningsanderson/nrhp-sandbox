#!/usr/bin/env python3
"""Strong, J. P., Store (79001542), NM 21 and NM 120, Ocate.
Evidence read/viewed: c.1906 long narrow dark-red unplastered adobe store, sandstone foundation, corrugated metal pitched roof, pressed-metal false front simulating stone with decorative cornice and 'J.P. Strong' sign, frame porch shading plate-glass display facade (orange/green paneled woodwork), recessed double glass-over-wood doors, two small windows under eaves each side, large doorway mid west wall, chimney rear. Photos 1-3 viewed.
MATCH: Score35.7 dist4.3 at NM21/NM120 junction; long 27.1x10.0m plan matches long narrow store.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 27.05m at 45.4deg, v 10.0m, front facade at -u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001542"; NAME='Strong, J. P., Store'; GERS="cec26e87-0d14-4be1-9210-2789b1858858"
ANG=45.4; EAVE=4.3; TOTAL=7.35; W=27.05; D=10.0; CU=-0.0; CV=0.0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.45, 0.20, 0.14, 1]; ROOF=[0.62, 0.62, 0.6, 1]; ACCENT=[0.14, 0.11, 0.09, 1]; TRIM=[0.72, 0.64, 0.54, 1]; TEXTURE="brick"
ANCHOR=(-105.04868935, 36.17530538)
FOOTPRINTS=[
 {'gersId': 'cec26e87-0d14-4be1-9210-2789b1858858', 'version': 4, 'outline': [[-105.0488344, 36.1752498], [-105.0487548, 36.1751871], [-105.0485443, 36.1753609], [-105.0486239, 36.1754237], [-105.0488344, 36.1752498]]},
]
PTS_UV=[(-13.53, 4.96), (-13.44, -5.0), (13.52, -4.97), (13.44, 5.0)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000deba511a20435ac0b6d0df956e16424079e173cc1e435ac02e97e8876c164240103a8d591b435ac0a23fd9397216424074136ba71c435ac0bf38a74874164240deba511a20435ac0b6d0df956e164240",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
SN=((U0,V1),(U1,V1)); SS=((U1,V0),(U0,V0)); SE=((U1,V0),(U1,V1)); SW=((U0,V1),(U0,V0))
F=SW; Bk=SE; Lf=SS; Rt=SN
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5/6 fixes (judge largest discrepancies; see README): split masses,
    # panelized roofs on each mass, openings on mass faces, true materials.
    def C(u,v): s.B.c=tuple(T(u,v))
    def M(u0,u1,v0,v1,h0,h1,mat='wall'):
        C((u0+u1)/2,(v0+v1)/2)
        for p,q in [((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]:
            n=max(1,int(math.hypot(q[0]-p[0],q[1]-p[1])/0.9)); m=max(1,int((h1-h0)/0.9))
            for i in range(n):
                a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
                for j in range(m): s.seg(a,b,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
    def FLAT(u0,u1,v0,v1,h,par=0.0):
        nu=max(1,int((u1-u0)/1.2)); nv=max(1,int((v1-v0)/1.2))
        for i in range(nu):
            for j in range(nv):
                a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu; c=v0+(v1-v0)*j/nv; d=v0+(v1-v0)*(j+1)/nv
                s.B.roof_quad('roof',(T(a,c),h),(T(b,c),h),(T(b,d),h),(T(a,d),h))
        if par:
            s.band(u0,u1,v0,v1,h,h+par,mat='wall',off=0.04)
            s.band(u0,u1,v0,v1,h+par,h+par+0.12,mat='trim',off=0.09)
    def TRI(u0,u1,v,h0,h1,gmat='wall'):
        um=(u0+u1)/2; k=max(2,int((u1-u0)/1.2))
        for i in range(k):
            a=u0+(u1-u0)*i/k; b=u0+(u1-u0)*(i+1)/k
            s.B.g.triangle(gmat,[T(a,v)[0],h0,-T(a,v)[1]],[T(b,v)[0],h0,-T(b,v)[1]],[T(um,v)[0],h1,-T(um,v)[1]])
    def GABLE(u0,u1,v0,v1,eave,ridge,axis='u',over=0.3,mat='roof',gmat='wall'):
        if axis=='u':
            vm=(v0+v1)/2; n=max(1,int((u1-u0)/1.8))
            for i in range(n):
                a=u0-over+(u1-u0+2*over)*i/n; b=u0-over+(u1-u0+2*over)*(i+1)/n
                s.B.roof_quad(mat,(T(a,v0-over),eave),(T(b,v0-over),eave),(T(b,vm),ridge),(T(a,vm),ridge))
                s.B.roof_quad(mat,(T(b,v1+over),eave),(T(a,v1+over),eave),(T(a,vm),ridge),(T(b,vm),ridge))
            for u in (u0,u1):
                k=max(2,int((v1-v0)/1.2))
                for i in range(k):
                    a=v0+(v1-v0)*i/k; b=v0+(v1-v0)*(i+1)/k
                    s.B.g.triangle(gmat,[T(u,a)[0],eave,-T(u,a)[1]],[T(u,b)[0],eave,-T(u,b)[1]],[T(u,vm)[0],ridge,-T(u,vm)[1]])
        else:
            um=(u0+u1)/2; n=max(1,int((v1-v0)/1.8))
            for i in range(n):
                a=v0-over+(v1-v0+2*over)*i/n; b=v0-over+(v1-v0+2*over)*(i+1)/n
                s.B.roof_quad(mat,(T(u1+over,a),eave),(T(u1+over,b),eave),(T(um,b),ridge),(T(um,a),ridge))
                s.B.roof_quad(mat,(T(u0-over,b),eave),(T(u0-over,a),eave),(T(um,a),ridge),(T(um,b),ridge))
            for v in (v0,v1): TRI(u0,u1,v,eave,ridge,gmat)
    def HIP(u0,u1,v0,v1,eave,ridge,inset,over=0.3,mat='roof'):
        u0-=over; u1+=over; v0-=over; v1+=over
        if (u1-u0)>=(v1-v0):
            vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=max(1,int((u1-u0)/1.8))
            for i in range(n):
                x0=u0+(u1-u0)*i/n; x1=u0+(u1-u0)*(i+1)/n
                r0=a+(b-a)*i/n; r1=a+(b-a)*(i+1)/n
                s.B.roof_quad(mat,(T(x0,v0),eave),(T(x1,v0),eave),(T(r1,vm),ridge),(T(r0,vm),ridge))
                s.B.roof_quad(mat,(T(x1,v1),eave),(T(x0,v1),eave),(T(r0,vm),ridge),(T(r1,vm),ridge))
            for (u,r) in ((u0,a),(u1,b)):
                k=max(2,int((v1-v0)/1.2))
                for i in range(k):
                    p=v0+(v1-v0)*i/k; q=v0+(v1-v0)*(i+1)/k
                    s.B.g.triangle(mat,[T(u,p)[0],eave,-T(u,p)[1]],[T(u,q)[0],eave,-T(u,q)[1]],[T(r,vm)[0],ridge,-T(r,vm)[1]])
        else:
            um=(u0+u1)/2; a,b=v0+inset,v1-inset; n=max(1,int((v1-v0)/1.8))
            for i in range(n):
                y0=v0+(v1-v0)*i/n; y1=v0+(v1-v0)*(i+1)/n
                r0=a+(b-a)*i/n; r1=a+(b-a)*(i+1)/n
                s.B.roof_quad(mat,(T(u1,y0),eave),(T(u1,y1),eave),(T(um,r1),ridge),(T(um,r0),ridge))
                s.B.roof_quad(mat,(T(u0,y1),eave),(T(u0,y0),eave),(T(um,r0),ridge),(T(um,r1),ridge))
            for (v,r) in ((v0,a),(v1,b)): TRI(u0,u1,v,eave,ridge,mat) if False else None
            for (v,r) in ((v0,a),(v1,b)):
                k=max(2,int((u1-u0)/1.2))
                for i in range(k):
                    p=u0+(u1-u0)*i/k; q=u0+(u1-u0)*(i+1)/k
                    s.B.g.triangle(mat,[T(p,v)[0],eave,-T(p,v)[1]],[T(q,v)[0],eave,-T(q,v)[1]],[T(um,r)[0],ridge,-T(um,r)[1]])
    def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
    def WIN(cu,cv,seg,t,w,h0,h1,kind='rect',mat='accent'):
        # Stage 6: solid box openings proud of the wall plane (frame, pane,
        # muntins, sill) so openings stay regular in any render, replacing
        # fan-triangulated panes that deformed into X/bowtie shapes.
        C(cu,cv); a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        d=((b[0]-a[0])/L,(b[1]-a[1])/L); n=(d[1],-d[0])
        c=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
        if (c[0]-cu)*n[0]+(c[1]-cv)*n[1]<0: n=(-n[0],-n[1])
        yaw=-_th-math.atan2(d[1],d[0]); fm='accent' if mat=='trim' else 'trim'
        def BX(dist,wid,hh0,hh1,dep,m,along=0.0):
            u=c[0]+n[0]*dist+d[0]*along; v=c[1]+n[1]*dist+d[1]*along
            x,y=T(u,v); s.B.g.box(m,[x,(hh0+hh1)/2,-y],[wid,hh1-hh0,dep],yaw=yaw)
        if kind=='disc':
            BX(0.09,w+0.3,h0-0.12,h1+0.12,0.18,fm)
            aa,bb=T(*seg[0]),T(*seg[1]); s.B.disc(aa,bb,t,w,(h0+h1)/2,mat,off=0.26,ring=True); return
        BX(0.09,w+0.24,h0-0.09,h1+0.09,0.18,fm)  # frame on wall plane
        if kind=='arch':
            spring=h1-w*0.30; BX(0.16,w,h0,spring,0.12,mat)
            for fw,lo,hi in ((0.84,0.05,0.40),(0.60,0.38,0.70),(0.32,0.68,0.95)):
                BX(0.16,w*fw,spring+(h1-spring)*lo,spring+(h1-spring)*hi,0.12,mat)
            BX(0.18,0.2,h1-0.05,h1+0.3,0.14,fm)  # keystone
        elif kind=='door':
            BX(0.16,w,h0,h1,0.12,mat)
            BX(0.24,w*0.62,h1-0.9,h1-0.2,0.06,fm)  # glazed upper panel
            if w>1.3: BX(0.24,0.09,h0,h1,0.06,fm)
        else:
            BX(0.16,w,h0,h1,0.12,mat)
            for along in ((-w/6,w/6) if w>0.85 else (0.0,)):
                BX(0.24,0.07,h0+0.03,h1-0.03,0.06,fm,along=along)
            BX(0.24,w*0.94,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.06,fm)
        BX(0.12,w+0.34,h0-0.16,h0-0.05,0.24,fm)  # sill
    M(-13.5,13.5,-5,5,0,4.3); GABLE(-13.5,13.5,-5,5,4.3,6.2,axis='u')
    # Pressed-metal false front (trim) hiding gable, cornice + sign
    M(-13.95,-13.45,-5,5,0,6.7,mat='trim'); M(-13.95,-13.45,-3.2,3.2,6.7,7.35,mat='trim')
    s.band(-13.95,-13.4,-5,5,6.45,6.72,mat='accent',off=0.06)
    s.box(-14.18,-13.95,-3.1,3.1,5.4,6.45,mat='accent')  # J.P. Strong sign, enlarged
    for i in range(7): s.box(-14.28,-14.18,-2.65+i*0.82,-2.18+i*0.82,5.72,6.14,mat='trim')
    # Frame porch shading plate-glass facade (front -u)
    s.box(-15.6,-13.5,-4.8,4.8,0,0.22,mat='trim')
    for v in (-4.4,-2.2,0,2.2,4.4): s.column(-15.3,v,0.22,3.35,0.14,mat='accent')
    s.roof_shed_u(-15.7,-13.3,-4.9,4.9,3.35,3.75,over=0.12)
    for t in (0.21,0.79): WIN(0,0,S(-13.5,5,-13.5,-5),t,3.0,0.45,3.18)  # plate-glass display, enlarged
    WIN(0,0,S(-13.5,5,-13.5,-5),0.5,1.8,0.12,3.0,'door')  # recessed double doors
    for seg in (S(-13.5,-5,13.5,-5),S(13.5,5,-13.5,5)):
        for t in (0.2,0.45,0.7,0.9): WIN(0,0,seg,t,0.92,3.12,4.12)  # small under-eave windows
    WIN(0,0,S(-13.5,-5,13.5,-5),0.5,1.7,0.12,2.9,'door')  # large side doorway
    s.chimney(10.5,1.5,5.2,7.0,0.6)
    s.band(-13.5,13.5,-5,5,0,0.4,mat='trim',off=0.05)

    # Stage 6 signature: pressed-metal cornice dentils + display bulkheads
    for v in [x*0.72-4.68 for x in range(14)]: s.box(-14.22,-13.9,v-0.17,v+0.17,6.72,7.05,mat='accent')
    s.box(-14.05,-13.9,-5,5,7.05,7.35,mat='trim')
    for v in (-2.9,2.9): s.box(-13.68,-13.5,v-1.55,v+1.55,0,0.42,mat='accent')  # paneled bulkheads
    for v in (-4.4,-1.4,1.4,4.4): s.box(-13.98,-13.88,v-0.22,v+0.22,0,5.4,mat='accent')  # false-front pilaster strips

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.3/false-front total 6.6m from photos.',photo_credit='NRHP nomination Photos PDF')


def main():
    import json
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:  # every material: explicit evidence-colour factor
        m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[m["name"]]
        m["pbrMetallicRoughness"].pop("baseColorTexture",None)
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
