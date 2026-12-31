#!/usr/bin/env python3
"""US Post Office--Truth or Consequences Main (90000141), 400 Main St., Truth or Consequences.
Evidence read/viewed: One-story poured-concrete Classical Revival post office on raised basement, flat roof, symmetrical north facade: 5 flat-arched bays, centered entry with double doors/transom, 2 window bays each side, pilasters, belt course, bas-relief panels, incised lettering panel, 6 steps with square buttresses + ramp; E/W facades 4 bays, rear loading platform, square chimney SW corner. Photos 1-3 viewed.
MATCH: Point-in-footprint score90 at 400 Main St.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 24.46m at 68.4deg, v 18.94m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000141"; NAME='US Post Office--Truth or Consequences Main'; GERS="61458dc6-1dda-4c09-9bb2-2ad1c984fec6"
ANG=68.4; EAVE=5.6; TOTAL=7.3; W=24.46; D=18.94; CU=2.37; CV=-0.08
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.10, 0.13, 0.16, 1]; TRIM=[0.92, 0.9, 0.84, 1]; TEXTURE="ashlar"
ANCHOR=(-107.25331149, 33.12978701)
FOOTPRINTS=[
 {'gersId': '61458dc6-1dda-4c09-9bb2-2ad1c984fec6', 'version': 2, 'outline': [[-107.2533452, 33.1299404], [-107.2534133, 33.129801], [-107.2533486, 33.1297789], [-107.25338, 33.1297145], [-107.2533233, 33.129695], [-107.2532935, 33.1297559], [-107.2532289, 33.1297338], [-107.2531591, 33.1298766], [-107.2533452, 33.1299404]]},
]
PTS_UV=[(14.6, 9.18), (-2.06, 9.39), (-2.11, 2.88), (-9.81, 2.98), (-9.86, -2.73), (-2.58, -2.83), (-2.63, -9.33), (14.44, -9.55)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004f26c9ce36d05ac0ef3614e3a1904040c6f76aec37d05ac07afeb4519d90404031df0bdd36d05ac0fd9a51989c904040795dbf6037d05ac093a8177c9a9040402634ee7236d05ac034ba83d89990404085b2f0f535d05ac0457b61d79b904040bbf9fce634d05ac0c817fe1d9b904040d4cb39c233d05ac002c2e2cb9f9040404f26c9ce36d05ac0ef3614e3a1904040",ANCHOR[0],ANCHOR[1])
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
    # Flat-roof Classical Revival: main block + west wing, no pitched roof
    M(-2.5,14.5,-9.5,9.3,0,5.6); FLAT(-2.5,14.5,-9.5,9.3,5.6,par=0.5)
    M(-9.9,-2.5,-2.8,3.0,0,4.8); FLAT(-9.9,-2.5,-2.8,3.0,4.8,par=0.4)
    s.band(-2.5,14.5,-9.5,9.3,0,0.9,mat='roof',off=0.04)  # raised basement
    s.band(-2.5,14.5,-9.5,9.3,4.5,4.9,mat='trim',off=0.1)  # belt course, strengthened
    for i,u in enumerate((-1.2,2.2,9.8,13.2)):  # 5-bay north facade, flat-arch windows
        WIN(6,0,S(-2.5,9.3,14.5,9.3),0.5+(u-6)/17.0,1.5,1.65,4.35,'arch')  # flat-arch bays
    for u in (-2.2,0.6,4.0,8.0,11.4,14.2):
        s.box(u-0.34,u+0.34,9.3,9.62,0.9,5.6,mat='trim'); s.box(u-0.44,u+0.44,9.3,9.7,5.15,5.6,mat='trim'); s.box(u-0.44,u+0.44,9.3,9.7,0.9,1.3,mat='trim')  # pilasters, capitals, bases
    WIN(6,0,S(-2.5,9.3,14.5,9.3),0.5,1.9,0.9,3.7,'door')
    s.box(2.9,9.1,9.3,9.62,4.85,5.68,mat='trim')  # incised lettering panel, enlarged
    for i in range(8): s.box(3.45+i*0.68,3.88+i*0.68,9.62,9.72,5.12,5.44,mat='accent')
    C(6,0); s.steps(S(-2.5,9.3,14.5,9.3),0.5,w=3.4,top=0.9,n=6)
    s.box(2.2,3.0,9.3,11.2,0,1.1,mat='trim'); s.box(9.0,9.8,9.3,11.2,0,1.1,mat='trim')  # step buttresses
    for t in (0.15,0.38,0.62,0.85):
        WIN(6,0,S(14.5,9.3,14.5,-9.5),t,1.25,1.7,4.3,'arch')
        WIN(6,0,S(14.5,-9.5,-2.5,-9.5),t,1.15,1.7,4.3)
    for t in (0.3,0.7): WIN(-6,0,S(-9.9,3.0,-2.5,3.0),t,1.15,1.5,3.9,'arch')
    s.box(4,10,-11.2,-9.5,0,0.85,mat='trim')  # rear loading platform
    s.chimney(-1.3,-8.3,5.2,7.3,0.95,mat='wall')

    # Stage 6 signature: bas-relief panels over window bays + parapet cap
    for u in (-1.2,2.2,9.8,13.2): s.box(u-0.85,u+0.85,9.3,9.52,4.92,5.5,mat='trim')
    s.band(-2.5,14.5,-9.5,9.3,6.02,6.22,mat='trim',off=0.07)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/total 6.1m parapet, raised-basement one-story from photos; Overture height 6.18m consistent.',photo_credit='NRHP nomination Photos PDF')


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
