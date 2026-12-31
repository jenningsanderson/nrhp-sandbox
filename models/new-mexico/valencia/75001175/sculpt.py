#!/usr/bin/env python3
"""Luna, Tranquilino, House (75001175), SW of Los Lunas at jct. of U.S. 85 and NM 6, Los Lunas.
Evidence read/viewed: Early-1880s fourteen-room Victorian adobe-terrone house, rectangular main block + square rear kitchen, two-story portico on four pillars (frieze with paired Italianate brackets on all sides), north bay window, east bay window with 3 double-hung, remaining double-hung with trim, truncated metal hip roof, four brick chimneys main + one kitchen (lowered). Photos viewed (NE corner portico).
MATCH: REASSIGNED to named 'Luna Mansion' footprint dist71m score13.2; nearest Blake's Lotaburger (29.2m) and smoke shop rejected by name/use. Address jct US85/NM6; NRHP point offset NE. Provisional on point offset, identity by name+form.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 32.28m at -7.5deg, v 14.81m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001175"; NAME='Luna, Tranquilino, House'; GERS="ee3e87f8-9bd7-482b-a15b-0bc12e622a6e"
ANG=-7.5; EAVE=7.6; TOTAL=9.9; W=32.28; D=14.81; CU=0.46; CV=-0.48
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.86, 0.76, 0.60, 1]; ROOF=[0.40, 0.37, 0.34, 1]; ACCENT=[0.10, 0.13, 0.16, 1]; TRIM=[0.94, 0.92, 0.86, 1]; TEXTURE="stucco"
ANCHOR=(-106.736922, 34.80745102)
FOOTPRINTS=[
 {'gersId': 'ee3e87f8-9bd7-482b-a15b-0bc12e622a6e', 'version': 3, 'outline': [[-106.736906, 34.807492], [-106.7369744, 34.8075105], [-106.7369811, 34.8074938], [-106.7370425, 34.8075104], [-106.7370637, 34.8074573], [-106.737082, 34.8074623], [-106.7371007, 34.8074155], [-106.7370446, 34.8074004], [-106.7370318, 34.8074326], [-106.7368912, 34.8073947], [-106.7368539, 34.8073847], [-106.7368039, 34.8073712], [-106.7367731, 34.8073629], [-106.7367394, 34.8074471], [-106.7368069, 34.8074653], [-106.7368288, 34.8074712], [-106.7368201, 34.807493], [-106.7368837, 34.8075101], [-106.7368993, 34.8074709], [-106.736913, 34.8074746], [-106.736906, 34.807492]]},
]
PTS_UV=[(0.86, 4.68), (-5.61, 5.89), (-5.97, 3.98), (-11.78, 5.07), (-12.93, -1.01), (-14.66, -0.68), (-15.68, -6.03), (-10.38, -7.01), (-9.68, -3.33), (3.61, -5.8), (7.13, -6.45), (11.86, -7.34), (14.77, -7.88), (16.6, 1.75), (10.22, 2.94), (8.15, 3.33), (8.63, 5.82), (2.62, 6.93), (1.77, 2.45), (0.48, 2.69)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000007a8ec87729af5ac00de4d9e55b6741404f7fac962aaf5ac09b560a815c6741404991c6b22aaf5ac0845cf3f45b674140c6504eb42baf5ac0069733805c67414066a4390d2caf5ac04f35c4c25a674140191efb592caf5ac060a0b5ec5a674140f5166aa82caf5ac049641f6459674140612c1dbd2baf5ac07f6374e5586741402b476d872baf5ac0b45c91f359674140742db53929af5ac05cbba3b558674140869b429d28af5ac038e5c061586741402d848bcb27af5ac0bbdd81f057674140a4445c4a27af5ac07ac0e1aa576741402e2b03bd26af5ac001e0336d5a674140e6bd20d827af5ac0d113e0055b6741400fb0fb3328af5ac01f3b5e375b67414045227e0f28af5ac0dd5f3dee5b674140271d401a29af5ac04858af7d5c674140807cae5b29af5ac060fcd9345b674140d3bf249529af5ac0e3ace3535b6741407a8ec87729af5ac00de4d9e55b674140",ANCHOR[0],ANCHOR[1])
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
    M(-11,11,-6,5,0,7.6); HIP(-11,11,-6,5,7.6,9.5,5.2,over=0.35)  # truncated hip
    M(-4,4,-10.5,-6,0,5.0); HIP(-4,4,-10.5,-6,5.0,6.3,2.2,over=0.25)  # rear kitchen, demoted
    # Two-story portico on four pillars, frieze + brackets
    s.box(-5.4,5.4,5,8.4,0,0.4,mat='trim'); s.box(-5.4,5.4,5,8.4,3.95,4.2,mat='trim')
    s.box(-5.6,5.6,4.9,8.6,7.35,7.75,mat='trim')
    for u in (-4.8,-1.6,1.6,4.8):
        s.column(u,7.9,0.4,7.35,0.31); s.box(u-0.46,u+0.46,7.48,8.32,6.9,7.35,mat='trim')
    for i in range(12): s.box(-5.25+i*0.95,-4.78+i*0.95,8.3,8.68,6.88,7.35,mat='accent')  # Italianate brackets, enlarged
    s.rail(((-4.8,7.9),(4.8,7.9)),4.2,5.15,n=15)
    for seg in (S(-11,5,-5.4,5),S(5.4,5,11,5)):
        WIN(0,0,seg,0.5,1.15,4.6,6.9); WIN(0,0,seg,0.5,1.15,0.95,3.3)  # documented double-hung, not arch
    for t in (0.3,0.5,0.7): WIN(0,0,S(-5.4,5,5.4,5),t,1.05,4.6,6.9)
    WIN(0,0,S(-5.4,5,5.4,5),0.5,1.7,0.15,3.4,'door')
    # Bay windows front-east and east face
    s.prism([(7.2,5),(10.8,5),(10.0,7.15),(8.0,7.15)],0.45,7.0)  # north bay, enlarged
    WIN(9,5.8,S(8.0,7.15,10.0,7.15),0.5,1.55,1.0,3.3); WIN(9,5.8,S(8.0,7.15,10.0,7.15),0.5,1.55,4.55,6.7)
    WIN(9,5.8,S(7.2,5,8.0,7.15),0.5,1.05,1.0,3.3); WIN(9,5.8,S(10.0,7.15,10.8,5),0.5,1.05,1.0,3.3)
    s.prism([(11,-2.8),(11,1.8),(13.15,1.0),(13.15,-2.0)],0.45,7.0)  # east bay, enlarged
    WIN(11.8,-0.5,S(13.15,-2.0,13.15,1.0),0.5,1.55,1.0,3.3); WIN(11.8,-0.5,S(13.15,-2.0,13.15,1.0),0.5,1.55,4.55,6.7)
    WIN(11.8,-0.5,S(11,1.8,13.15,1.0),0.5,1.05,1.0,3.3); WIN(11.8,-0.5,S(13.15,-2.0,11,-2.8),0.5,1.05,1.0,3.3)  # 3 double-hung per bay floor
    for seg in (S(11,5,11,-6),S(-11,-6,-11,5),S(11,-6,-11,-6)):
        for t in (0.25,0.75): WIN(0,0,seg,t,1.0,4.6,6.85); WIN(0,0,seg,t,1.0,0.95,3.25)
    for (u,v) in ((-8,0),(8,0),(-3.5,-3),(3.5,-3),(0,-8.2)): s.chimney(u,v,7.8,9.9,0.7,mat='accent')

    # Stage 6 signature: bay cornices + portico frieze band
    s.box(7.6,10.4,5.6,7.35,7.0,7.3,mat='trim'); s.box(11.6,13.35,-2.4,1.4,7.0,7.3,mat='trim')
    s.box(-5.6,5.6,8.35,8.65,7.35,7.75,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/total 9.8m two-story + truncated hip from photos; Overture height 4.66m understates.',photo_credit='NRHP nomination Photos PDF')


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
