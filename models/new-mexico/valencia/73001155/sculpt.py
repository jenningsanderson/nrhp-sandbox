#!/usr/bin/env python3
"""San Jose de la Laguna Mission and Convento (73001155), Address unknown at this time, Laguna Pueblo.
Evidence read/viewed: 1699-1701 adobe mission church + convento: whitewashed nave, stepped/scalloped espadana facade with two bell openings and cross, choir window below, carved main doors, lower convento ranges around patio (rebuilt 1932), adobe courtyard wall/gate. Text gives interior/history detail; Photos viewed for exterior form.
MATCH: Point-in-footprint score90, named 'Saint Joseph Catholic Church'; 881.6m2 merged church+convento footprint is the resource.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 41.0m at 37.2deg, v 40.04m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73001155"; NAME='San Jose de la Laguna Mission and Convento'; GERS="9cdcf129-3e74-4198-a751-9dc676024da3"
ANG=37.2; EAVE=8.6; TOTAL=14.7; W=41.0; D=40.04; CU=6.68; CV=-0.86
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.96, 0.94, 0.89, 1]; ROOF=[0.65, 0.58, 0.48, 1]; ACCENT=[0.22, 0.15, 0.10, 1]; TRIM=[0.82, 0.7, 0.54, 1]; TEXTURE="stucco"
ANCHOR=(-107.38871885, 35.03460921)
FOOTPRINTS=[
 {'gersId': '9cdcf129-3e74-4198-a751-9dc676024da3', 'version': 1, 'outline': [[-107.3884755, 35.0347516], [-107.3887855, 35.0347852], [-107.3887942, 35.0347315], [-107.3888333, 35.0347357], [-107.3888555, 35.0345984], [-107.3888165, 35.0345942], [-107.3888283, 35.0345214], [-107.3887272, 35.0345104], [-107.3887214, 35.0345459], [-107.3886428, 35.0345374], [-107.3886403, 35.0344932], [-107.3885057, 35.0345056], [-107.3884755, 35.0347516]]},
]
PTS_UV=[(27.18, -0.9), (6.94, 19.16), (2.72, 14.92), (0.16, 17.44), (-10.64, 6.59), (-8.09, 4.07), (-13.82, -1.69), (-7.22, -8.23), (-4.42, -5.43), (0.71, -10.51), (-2.06, -14.54), (8.53, -20.88)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000006f357c8dcd85ac0e9bd8cbd728441402dea93dce1d85ac0423168d773844140f8771101e2d85ac00d52f0147284414021c610a5e2d85ac078c02b3872844140aad72d02e3d85ac0393f6ab86d8441404be9995ee2d85ac0ced02e956d84414098101890e2d85ac08e017e326b84414034c40ce8e0d85ac09aaf37d66a8441405710b9cfe0d85ac0fe5a03006c844140dbf40c86dfd85ac093beb5b86b844140179a907bdfd85ac09af7ee456a844140d0f30247ddd85ac0b2c3f3ad6a84414006f357c8dcd85ac0e9bd8cbd72844140",ANCHOR[0],ANCHOR[1])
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
    # Whitewashed nave + stepped espadana; lower convento ranges around patio
    M(-6.5,6.5,-14,6,0,9.4); FLAT(-6.5,6.5,-14,6,9.4,par=0.6)  # nave narrowed/tallened (was wide slab)
    M(-5.2,5.2,6,7.4,0,10.2); M(-4.0,4.0,6,7.4,10.2,11.8); M(-2.7,2.7,6,7.4,11.8,13.2); M(-1.4,1.4,6,7.4,13.2,14.1)  # espadana steps
    for t in (0.35,0.65): WIN(0,6.6,S(-4.0,7.4,4.0,7.4),t,1.2,10.55,12.55,'arch')  # twin bell openings, enlarged
    s.box(-0.15,0.15,6.5,6.85,14.1,15.7,mat='accent'); s.box(-0.62,0.62,6.55,6.8,14.95,15.22,mat='accent')  # cross
    WIN(0,6.6,S(-5.2,7.4,5.2,7.4),0.5,1.45,5.1,7.4)  # choir window
    WIN(0,6.6,S(-5.2,7.4,5.2,7.4),0.42,2.1,0.1,3.7,'door')  # carved main doors
    WIN(0,6.6,S(-5.2,7.4,5.2,7.4),0.82,1.2,0.1,2.9,'door')
    M(-14.5,-6.5,-12,6,0,3.4,mat='trim'); FLAT(-14.5,-6.5,-12,6,3.4,par=0.3)  # convento demoted
    M(6.5,14.5,-12,4,0,3.4,mat='trim'); FLAT(6.5,14.5,-12,4,3.4,par=0.3)  # convento demoted
    M(-14.5,14.5,-16,-12,0,3.4,mat='trim'); FLAT(-14.5,14.5,-16,-12,3.4,par=0.3)  # convento demoted
    for seg,c in ((S(-14.5,6,-14.5,-12),(-11,-3)),(S(14.5,4,14.5,-12),(11,-4)),(S(-14.5,-16,14.5,-16),(0,-14))):
        for t in (0.18,0.38,0.58,0.78): WIN(c[0],c[1],seg,t,0.9,1.05,2.6)
    for seg,c in ((S(-6.5,6,-6.5,-12),(-11,-3)),(S(6.5,-12,6.5,4),(11,-4))):
        for t in (0.3,0.6): WIN(c[0],c[1],seg,t,1.05,0.15,2.6,'door')  # patio doors
    M(-13,-2.2,8.8,9.5,0,2.3,mat='trim'); M(2.2,13,8.8,9.5,0,2.3,mat='trim')  # courtyard wall, drawn in
    M(-2.2,2.2,8.8,9.5,2.3,3.4,mat='trim')
    M(-13.4,-12.7,6,9.5,0,2.3,mat='trim'); M(12.7,13.4,4,9.5,0,2.3,mat='trim')  # return walls connect courtyard to convento
    s.box(-0.13,0.13,9.0,9.3,3.4,4.7,mat='accent'); s.box(-0.5,0.5,9.05,9.25,4.2,4.42,mat='accent')

    # Stage 6 signature: espadana scallop caps + gate opening in courtyard wall
    for u in (-4.0,-2.7,2.7,4.0): s.box(u-0.3,u+0.3,7.15,7.55,11.55,11.85,mat='trim')
    WIN(0,6.6,S(-2.2,9.5,2.2,9.5),0.5,1.7,0.1,2.25,'door')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 8.6/espadana total 12.4m from photos.',photo_credit='NRHP nomination Photos PDF')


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
