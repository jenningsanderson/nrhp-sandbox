#!/usr/bin/env python3
"""Baca, Miguel E., House (78001835), NM 47, Adelino.
Evidence read/viewed: c.1895 adobe house/store 80x30ft, hard plaster, west side NM47 long axis to road, originally flat roof, 1920s hipped corrugated-metal roof superimposed (dormers later removed), two front entrances (store+residence), store double doors with transom flanked by windows at north end, long portales formerly both sides (east removed 1962, west remains), 15ft-square summer kitchen SW + winery NW. Photos 1-4 viewed.
MATCH: Point-in-footprint score90 on NM47; footprint wider than 80x30ft due to portal/additions merged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 30.37m at 66.6deg, v 24.81m, front facade at +u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001835"; NAME='Baca, Miguel E., House'; GERS="c17c4b69-092e-476a-97aa-1b045bb93515"
ANG=66.6; EAVE=3.9; TOTAL=6.6; W=30.37; D=24.81; CU=2.5; CV=-2.6
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.84, 0.72, 0.54, 1]; ROOF=[0.55, 0.54, 0.50, 1]; ACCENT=[0.10, 0.13, 0.16, 1]; TRIM=[0.76, 0.64, 0.48, 1]; TEXTURE="stucco"
ANCHOR=(-106.73086153, 34.71182483)
FOOTPRINTS=[
 {'gersId': 'c17c4b69-092e-476a-97aa-1b045bb93515', 'version': 2, 'outline': [[-106.730759, 34.7119624], [-106.7309176, 34.7119407], [-106.730886, 34.7117844], [-106.7309493, 34.7117758], [-106.7309396, 34.7117277], [-106.7307177, 34.711758], [-106.730759, 34.7119624]]},
]
PTS_UV=[(17.68, -2.57), (9.71, 9.8), (-4.99, 0.28), (-8.17, 5.22), (-12.69, 2.29), (-1.55, -15.01)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007e9065c1c4ae5ac0a7fd7b95215b414088049d5ac7ae5ac07e9873df205b4140acc612d6c6ae5ac0c8e64fc01b5b41402fa292dfc7ae5ac0c88a2b781b5b41407c56e3b6c7ae5ac02294ade4195b4140ef062c14c4ae5ac04c55dae21a5b41407e9065c1c4ae5ac0a7fd7b95215b4140",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
SN=((U0,V1),(U1,V1)); SS=((U1,V0),(U0,V0)); SE=((U1,V0),(U1,V1)); SW=((U0,V1),(U0,V0))
F=SE; Bk=SW; Lf=SN; Rt=SS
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
    # 80x30ft house/store, superimposed hip roof, west portales
    M(-12,12,-4.5,4.5,0,3.9); HIP(-12,12,-4.5,4.5,3.9,6.0,4.2,over=0.4)
    s.box(-11,11,-6.6,-4.5,0,0.25,mat='trim'); s.roof_shed_v(-11.2,11.2,-6.8,-4.3,2.95,3.45,over=0.12)
    for u in range(-10,12,4): s.column(u,-6.35,0.25,2.95,0.15,mat='accent')
    WIN(0,0,S(12,-4.5,12,4.5),0.5,1.9,0.12,2.95,'door')  # store double doors + transom
    for t in (0.18,0.82): WIN(0,0,S(12,-4.5,12,4.5),t,1.05,0.95,2.8)
    WIN(0,0,S(-12,-4.5,12,-4.5),0.3,1.2,0.12,2.8,'door')  # residence entrance
    for seg in (S(-12,-4.5,12,-4.5),S(12,4.5,-12,4.5)):
        for t in (0.1,0.24,0.45,0.62,0.74,0.86,0.95): WIN(0,0,seg,t,1.05,0.9,2.85)  # long-face rhythm filled
    M(-16,-11.5,-9,-4.5,0,2.7,mat='trim'); FLAT(-16,-11.5,-9,-4.5,2.7,par=0.2)  # summer kitchen, demoted
    M(-16,-11.5,4.5,9,0,2.9,mat='trim'); GABLE(-16,-11.5,4.5,9,2.9,4.1,axis='u')  # winery, demoted
    s.chimney(-4,0,5.2,6.6,0.55)

    # Stage 6 signature: store transom + portales beam, kitchen/winery openings
    WIN(0,0,S(12,-4.5,12,4.5),0.5,1.9,3.02,3.5)
    s.box(-11.2,11.2,-6.85,-6.55,2.72,2.98,mat='accent')  # portales beam
    WIN(-13.7,-6.7,S(-16,-9,-11.5,-9),0.5,1.1,0.12,2.4,'door')
    WIN(-13.7,6.7,S(-11.5,9,-16,9),0.5,1.1,0.12,2.5,'door')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9/hip total 6.0m from photos.',photo_credit='NRHP nomination Photos PDF')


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
