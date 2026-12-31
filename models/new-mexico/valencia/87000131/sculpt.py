#!/usr/bin/env python3
"""Wittwer, Dr. William Frederick, House (87000131), NM 6, W of US 85, Los Lunas.
Evidence read/viewed: 1904-17 vernacular adobe house now restaurant: south section approx 25x25ft stuccoed adobe, hipped corrugated-metal roof with gabled dormers south+north (single fixed pane), enclosed porches south+east, center connector 20x9ft, north section 25x14ft adobe single gable corrugated metal, 1985 hipped adobe addition north, deep-set doors/windows. Photos 1-4 viewed.
MATCH: Nearest dist8.0m score32 on NM6 west of US85 (road evidence), named Teofilos (restaurant use documented); 560.9m2 footprint merged with restaurant additions/parking structures, provisional.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 34.0m at 89.5deg, v 27.07m, front facade at -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000131"; NAME='Wittwer, Dr. William Frederick, House'; GERS="810ee57b-90ab-42b1-9848-ed80a58258e3"
ANG=89.5; EAVE=3.9; TOTAL=6.5; W=34.0; D=27.07; CU=-2.12; CV=1.29
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.86, 0.78, 0.64, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.10, 0.13, 0.16, 1]; TRIM=[0.92, 0.86, 0.74, 1]; TEXTURE="stucco"
ANCHOR=(-106.73655003, 34.80813142)
FOOTPRINTS=[
 {'gersId': '810ee57b-90ab-42b1-9848-ed80a58258e3', 'version': 2, 'outline': [[-106.7364151, 34.8082297], [-106.7365295, 34.8082659], [-106.7365595, 34.8082018], [-106.7365847, 34.8082098], [-106.7365665, 34.8082488], [-106.7366049, 34.8082609], [-106.7366215, 34.8082254], [-106.7366367, 34.8082302], [-106.7367129, 34.8080664], [-106.7366589, 34.8080495], [-106.736654, 34.80806], [-106.736602, 34.8080439], [-106.7366231, 34.8079982], [-106.7364942, 34.8079581], [-106.7364435, 34.808068], [-106.7364752, 34.8080779], [-106.7364683, 34.8080917], [-106.7364531, 34.8080869], [-106.7364358, 34.8081236], [-106.7364612, 34.8081316], [-106.7364151, 34.8082297]]},
]
PTS_UV=[(10.96, -12.24), (14.88, -1.76), (7.77, 0.93), (8.64, 3.24), (12.96, 1.61), (14.27, 5.13), (10.34, 6.62), (10.85, 8.01), (-7.31, 14.83), (-9.14, 9.88), (-7.97, 9.44), (-9.71, 4.67), (-14.78, 6.56), (-19.12, -5.26), (-6.93, -9.79), (-5.86, -6.89), (-4.33, -7.51), (-4.85, -8.9), (-0.78, -10.45), (0.09, -8.12)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000f5b1cc6c21af5ac0f49320127467414083c2a04c23af5ac06b7ccb4175674140b80375ca23af5ac0bfc8152873674140f94e273424af5ac042a7316b736741401135d1e723af5ac0008459b274674140b2e4e08824af5ac05911da1775674140f30181ce24af5ac0f4650eee7367414023e2410e25af5ac0dc51521674674140a502dd4d26af5ac08c7f44b86e674140abf35e6b25af5ac04b06802a6e674140ed9dd15625af5ac0569a94826e674140c40ab77c24af5ac0bc1d86fb6d6741409afe36d524af5ac00a1d2a7c6c67414065ac91b822af5ac0e704c82b6b67414083f6eae321af5ac0d978b0c56e6741402a94e06822af5ac0688fbc186f6741409bc2ef4b22af5ac0a3d57f8c6f6741406ce22e0c22af5ac0bbe93b646f674140a1269fc321af5ac01a901898706741407731282e22af5ac09d6e34db70674140f5b1cc6c21af5ac0f493201274674140",ANCHOR[0],ANCHOR[1])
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
    # South hip section + connector + north gable + addition (no giant pyramid)
    M(-6.5,6.5,-13,-0.5,0,3.9); HIP(-6.5,6.5,-13,-0.5,3.9,6.1,3.2,over=0.4)
    s.dormer(0,-11.6,'S',4.15,w=1.9,h=1.7,depth=2.0)
    s.dormer(0,-1.9,'N',4.15,w=1.9,h=1.7,depth=2.0)
    M(-5.4,2.4,-15.6,-13,0,2.9,mat='wall'); FLAT(-5.4,2.4,-15.6,-13,2.9,par=0.2)  # south sunroom in wall material
    M(6.5,9.1,-11,-3,0,2.9,mat='wall'); FLAT(6.5,9.1,-11,-3,2.9,par=0.2)  # east sunroom in wall material
    for t in (0.2,0.5,0.8): WIN(-1.5,-14,S(-5.4,-15.6,2.4,-15.6),t,1.45,0.45,2.65)  # sunroom glazing, dark panes
    for t in (0.25,0.55,0.85): WIN(7.6,-7,S(9.1,-11,9.1,-3),t,1.45,0.45,2.65)  # sunroom glazing, dark panes
    M(-3,3,-0.5,5,0,2.9); FLAT(-3,3,-0.5,5,2.9,par=0.25)  # connector demoted
    M(-6,6,5,11,0,3.6); GABLE(-6,6,5,11,3.6,5.6,axis='u')  # north section
    M(-5,7,11,15,0,3.0); HIP(-5,7,11,15,3.0,4.6,1.8,over=0.3)  # 1985 addition demoted
    for seg,c in ((S(-6.5,-13,6.5,-13),(0,-6.7)),(S(6,11,-6,11),(0,8)),(S(-5,15,7,15),(1,13))):
        for t in (0.22,0.5,0.78): WIN(c[0],c[1],seg,t,1.05,0.95,2.8)
    for seg,c in ((S(-6.5,-0.5,-6.5,-13),(0,-6.7)),(S(-6,11,-6,5),(0,8)),(S(6,5,6,11),(0,8))):
        for t in (0.3,0.7): WIN(c[0],c[1],seg,t,1.0,0.95,2.75)
    WIN(0,-6.7,S(-6.5,-13,6.5,-13),0.62,1.2,0.12,2.7,'door')
    s.chimney(3.5,8,5.0,6.5,0.6)

    # Stage 6 signature: dormer panes on faces, connector/north openings
    WIN(0,-6.7,S(-0.95,-11.6,0.95,-11.6),0.5,1.15,4.4,5.65)
    WIN(0,-6.7,S(0.95,-1.9,-0.95,-1.9),0.5,1.15,4.4,5.65)
    for t in (0.3,0.7): WIN(0,2.2,S(3,-0.5,3,5),t,1.0,0.9,2.5); WIN(0,8,S(-6,5,-6,11),t,1.0,0.95,2.75)
    WIN(0,8,S(-6,11,6,11),0.5,1.2,0.12,2.7,'door')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9/hip total 6.1m from photos.',photo_credit='NRHP nomination Photos PDF')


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
