#!/usr/bin/env python3
"""Cassidy, Daniel, and Sons General Merchandise Store (79001541), NM 3, Cleveland.
Evidence read/viewed: Adobe store cluster: 50ft-square store facing southeast, false front rising in three steps above pitched roof ridge, rose hard plaster over 30in adobe, sandstone foundation, main entrance centered between two large 16-light windows with white shutters, two 6/6 windows above entrance under sign, older east-third entrances in south/east walls with transoms, vault protruding SW corner; dwelling/barn in complex not modelled. Photo viewed.
MATCH: Point-in-footprint score90; footprint includes store+dwellings merged, modelled as store mass on footprint prism, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 33.16m at 57.3deg, v 18.96m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001541"; NAME='Cassidy, Daniel, and Sons General Merchandise Store'; GERS="37d9e2f0-9236-46a0-acb6-7867c0a43b31"
ANG=57.3; EAVE=4.6; TOTAL=7.45; W=33.16; D=18.96; CU=1.92; CV=-1.81
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.78, 0.52, 0.44, 1]; ROOF=[0.50, 0.48, 0.45, 1]; ACCENT=[0.10, 0.13, 0.16, 1]; TRIM=[0.95, 0.93, 0.88, 1]; TEXTURE="stucco"
ANCHOR=(-105.37182092, 35.99463323)
FOOTPRINTS=[
 {'gersId': '37d9e2f0-9236-46a0-acb6-7867c0a43b31', 'version': 4, 'outline': [[-105.3717674, 35.9948041], [-105.371868, 35.9947019], [-105.3717916, 35.9946526], [-105.3718656, 35.9945775], [-105.3718902, 35.9945934], [-105.3719352, 35.9945478], [-105.3718345, 35.9944828], [-105.3716149, 35.9947057], [-105.3717674, 35.9948041]]},
]
PTS_UV=[(18.5, 6.14), (4.1, 7.67), (3.23, -1.07), (-7.36, 0.06), (-7.07, 2.87), (-13.51, 3.56), (-14.66, -7.95), (16.76, -11.29)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000032e7e09cb575ac09fb6a1bd55ff4140749b70afcc575ac071e2506452ff41405cbbfe6ecb575ac0d1f0c1c650ff41407aa05fa5cc575ac031ebc5504eff4140fcac8d0ccd575ac0a2e826d64eff4140cc0e4cc9cd575ac085a7a1574dff41409241ee22cc575ac09e375f364bff4140348ddc89c8575ac08852318452ff4140032e7e09cb575ac09fb6a1bd55ff4140",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
SN=((U0,V1),(U1,V1)); SS=((U1,V0),(U0,V0)); SE=((U1,V0),(U1,V1)); SW=((U0,V1),(U0,V0))
F=SN; Bk=SS; Lf=SW; Rt=SE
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
    # Split merged prism: 50ft-square store east + lower dwelling west
    M(3.5,18.0,-7.5,7.0,0,5.8); GABLE(3.5,18.0,-7.5,6.6,5.2,6.4,axis='v',over=0.25)
    M(-14.0,3.5,-8.0,2.5,0,3.2); GABLE(-14.0,3.5,-8.0,2.5,3.2,4.5,axis='u')  # dwelling demoted
    M(1.5,4.5,-9.5,-7.5,0,2.6); FLAT(1.5,4.5,-9.5,-7.5,2.6,par=0.25)  # SW vault
    # Three-step false front above ridge, front +v
    M(3.5,18.0,6.55,7.45,5.7,6.6,mat='wall'); M(5.9,15.6,6.55,7.45,6.6,7.3,mat='wall')  # false front, proud of gable
    M(8.4,13.1,6.55,7.45,7.3,7.95,mat='wall')  # top step above ridge
    s.box(8.2,13.3,7.45,7.68,6.72,7.24,mat='trim')  # sign panel on false-front face
    for i in range(6): s.box(8.65+i*0.78,9.12+i*0.78,7.68,7.78,6.86,7.12,mat='accent')
    WIN(10.75,0,S(3.5,7.0,18.0,7.0),0.5,1.95,0.12,3.2,'door')  # centered entrance
    for t in (0.22,0.78):  # large 16-light windows, white shutters
        WIN(10.75,0,S(3.5,7.0,18.0,7.0),t,2.45,0.7,3.35)  # 16-light windows, enlarged
        u=3.5+14.5*t; s.box(u-1.85,u-1.38,7.0,7.18,0.7,3.35,mat='trim'); s.box(u+1.38,u+1.85,7.0,7.18,0.7,3.35,mat='trim')  # white shutters
    for t in (0.38,0.62): WIN(10.75,0,S(3.5,7.0,18.0,7.0),t,1.18,3.85,5.45)  # upper 6/6 pair under sign
    WIN(10.75,0,S(18.0,7.0,18.0,-7.5),0.25,1.3,0.12,2.9,'door')  # older east entrance
    for t in (0.55,0.85): WIN(10.75,0,S(18.0,7.0,18.0,-7.5),t,1.0,1.0,2.8)
    for t in (0.25,0.55,0.85): WIN(-5,-2,S(-14.0,2.5,3.5,2.5),t,1.0,0.9,2.7)
    WIN(-5,-2,S(-14.0,2.5,3.5,2.5),0.42,1.15,0.12,2.7,'door')
    s.band(3.5,18.0,-7.5,7.0,0,0.45,mat='trim',off=0.05)  # sandstone foundation

    # Stage 6 signature: false-front step caps + storefront cornice band
    s.box(3.4,18.1,7.3,7.58,6.5,6.68,mat='trim'); s.box(5.8,15.7,7.3,7.58,7.2,7.38,mat='trim')
    s.box(3.5,18.0,7.0,7.24,3.55,3.8,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/false-front total 6.4m from photo proportion.',photo_credit='NRHP nomination Photos PDF')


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
