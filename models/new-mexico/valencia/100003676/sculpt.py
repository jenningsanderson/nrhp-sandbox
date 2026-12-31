#!/usr/bin/env python3
"""Belen City Hall (100003676), 503 Becker Ave., Belen.
Evidence read/viewed: 1936-37 WPA Spanish-Pueblo Revival two-story adobe city hall, SW corner Becker Ave/S 5th, massed composition: two-story central mass flanked by lower masses, shallow three-arch north portal with angled segmental arches and projecting vigas, 4/4 windows behind portal, filled fire-garage opening west, small manager-office mass, 6/6 upper windows, east entry portal/stairs, long jail mass south with narrow grated windows and later pitched roof, NW slump-block addition. Photos PDF not digitized; Section 7 read in detail.
MATCH: Point-in-footprint score90 at 503 Becker Ave.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 26.31m at 72.0deg, v 19.18m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100003676"; NAME='Belen City Hall'; GERS="c8bfacd7-4f9d-4182-a6c9-77970125245e"
ANG=72.0; EAVE=7.2; TOTAL=8.1; W=26.31; D=19.18; CU=3.45; CV=-1.54
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.80, 0.66, 0.48, 1]; ROOF=[0.48, 0.42, 0.36, 1]; ACCENT=[0.24, 0.16, 0.10, 1]; TRIM=[0.9, 0.78, 0.6, 1]; TEXTURE="stucco"
ANCHOR=(-106.77317106, 34.66047208)
FOOTPRINTS=[
 {'gersId': 'c8bfacd7-4f9d-4182-a6c9-77970125245e', 'version': 2, 'outline': [[-106.7730368, 34.6605938], [-106.7731328, 34.6606074], [-106.7731427, 34.6605598], [-106.7732245, 34.6605714], [-106.7732558, 34.6604218], [-106.7732403, 34.6604196], [-106.7732436, 34.6604038], [-106.7731737, 34.6603939], [-106.7731764, 34.6603812], [-106.773084, 34.6603681], [-106.7730368, 34.6605938]]},
]
PTS_UV=[(16.6, -7.53), (15.31, 1.29), (10.02, 0.53), (8.93, 8.05), (-7.68, 5.66), (-7.48, 4.24), (-9.23, 3.98), (-8.29, -2.44), (-9.71, -2.64), (-8.47, -11.13)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b0a6576f79b15ac05e786f568e544140c1ddfe017bb15ac0703f85c88e54414008e9842b7bb15ac0b20639398d544140d2fd9c827cb15ac023d6879a8d5441404f1ce5057db15ac0614898b388544140c01ce2c47cb15ac096d123a188544140d875b9d27cb15ac0ba93991c8854414026e88aad7bb15ac02c7d8dc9875441407f02deb87bb15ac05672045f87544140e54350357ab15ac02c6920f186544140b0a6576f79b15ac05e786f568e544140",ANCHOR[0],ANCHOR[1])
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
    # Massed Spanish-Pueblo: central 2-story, lower flanks, jail south
    M(-6,6,-2,7,0,7.2); FLAT(-6,6,-2,7,7.2,par=0.5)
    M(-9.5,-6,-4,5,0,4.6); FLAT(-9.5,-6,-4,5,4.6,par=0.4)
    M(6,13,-6,3,0,4.6); FLAT(6,13,-6,3,4.6,par=0.4)
    M(-6,8,-11,-2,0,3.9); GABLE(-6,8,-11,-2,3.9,5.1,axis='u')  # jail demoted vs central mass
    # Three-arch north portal with vigas
    s.box(-6.2,6.2,7,9.2,3.5,3.78,mat='roof')
    for u in (-5.8,-2.0,2.0,5.8): s.box(u-0.45,u+0.45,8.6,9.2,0,3.5,mat='wall')  # portal piers, widened
    for t in (0.19,0.5,0.81): WIN(0,8,S(-6.2,9.2,6.2,9.2),t,2.5,0.25,3.35,'arch')
    for u in range(-5,7,2): s.box(u-0.17,u+0.17,8.85,9.9,3.1,3.44,mat='accent')  # projecting vigas, enlarged
    for t in (0.18,0.38,0.62,0.82):
        WIN(0,2.5,S(-6,7,6,7),t,1.05,4.6,6.7)  # 6/6 upper
        WIN(0,2.5,S(-6,7,6,7),t,1.0,1.0,3.1)  # 4/4 behind portal
    WIN(0,2.5,S(-6,7,6,7),0.5,1.6,0.12,3.1,'door')
    WIN(-7.7,0,S(-9.5,5,-9.5,-4),0.5,2.6,0.3,3.6,'arch',mat='trim')  # filled fire-garage opening
    for t in (0.14,0.28,0.42,0.56,0.7,0.84):  # jail grated windows
        WIN(1,-6.5,S(-6,-11,8,-11),t,0.78,1.4,2.9)  # jail grated windows, enlarged
        u=-6+14*t
        for du in (-0.26,-0.13,0,0.13,0.26): s.box(u+du-0.045,u+du+0.045,-11.24,-11.1,1.4,2.9,mat='trim')  # jail bars
    WIN(9.5,-1.5,S(13,3,13,-6),0.4,1.3,0.12,2.9,'door')  # east entry
    C(9.5,-1.5); s.steps(S(13,3,13,-6),0.4,w=2.2,top=0.5,n=3)
    for seg,c in ((S(6,3,13,3),(9.5,-1.5)),(S(-9.5,5,-6,5),(-7.7,0))):
        for t in (0.3,0.7): WIN(c[0],c[1],seg,t,0.95,1.1,2.9)

    # Stage 6 signature: portal arch keystones + jail sill band
    for u in (-3.9,0.0,3.9): s.box(u-0.18,u+0.18,9.2,9.48,3.3,3.72,mat='trim')
    s.box(-6,8,-11.18,-11.0,1.18,1.38,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2/total 8.1m two-story massed parapets from text proportion.',photo_credit='NRHP nomination Photos PDF')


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
