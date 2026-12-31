#!/usr/bin/env python3
"""Hillsboro High School (93000254), Jct. of Elenora St. and First Ave., SE corner, Hillsboro.
Evidence read/viewed: 1922 Mission-style flat-roofed adobe/cement-stucco school, U-plan around north-open patio: two classroom blocks (banks of 4 4/4 windows north+south), auditorium 62x35ft extending south beyond classrooms, small principal office in front of auditorium, triangular parapets over auditorium center and classroom entrances with slim arched louver openings, arched double doors, concrete parapet caps, terraced stone walls/steps. Photos 1-4 viewed.
MATCH: REASSIGNED: top candidate (256m2 rectangle at NRHP point) rejected, too small/regular for U-plan school; chosen 479.2m2 Y/U footprint named 'Hillsboro Community Center' (school's documented current use) dist47m, whose patio notch + south auditorium stem match Section 7 plan. Same footprint was Sullivan House top candidate and is rejected there. Provisional pending coordinator confirmation of point offset.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 36.01m at -63.8deg, v 29.25m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000254"; NAME='Hillsboro High School'; GERS="a4e121cf-3c31-4ac1-ae44-ae251b2e5a18"
ANG=-63.8; EAVE=4.6; TOTAL=7.1; W=36.01; D=29.25; CU=1.9; CV=0.9
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.86, 0.78, 0.64, 1]; ROOF=[0.50, 0.47, 0.42, 1]; ACCENT=[0.10, 0.13, 0.16, 1]; TRIM=[0.9, 0.86, 0.76, 1]; TEXTURE="stucco"
ANCHOR=(-107.56820002, 32.91932688)
FOOTPRINTS=[
 {'gersId': 'a4e121cf-3c31-4ac1-ae44-ae251b2e5a18', 'version': 2, 'outline': [[-107.5680908, 32.9194575], [-107.5681739, 32.9194395], [-107.5681444, 32.9193449], [-107.5682544, 32.9193224], [-107.5682911, 32.9194304], [-107.5683796, 32.9194146], [-107.5683348, 32.9192774], [-107.5682571, 32.9192864], [-107.568208, 32.9191534], [-107.5680908, 32.9191716], [-107.5681275, 32.9193043], [-107.5680478, 32.9193202], [-107.5680908, 32.9194575]]},
]
PTS_UV=[(-8.46, 15.53), (-10.1, 7.68), (0.51, 5.54), (-1.8, -4.78), (-14.02, -2.59), (-16.1, -10.78), (-0.65, -13.72), (1.66, -6.76), (16.88, -9.13), (19.91, 1.59), (5.23, 4.98), (6.94, 12.44)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000024ca83995be45ac0ed478ac8b075404036bc0ff65ce45ac047938b31b0754040f459547a5ce45ac0489ffb17ad754040b8f3b3475ee45ac0783d3d5bac754040e746a2e15ee45ac05f7935e5af754040ab6dd45460e45ac0833bab60af75404070cbec985fe45ac0d879c0e1aa754040110e07535ee45ac02bd43f2dab754040d65416855de45ac0ec8090d1a675404024ca83995be45ac0bcb43c6aa7754040541d72335ce45ac03dc967c3ab75404025e428e55ae45ac0aec6c848ac75404024ca83995be45ac0ed478ac8b0754040",ANCHOR[0],ANCHOR[1])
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
    # U-plan flat roofs: two classroom wings + taller auditorium stem, patio notch N
    M(-15,-4,-10,7,0,4.6); FLAT(-15,-4,-10,7,4.6,par=0.45)
    M(5,18,-8,10,0,4.6); FLAT(5,18,-8,10,4.6,par=0.45)
    M(-4,5,-13,5,0,5.6); FLAT(-4,5,-13,5,5.6,par=0.45)
    for i,(hw,hh) in enumerate(((3.7,6.35),(2.9,6.75),(2.0,7.1),(1.0,7.42))): M(0.5-hw,0.5+hw,4.78,5.24,6.05 if i==0 else (6.35,6.75,7.1)[i-1],hh)  # solid stepped triangular parapet, auditorium
    for cx,cy in ((-9.5,7.0),(11.5,10.0)):
        for i,(hw,hh) in enumerate(((3.0,5.45),(2.2,5.8),(1.3,6.12))): M(cx-hw,cx+hw,cy-0.22,cy+0.24,5.05 if i==0 else (5.45,5.8)[i-1],hh)  # classroom triangular parapets
    WIN(0.5,-4,S(-4,5.24,5,5.24),0.5,0.8,6.15,7.25,'arch')  # slim arched louver on parapet face
    for seg,c in ((S(-15,7,-4,7),(-9.5,-1)),(S(5,10,18,10),(11.5,1))):
        for t in (0.18,0.38,0.62,0.82): WIN(c[0],c[1],seg,t,1.5,1.35,3.8)  # window banks of 4
    for seg,c in ((S(-15,-10,-15,7),(-9.5,-1)),(S(18,10,18,-8),(11.5,1)),(S(-4,-13,5,-13),(0.5,-4))):
        for t in (0.25,0.5,0.75): WIN(c[0],c[1],seg,t,1.35,1.4,3.7)
    WIN(0.5,-4,S(-4,5,5,5),0.5,1.8,0.15,3.2,'arch')  # arched double doors
    WIN(-9.5,-1,S(-15,7,-4,7),0.5,1.5,0.15,3.0,'arch'); WIN(11.5,1,S(5,10,18,10),0.5,1.5,0.15,3.0,'arch')
    C(0.5,-4); s.steps(S(-4,5,5,5),0.5,w=3.6,top=0.6,n=4)
    s.band(-15,-4,-10,7,0,0.55,mat='roof',off=0.05); s.band(5,18,-8,10,0,0.55,mat='roof',off=0.05)

    # Stage 6 signature: concrete parapet caps, terraced stone walls/steps
    s.band(-15,-4,-10,7,5.02,5.22,mat='trim',off=0.06); s.band(5,18,-8,10,5.02,5.22,mat='trim',off=0.06)
    s.band(-4,5,-13,5,6.02,6.22,mat='trim',off=0.06)
    s.box(-6.5,-2.2,6.2,6.55,0,0.85,mat='roof'); s.box(3.2,7.5,6.2,6.55,0,0.85,mat='roof')  # terraced stone walls
    WIN(-9.5,-1,S(-15,7,-4,7),0.5,0.7,5.15,5.95,'arch'); WIN(11.5,1,S(5,10,18,10),0.5,0.7,5.15,5.95,'arch')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Classroom eave 4.6/auditorium parapet total 6.0m from photos.',photo_credit='NRHP nomination Photos PDF')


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
