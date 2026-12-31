#!/usr/bin/env python3
"""Carrizozo Woman's Club (03000995), 908 Eleventh St., Carrizozo.
Evidence read/viewed: 1939 one-story Pueblo Revival, flat roof, curvilinear stepped parapet with 1939/Zia medallion, beige stucco over adobe, exposed vigas front and spoke-like around circular Round Room at SW corner, 40x8ft portal with round posts/corbels center front, carved double doors flanked by grouped 6/6 windows, stone patio/kiva fireplace and buttressed stone chimney at rear. Photos 1-2 viewed.
MATCH: Named candidate 'Historic Carrizozo Women's Club' score37 dist22.8 chosen over nearer (19.2m) unnamed house; footprint's round SW lobe matches documented Round Room, confirming identity.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 28.66m at 13.9deg, v 19.45m, front facade at -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000995"; NAME="Carrizozo Woman's Club"; GERS="0655b5b0-1a8c-408a-8059-fbba1907ce18"
ANG=13.9; EAVE=4.2; TOTAL=6.25; W=28.66; D=19.45; CU=2.89; CV=1.54
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.85, 0.74, 0.56, 1]; ROOF=[0.55, 0.47, 0.38, 1]; ACCENT=[0.24, 0.16, 0.10, 1]; TRIM=[0.92, 0.84, 0.68, 1]; TEXTURE="stucco"
ANCHOR=(-105.87881042, 33.64272387)
FOOTPRINTS=[
 {'gersId': '0655b5b0-1a8c-408a-8059-fbba1907ce18', 'version': 2, 'outline': [[-105.8786399, 33.642698], [-105.878638, 33.6427883], [-105.8786931, 33.6427892], [-105.8786935, 33.6427707], [-105.8788034, 33.6427724], [-105.8788025, 33.6428148], [-105.8788731, 33.6428159], [-105.8788746, 33.6427472], [-105.8788989, 33.6427422], [-105.8789181, 33.6427271], [-105.8789277, 33.6427113], [-105.8789269, 33.6426877], [-105.8789134, 33.6426686], [-105.878891, 33.6426572], [-105.878862, 33.6426549], [-105.8788402, 33.6426618], [-105.8788239, 33.6426748], [-105.8786892, 33.6426728], [-105.8786886, 33.6426987], [-105.8786399, 33.642698]]},
]
PTS_UV=[(14.65, -6.58), (17.22, 3.07), (12.29, 4.39), (11.76, 2.42), (1.92, 5.05), (3.13, 9.58), (-3.19, 11.27), (-5.15, 3.93), (-7.47, 3.94), (-9.6, 2.75), (-10.88, 1.26), (-11.44, -1.29), (-10.73, -3.64), (-9.02, -5.36), (-6.47, -6.25), (-4.33, -6.0), (-2.52, -4.96), (9.55, -8.18), (10.29, -5.42)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000140000007cddd8a23b785ac0319a95ed43d2404076c1e09a3b785ac02f6013e346d2404023eefb813c785ac06b1ca0ea46d240404c6da9833c785ac0dca96f4f46d2404045a79d503e785ac0be62b25d46d240402849d74c3e785ac040b15fc147d240406375f5743f785ac0a6ec99ca47d240403f12407b3f785ac03ccc4d8a45d2404062ff2be13f785ac02a615c6045d2404033d7b33140785ac06060b1e144d240401bc3f75940785ac08422275d44d24040c7c49c5640785ac04f852e9743d240400941fd1d40785ac04395f5f642d24040eb6f09c03f785ac0fc44549742d240409eec66463f785ac09c0e098442d240403f5af7ea3e785ac0bab1eabd42d240405d5c99a63e785ac04ffbf72a43d240404c56a0713c785ac0ae03311a43d240408e171c6f3c785ac042d774f343d240407cddd8a23b785ac0319a95ed43d24040",ANCHOR[0],ANCHOR[1])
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
    # Flat Pueblo Revival main + circular Round Room SW (no fan roof)
    M(-6,14,-6,5,0,4.2); FLAT(-6,14,-6,5,4.2,par=0.55)
    s.cyl(-8.2,-1.5,3.4,0,4.2,mat='wall',seg=18); s.cyl(-8.2,-1.5,3.55,4.2,4.42,mat='roof',seg=18)
    for i in range(10):  # spoke vigas around Round Room
        a=math.pi*(0.65+0.09*i); u=-8.2+3.55*math.cos(a); v=-1.5+3.55*math.sin(a)
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,3.66,3.98,mat='accent')
    for a in (3.55,3.95,4.35):  # grouped Round Room windows (tangent segments)
        u=-8.2+3.42*math.cos(a); v=-1.5+3.42*math.sin(a)
        WIN(-8.2,-1.5,S(u-0.55*math.sin(a),v+0.55*math.cos(a),u+0.55*math.sin(a),v-0.55*math.cos(a)),0.5,1.0,1.05,2.7)
    # Stepped parapet + Zia medallion, front -v
    M(-2,10,-6.25,-5.9,4.75,5.35); M(1,7,-6.25,-5.9,5.35,5.85); M(3,5,-6.25,-5.9,5.85,6.25)
    WIN(4,0,S(-2,-6.28,10,-6.28),0.5,1.7,4.75,6.15,'disc')  # Zia medallion, enlarged
    for u in range(-4,14,2): s.box(u-0.16,u+0.16,-6.85,-5.95,3.66,3.98,mat='accent')  # front vigas, enlarged
    # 40ft portal, round posts + corbels
    s.box(-2.2,10.2,-8.6,-6,0,0.25,mat='trim'); s.box(-2.4,10.4,-8.8,-5.9,3.15,3.38,mat='roof')
    for u in (-1.6,1.4,4.4,7.4,9.8):
        s.column(u,-8.3,0.25,3.15,0.21,mat='accent'); s.box(u-0.42,u+0.42,-8.62,-8.0,2.72,3.15,mat='accent')
    WIN(4,0,S(-6,-6,14,-6),0.5,1.9,0.12,2.8,'door')  # carved double doors
    for t in (0.21,0.3,0.39,0.61,0.7,0.79): WIN(4,0,S(-6,-6,14,-6),t,0.95,1.0,2.7)  # grouped 6/6
    for seg in (S(14,5,-6,5),S(14,-6,14,5)):
        for t in (0.25,0.5,0.75): WIN(4,0,seg,t,0.95,1.05,2.65)
    s.box(10.5,12.1,3.2,4.8,0,5.9,mat='roof')  # buttressed stone chimney
    s.box(-4,8,5,8,0,0.22,mat='trim')  # stone patio

    # Stage 6 signature: Zia rays around the medallion (front parapet, -v)
    for du in (-1.45,-1.15,1.15,1.45): s.box(4+du-0.09,4+du+0.09,-6.52,-6.3,5.32,5.58,mat='accent')
    for dh in (-1.0,1.0): s.box(3.87,4.13,-6.52,-6.3,5.45+dh-0.28,5.45+dh+0.28,mat='accent')
    s.box(-2.4,10.4,-8.85,-8.55,3.38,3.6,mat='accent')  # portal beam, demotes merged patio

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2/total 5.0m parapet from one-story form + photo proportion; Overture height 4.15m consistent.',photo_credit='NRHP nomination Photos PDF')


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
