#!/usr/bin/env python3
"""Paden's Drug Store (05000204), 1200-1208 E Ave., Carrizozo.
Evidence read/viewed: 1909/1917 two-story brick two-part commercial block, SW corner E Ave/12th, east facade plate-glass storefront with brick pilasters, canted NE corner entry, wood awning east+north, 3 upper 6/6 windows, stepped brick parapet/cornice, clay-tile side/rear walls, NW bank of 4 upper windows (operating room), exterior south stairs, small cinderblock south addition; separate small 1-story wood office south is second contributing building not in this footprint. Photos 1-4 viewed.
MATCH: Point-in-footprint score90 chosen; named 'Paden's Drug Store' candidate 201m south rejected as misplaced name (address/corner, canted-corner plan and point converge here). Office building flagged, not modelled (matched building only).
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 16.37m at -22.7deg, v 16.3m, front facade at +u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000204"; NAME="Paden's Drug Store"; GERS="5a2c759e-ba18-4665-91e5-e74c25e3e5bc"
ANG=-22.7; EAVE=7.4; TOTAL=8.35; W=16.37; D=16.3; CU=1.5; CV=-1.43
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.52, 0.26, 0.18, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.10, 0.13, 0.16, 1]; TRIM=[0.8, 0.68, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-105.87881572, 33.64316849)
FOOTPRINTS=[
 {'gersId': '5a2c759e-ba18-4665-91e5-e74c25e3e5bc', 'version': 2, 'outline': [[-105.878865, 33.6431863], [-105.878885, 33.6431862], [-105.8788845, 33.6430987], [-105.8787369, 33.6430993], [-105.8787373, 33.6431685], [-105.8787758, 33.6431683], [-105.8787761, 33.6432205], [-105.8788652, 33.6432201], [-105.878865, 33.6431863]]},
]
PTS_UV=[(-4.97, 0.05), (-6.68, -0.67), (-2.9, -9.58), (9.69, -4.23), (6.7, 2.81), (3.42, 1.41), (1.17, 6.72), (-6.43, 3.49)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005726fc523f785ac01ddebded53d240407afcdea63f785ac0881ee7ec53d24040861dc6a43f785ac0d14ce60e51d2404076d2b1393d785ac04ecaee1351d240409f515f3b3d785ac0a0a86c5853d240400a61dadc3d785ac07629bf5653d2404069801cde3d785ac0f2cea10c55d24040ece5d2533f785ac09fd0460955d240405726fc523f785ac01ddebded53d24040",ANCHOR[0],ANCHOR[1])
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
    M(-6,7,-7,5,0,7.4); FLAT(-6,7,-7,5,7.4,par=0.45)
    M(-6,0,-9.2,-7,0,2.9,mat='trim'); FLAT(-6,0,-9.2,-7,2.9,par=0.2)  # cinderblock addition, demoted
    # Canted NE corner entry
    s.prism([(7,2.1),(9.1,4.2),(7,5)],0,3.6)  # canted corner, enlarged
    WIN(0,-1,S(7,2.1,9.1,4.2),0.5,1.65,0.15,3.1,'door')  # canted entry door on its wall plane
    for v in (-6.2,-3.4,-0.6,2.2):
        s.box(6.9,7.42,v-0.38,v+0.38,0,7.4,mat='trim'); s.box(6.85,7.5,v-0.48,v+0.48,6.7,7.05,mat='trim')  # pilasters + caps
    for t in (0.16,0.38,0.6): WIN(0.5,-1,S(7,-7,7,5),t,2.2,0.55,3.05)  # plate-glass storefront
    s.roof_shed_u(7,8.9,-6.8,4.8,3.55,3.25,over=0.1)  # east awning
    s.roof_shed_v(-5.8,6.8,5,6.9,3.55,3.25,over=0.1)  # north awning
    for t in (0.25,0.5,0.75): WIN(0.5,-1,S(7,-7,7,5),t,1.05,4.6,6.85)  # 3 upper 6/6
    for t in (0.12,0.3,0.48,0.66): WIN(0.5,-1,S(7,5,-6,5),t,1.0,4.6,6.85)  # NW bank of 4
    for t in (0.85,): WIN(0.5,-1,S(7,5,-6,5),t,1.6,0.55,3.05)
    M(5.2,7.15,-7,5,7.85,8.35); M(-6,7.15,3.4,5.15,7.85,8.1); M(5.9,7.15,-2.5,2.5,8.35,8.75)  # stepped parapet, 3 steps
    s.band(-6,7,-7,5,7.02,7.4,mat='trim',off=0.09)  # cornice
    for t in (0.3,0.7): WIN(0.5,-1,S(-6,5,-6,-7),t,0.95,4.6,6.8); WIN(0.5,-1,S(-6,-7,7,-7),t,0.95,1.0,2.8)

    # Stage 6 signature: cornice dentils east+north, storefront bulkheads
    for v in [x*0.9-6.3 for x in range(14)]: s.box(7.0,7.38,v-0.16,v+0.16,7.42,7.72,mat='trim')
    for u in [x*0.9-5.4 for x in range(14)]: s.box(u-0.16,u+0.16,5.0,5.38,7.42,7.72,mat='trim')
    s.box(7.0,7.3,-6.6,4.6,0,0.5,mat='trim')  # storefront bulkhead

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4/total 8.3m stepped parapet from two-story form + photos.',photo_credit='NRHP nomination Photos PDF')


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
