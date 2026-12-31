#!/usr/bin/env python3
"""San Estevan del Rey Mission Church (70000417), On NM 23, Acoma.
Evidence read/viewed: 1629-42 adobe mission church 150x40ft facing east, battered walls over 35ft high (7ft/5ft thick tapering), flat adobe roof with parapet several feet high, canales, projecting vigas on corbels, bare east facade with entrance door + choir window only, square flanking towers rising to belfries with rectilinear openings, coffin plan narrowing to polygonal west sanctuary, few high south windows, one-story convento north. Photos viewed (east front/towers, north/west).
MATCH: Score145 point-in + name-sim 1.00 'San Estevan del Rey Mission Church'; footprint 45.1x21.7m close to documented 45.7x12.2m plus towers/convento edge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 45.08m at -2.4deg, v 21.67m, front facade at +u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="70000417"; NAME='San Estevan del Rey Mission Church'; GERS="4d61e6ea-12c5-4ee7-bfb4-79e308a15fe9"
ANG=-2.4; EAVE=10.7; TOTAL=15.3; W=45.08; D=21.67; CU=-7.95; CV=-1.17
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.74, 0.58, 0.42, 1]; ROOF=[0.62, 0.50, 0.38, 1]; ACCENT=[0.20, 0.14, 0.10, 1]; TRIM=[0.86, 0.7, 0.52, 1]; TEXTURE="stucco"
ANCHOR=(-107.58247923, 34.89533429)
FOOTPRINTS=[
 {'gersId': '4d61e6ea-12c5-4ee7-bfb4-79e308a15fe9', 'version': 1, 'outline': [[-107.5827032, 34.8953909], [-107.5827154, 34.8953911], [-107.5828105, 34.895365], [-107.5828148, 34.8953062], [-107.5827093, 34.8952712], [-107.5824084, 34.8952627], [-107.5824109, 34.8952238], [-107.582325, 34.8952204], [-107.5823247, 34.8952625], [-107.5823353, 34.8952631], [-107.5823268, 34.8953783], [-107.5823202, 34.8953791], [-107.5823191, 34.8954164], [-107.5823465, 34.8954167], [-107.5823988, 34.8954174], [-107.5823988, 34.8953839], [-107.5827032, 34.8953909]]},
]
PTS_UV=[(-20.69, 5.41), (-21.8, 5.39), (-30.36, 2.15), (-30.49, -4.36), (-20.7, -7.83), (6.79, -7.64), (6.74, -11.95), (14.59, -12.0), (14.42, -7.35), (13.45, -7.32), (13.71, 5.43), (14.3, 5.55), (14.23, 9.67), (11.73, 9.6), (6.96, 9.48), (7.11, 5.78)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000092d15c024be55ac06951442b9c724140097888354be55ac092d0f12c9c724140fc5069c44ce55ac0d47d00529b724140fc6772d64ce55ac0f973c06499724140cea4f21b4be55ac07d86263f987241409bbae12d46e55ac012ead8f7977241405f155e3846e55ac0e8cc87b1967241402aa913d044e55ac0245b029596724140cb89d1ce44e55ac0e86a2bf6977241409b3347fb44e55ac065e833fb977241406665a0d744e55ac0270692c19b72414036b3f1bb44e55ac0ce0248c89b724140849554b744e55ac0aa262d019d7241402a1c412a45e55ac06865b1039d724140b3ce9d0546e55ac07aa290099d724140b3ce9d0546e55ac0b6ee8bf09b72414092d15c024be55ac06951442b9c724140",ANCHOR[0],ANCHOR[1])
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
    # Battered nave, coffin-plan west sanctuary, twin east towers, convento N
    M(-24,10,-6.6,6.6,0,4.0); M(-24,10,-6,6,4.0,10.7); FLAT(-24,10,-6,6,10.7,par=1.0)
    M(-29,-24,-4.2,4.2,0,9.5); FLAT(-29,-24,-4.2,4.2,9.5,par=0.8)
    s.prism([(-29,-4.2),(-31.5,-2),(-31.5,2),(-29,4.2)],0,9.0)  # polygonal sanctuary
    for (v0,v1) in ((-7.2,-2.0),(2.0,7.2)):
        M(9.5,14.6,v0,v1,0,6.0); M(9.9,14.3,v0+0.35,v1-0.35,6.0,15.0)  # towers raised vs 35ft walls
        FLAT(9.9,14.3,v0+0.35,v1-0.35,15.0,par=0.55)
        WIN(12,(v0+v1)/2,S(14.3,v0+0.35,14.3,v1-0.35),0.5,1.55,11.7,14.3,'arch')  # belfry, enlarged
        WIN(12,(v0+v1)/2,S(14.6,v0,14.6,v1),0.5,1.0,6.8,8.8)
        s.box(11.88,12.18,(v0+v1)/2-0.15,(v0+v1)/2+0.15,15.55,17.2,mat='accent')  # cross
        s.box(11.45,12.6,(v0+v1)/2-0.13,(v0+v1)/2+0.13,16.45,16.75,mat='accent')
    WIN(-7,0,S(10,-2,10,2),0.5,2.2,0.1,3.9,'door')  # bare east facade
    WIN(-7,0,S(10,-2,10,2),0.5,1.6,6.3,9.0)  # choir window
    for t in (0.22,0.45,0.68,0.88): WIN(-7,0,S(-24,-6.0,10,-6.0),t,1.05,7.3,9.5)  # high south windows ON upper wall plane (was floating slit)
    for u in range(-22,10,4):  # canales + vigas south
        s.box(u-0.2,u+0.2,-8.0,-5.9,10.3,10.66,mat='accent')  # canales, enlarged
        s.box(u-0.16,u+0.16,-7.0,-6.1,9.5,9.82,mat='accent')  # vigas on corbels
    M(-20,8,6.6,10.4,0,3.3); FLAT(-20,8,6.6,10.4,3.3,par=0.3)  # convento demoted
    for t in (0.15,0.35,0.55,0.75,0.92): WIN(-6,8.5,S(-20,10.4,8,10.4),t,0.9,1.0,2.6)
    for u in range(-18,8,4): s.column(u,11.0,0,2.9,0.12,mat='accent')
    s.box(-20,8,10.4,11.4,2.9,3.08,mat='roof')

    # Stage 6 signature: tower string courses + belfry side openings
    for (v0,v1) in ((-7.2,-2.0),(2.0,7.2)):
        s.band(9.9,14.3,v0+0.35,v1-0.35,10.9,11.25,mat='trim',off=0.07)
        WIN(12,(v0+v1)/2,S(9.9,v1-0.35,14.3,v1-0.35),0.5,1.3,11.7,14.3,'arch')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wall eave 10.7m (35ft documented), towers total 15.5m from photos.',photo_credit='NRHP nomination Photos PDF')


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
