#!/usr/bin/env python3
"""Cassidy Mill (78001818), SE of Cleveland off NM 3, Cleveland.
Evidence read/viewed: 1877 three-story adobe mill 87'4x32'8 plus 16x30ft NE room, stone foundation/basement, corrugated metal roof with wooden gables, west grainery one floor / east three-level milling section, windows in gables and east/south walls, 22ft covered porch central SW wall, 18'6 overshot waterwheel at east end. Photos viewed (east gable + wheel, south elevation).
MATCH: Point-in-footprint score90; 28.2x10.3m matches documented 26.6x10.0m plan.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 28.22m at -37.0deg, v 10.29m, front facade at -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001818"; NAME='Cassidy Mill'; GERS="5b6d79cc-fb2f-44ec-bb85-d9574eefa6bb"
ANG=-37.0; EAVE=7.6; TOTAL=10.6; W=28.22; D=10.29; CU=0.0; CV=0.01
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.72, 0.55, 0.40, 1]; ROOF=[0.58, 0.59, 0.6, 1]; ACCENT=[0.25, 0.16, 0.10, 1]; TRIM=[0.66, 0.5, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-105.35867052, 35.98570203)
FOOTPRINTS=[
 {'gersId': '5b6d79cc-fb2f-44ec-bb85-d9574eefa6bb', 'version': 4, 'outline': [[-105.3585112, 35.9856622], [-105.3587606, 35.9858156], [-105.3588299, 35.9857418], [-105.3585804, 35.9855885], [-105.3585112, 35.9856622]]},
]
PTS_UV=[(14.11, 5.11), (-14.03, 5.15), (-14.11, -5.12), (14.03, -5.14)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fbcff5d8f1565ac0a3f3d02d2afe4140f90505eff5565ac07df1a0342ffe4140ed54af11f7565ac06ca68cc92cfe414024bf34fbf2565ac0276893c327fe4140fbcff5d8f1565ac0a3f3d02d2afe4140",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
SN=((U0,V1),(U1,V1)); SS=((U1,V0),(U0,V0)); SE=((U1,V0),(U1,V1)); SW=((U0,V1),(U0,V0))
F=SS; Bk=SN; Lf=SE; Rt=SW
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
    # Stepped masses: west one-floor grainery / east three-level mill
    M(-14.1,0,-5.15,5.15,0,3.8); GABLE(-14.1,0,-5.15,5.15,3.8,6.2,axis='u',gmat='trim')  # wooden gables
    M(0,14.1,-5.15,5.15,0,7.6); GABLE(0,14.1,-5.15,5.15,7.6,10.4,axis='u',gmat='trim')  # wooden gables
    M(8.8,14.2,5.15,9.2,0,3.6); s.roof_shed_v(8.8,14.2,5.15,9.4,4.0,3.45,over=0.2)  # NE 16x30 room, enlarged
    for u in (-12,-9,-6,-3): s.column(u,6.6,0,2.6,0.09,mat='accent')  # lean-to rafters N
    s.box(-13,0,5.15,7.25,2.6,2.8,mat='roof')  # lean-to, deepened
    s.band(-14.1,14.1,-5.15,5.15,0,1.1,mat='roof',off=0.06)  # stone basement
    for t in (0.2,0.5,0.8):
        WIN(7,0,S(0,-5.15,14.1,-5.15),t,1.0,1.4,3.1); WIN(7,0,S(0,-5.15,14.1,-5.15),t,1.0,4.4,6.2)
        WIN(7,0,S(14.1,5.15,0,5.15),t,1.0,4.4,6.2)
    for t in (0.3,0.7):
        WIN(7,0,S(14.1,-5.15,14.1,5.15),t,1.0,1.4,3.1); WIN(7,0,S(14.1,-5.15,14.1,5.15),t,0.9,5.6,7.1)
        WIN(-7,0,S(-14.1,-5.15,0,-5.15),t,1.0,1.2,2.9)
    WIN(7,0,S(14.1,-5.15,14.1,5.15),0.5,0.9,8.2,9.6)  # east gable window
    WIN(-7,0,S(-14.1,5.15,-14.1,-5.15),0.5,0.9,4.2,5.5)  # west gable window
    WIN(7,0,S(0,-5.15,14.1,-5.15),0.62,1.3,0.15,2.8,'door')
    # 22ft covered porch, central SW (-v) wall
    s.box(-3.4,3.4,-7.0,-5.15,0,0.25,mat='trim')
    for u in (-3.1,-1.0,1.0,3.1): s.column(u,-6.7,0.25,3.1,0.11,mat='accent')
    s.roof_shed_v(-3.6,3.6,-7.1,-5.0,3.1,3.7,over=0.15)
    # Vertical 18'6 overshot waterwheel at east gable (rim+spokes+hub)
    for i in range(16):
        a=2*math.pi*i/16; vv=2.82*math.cos(a); hh=3.0+2.82*math.sin(a)
        s.box(14.55,14.95,vv-0.22,vv+0.22,hh-0.22,hh+0.22,mat='accent')
    for i in range(8):
        a=2*math.pi*i/8
        for r in (0.9,1.8,2.6):
            vv=r*math.cos(a); hh=3.0+r*math.sin(a)
            s.box(14.62,14.88,vv-0.13,vv+0.13,hh-0.13,hh+0.13,mat='accent')
    s.box(14.4,15.1,-0.35,0.35,2.65,3.35,mat='accent')
    s.box(14.6,14.9,-2.6,-2.3,0,2.2,mat='accent'); s.box(14.6,14.9,2.3,2.6,0,2.2,mat='accent')

    # Stage 6 signature: continuous waterwheel — 24 rim segments, dense spokes,
    # paddles; covers the chunky dotted stage-5 wheel at the east gable
    for i in range(24):
        a=2*math.pi*i/24; vv=2.82*math.cos(a); hh=3.0+2.82*math.sin(a)
        s.box(14.5,15.0,vv-0.2,vv+0.2,hh-0.2,hh+0.2,mat='trim')
        s.box(14.42,15.08,vv-0.3,vv+0.3,hh-0.09,hh+0.09,mat='accent')  # paddle
    for i in range(8):
        a=2*math.pi*i/8
        for r in (0.45,0.85,1.25,1.65,2.05,2.45,2.75):
            vv=r*math.cos(a); hh=3.0+r*math.sin(a)
            s.box(14.62,14.9,vv-0.11,vv+0.11,hh-0.11,hh+0.11,mat='accent')
    WIN(11.5,7,S(8.8,9.2,14.2,9.2),0.5,1.05,1.1,2.8)  # NE room window

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/total 10.6m from three-story mill section + photos.',photo_credit='NRHP nomination Photos PDF')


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
