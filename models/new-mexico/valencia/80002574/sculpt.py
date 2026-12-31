#!/usr/bin/env python3
"""Belen Hotel (80002574), 200 Becker Ave., Belen.
Evidence read/viewed: 1907 two-story red-brick Decorative Brick hotel, flat-roofed L-plan, chamfered corner, pilasters with corbelled tops/cornice on Becker facade + one 2nd St bay, display windows/inset door first story, round-arch double-hung upper windows grouped asymmetrically, round window, segmental-arch rear windows/doors, chimneys breaking rear cornice, 1930s stucco cinderblock rear addition, HOTEL BELEN sign. Photos 1-4 viewed.
MATCH: Score39.3 dist0.7, named 'Hotel Belen', 200 Becker Ave.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 30.25m at 71.3deg, v 16.46m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002574"; NAME='Belen Hotel'; GERS="214cc4e7-023a-4120-921e-92778f5cc82f"
ANG=71.3; EAVE=7.3; TOTAL=8.6; W=30.25; D=16.46; CU=-3.23; CV=0.12
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.50, 0.22, 0.16, 1]; ROOF=[0.40, 0.37, 0.34, 1]; ACCENT=[0.10, 0.13, 0.16, 1]; TRIM=[0.84, 0.74, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-106.76951985, 34.65999943)
FOOTPRINTS=[
 {'gersId': '214cc4e7-023a-4120-921e-92778f5cc82f', 'version': 2, 'outline': [[-106.7694998, 34.6600663], [-106.7695385, 34.6600719], [-106.7695606, 34.6599681], [-106.7696251, 34.6599774], [-106.7696499, 34.6598606], [-106.7695097, 34.6598405], [-106.769482, 34.6598633], [-106.7694378, 34.6600726], [-106.7694633, 34.6600762], [-106.7694591, 34.660096], [-106.7694925, 34.6601008], [-106.7694998, 34.6600663]]},
]
PTS_UV=[(7.59, 0.63), (7.04, 4.19), (-4.48, 2.42), (-5.4, 8.35), (-18.35, 6.36), (-16.34, -6.51), (-13.14, -8.11), (10.07, -4.52), (9.7, -2.18), (11.9, -1.84), (11.42, 1.22)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000d4d1167c3fb15ac08ad8710d7d544140d3a0681e40b15ac019c16b3c7d54414092521a7b40b15ac09ef3aed57954414091aba28941b15ac0b08cb2237a544140a977a7f141b15ac0a075e84f765441401bdd9ca53fb15ac0c4094ca77554414015376e313fb15ac052aa8e667654414099d30a783eb15ac02bfe4a427d544140393effe23eb15ac019ef7d607d544140048761d13eb15ac0371c96067e5441401b81785d3fb15ac01f08da2e7e544140d4d1167c3fb15ac08ad8710d7d544140",ANCHOR[0],ANCHOR[1])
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
    # L-plan flat-roof red-brick hotel, chamfered corner, rear addition
    M(-16,10,0,7,0,7.3); FLAT(-16,10,0,7,7.3,par=0.45)
    M(-16,-4,-8,0,0,6.1); FLAT(-16,-4,-8,0,6.1,par=0.35)  # L rear wing, demoted
    M(-4,6,-8,-2,0,3.2,mat='trim'); FLAT(-4,6,-8,-2,3.2,par=0.25)  # stucco addition, demoted
    s.prism([(10,2.7),(12.9,5.8),(10,7)],0,7.3)  # chamfered corner, enlarged
    WIN(0,3.5,S(10,2.7,12.9,5.8),0.5,1.65,0.15,3.2,'door'); WIN(0,3.5,S(10,2.7,12.9,5.8),0.5,1.25,4.45,6.8,'arch')  # chamfer openings on its plane
    for u in (-15.7,-10.5,-5.5,-0.5,4.5,9.7):
        s.box(u-0.38,u+0.38,6.92,7.36,0,7.3,mat='trim'); s.box(u-0.48,u+0.48,6.88,7.44,6.55,6.95,mat='trim')  # pilasters + corbelled tops
    s.band(-16,10,0,7,6.95,7.3,mat='trim',off=0.1)  # corbelled cornice
    for t in (0.1,0.24,0.42,0.56,0.74,0.88): WIN(-3,3.5,S(-16,7,10,7),t,1.0,4.5,6.75,'arch')
    WIN(-3,3.5,S(-16,7,10,7),0.66,1.1,5.4,6.5,'disc')  # round window
    for t in (0.18,0.42,0.68): WIN(-3,3.5,S(-16,7,10,7),t,2.5,0.55,3.2)  # display storefront
    WIN(-3,3.5,S(-16,7,10,7),0.55,1.5,0.12,3.15,'door')
    s.box(-8,4,7.0,7.38,7.7,8.85,mat='trim')  # HOTEL BELEN sign panel, enlarged
    for i in range(9): s.box(-7.3+i*1.22,-6.55+i*1.22,7.38,7.52,7.98,8.55,mat='accent')
    for seg,c in ((S(-16,7,-16,-8),(-10,0)),(S(-16,-8,6,-8),(-5,-4)),(S(10,3.5,10,0),(-3,3.5))):
        for t in (0.25,0.5,0.75): WIN(c[0],c[1],seg,t,0.95,4.5,6.6,'arch'); WIN(c[0],c[1],seg,t,0.95,0.95,3.0)
    s.chimney(-12,-4,6.2,8.2,0.7); s.chimney(6,3,7.0,8.6,0.7)

    # Stage 6 signature: cornice dentils + sign posts
    for u in [x*0.95-15.2 for x in range(27)]: s.box(u-0.17,u+0.17,7.0,7.34,7.32,7.62,mat='trim')
    for u in (-7.6,3.6): s.box(u-0.12,u+0.12,7.05,7.3,7.3,7.75,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.3/total 8.0m parapet two-story from photos.',photo_credit='NRHP nomination Photos PDF')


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
