#!/usr/bin/env python3
"""Harvey, Belen, House (83004180), 104 N. 1st St., Belen.
Evidence read/viewed: 1901/1910 Mission Revival Harvey House: two-story T-plan brick under beige pebble-dash stucco, pitched cross-gable roof with heavy brackets/purlins covered flat red clay tile, flat-roofed wrap-around horseshoe-arch portal with stepped parapet (porch for upper bedrooms), single/paired/tripled casement transoms trackside, 6/1 upper windows concrete lug sills, cast canales, broad banded chimney with Sullivanesque trim, one-story step-parapeted additions N/S/W. Photos 1-4 viewed.
MATCH: Score106.2 point-in + name 'Harvey House Museum', 104 N 1st St.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 43.1m at 27.4deg, v 36.18m, front facade at +u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004180"; NAME='Harvey, Belen, House'; GERS="5b2dc6ec-d85d-4559-b4ea-269b2d8e1d09"
ANG=27.4; EAVE=7.4; TOTAL=10.6; W=43.1; D=36.18; CU=-3.05; CV=-0.6
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.84, 0.76, 0.62, 1]; ROOF=[0.58, 0.34, 0.26, 1]; ACCENT=[0.20, 0.16, 0.12, 1]; TRIM=[0.92, 0.86, 0.72, 1]; TEXTURE="stucco"
ANCHOR=(-106.76772588, 34.66000432)
FOOTPRINTS=[
 {'gersId': '5b2dc6ec-d85d-4559-b4ea-269b2d8e1d09', 'version': 2, 'outline': [[-106.7679561, 34.6600837], [-106.7679885, 34.6599405], [-106.76782, 34.6599147], [-106.7678277, 34.6598803], [-106.7676386, 34.6598514], [-106.7676201, 34.6599333], [-106.7676019, 34.6599305], [-106.7675716, 34.6600646], [-106.767611, 34.6600706], [-106.7675921, 34.6601542], [-106.7677277, 34.660175], [-106.7677553, 34.660053], [-106.7679561, 34.6600837]]},
]
PTS_UV=[(-14.68, 17.49), (-24.6, 4.8), (-12.21, -4.83), (-14.59, -7.88), (-0.68, -18.69), (4.99, -11.43), (6.32, -12.47), (15.61, -0.58), (12.71, 1.66), (18.5, 9.07), (8.53, 16.83), (0.08, 6.02)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000e190573126b15ac0b40f689f7d54414010cd3cb926b15ac0276728ee78544140be4d7ff623b15ac02853bb1578544140a01dcb1624b15ac028e329f5765441406c89a6fd20b15ac0239cbb027654414025500eb020b15ac04b85c2b1785441403d36b86320b15ac00491459a78544140a8d5a1e41fb15ac0a81f2fff7c5441403143e38920b15ac08a0684317d544140c08a9d3a20b15ac095a8cdee7f544140eeee5c7322b15ac08351499d805441402a3520e722b15ac03750e09d7c544140e190573126b15ac0b40f689f7d544140",ANCHOR[0],ANCHOR[1])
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
    # T-plan two-story, red tile cross gables, horseshoe-arch wrap portal
    M(-6,14,-10,10,0,7.4); GABLE(-6,14,-10,10,7.4,9.2,axis='v',over=0.4)  # tile roof lowered
    GABLE(-6,14,-4,4,7.4,8.7,axis='u',over=0.38)
    M(-16,-6,-5,5,0,6.5); GABLE(-16,-6,-5,5,6.5,8.0,axis='u',over=0.38)
    M(-6,10,-14,-10,0,3.0,mat='trim'); FLAT(-6,10,-14,-10,3.0,par=0.35)  # additions demoted
    M(-6,10,10,14,0,3.0,mat='trim'); FLAT(-6,10,10,14,3.0,par=0.35)  # additions demoted
    # Wrap portal east (+u) + sides: piers, horseshoe arches, flat roof, stepped parapet
    s.box(14,17.2,-12,12,3.8,4.05,mat='trim'); s.box(14,17.2,-12,12,0,0.3,mat='trim')
    for v in range(-12,13,4): s.box(16.62,17.2,v-0.45,v+0.45,0,3.8,mat='wall')  # portal piers, widened
    for t in (0.1,0.27,0.43,0.57,0.73,0.9): WIN(4,0,S(17.2,-12,17.2,12),t,2.3,0.3,3.65,'arch')
    M(16.75,17.3,-4.5,4.5,4.05,4.95); M(16.75,17.3,-2.3,2.3,4.95,5.6)  # stepped portal parapet, raised
    for t in (0.16,0.32,0.5,0.68,0.84):
        WIN(4,0,S(14,-10,14,10),t,1.15,4.7,6.9)  # 6/1 upper
        WIN(4,0,S(14,-10,14,10),t,1.3,1.0,3.3)  # casements behind portal
    WIN(4,0,S(14,-10,14,10),0.5,1.8,0.15,3.3,'door')
    for seg in (S(-6,10,14,10),S(14,-10,-6,-10)):
        for t in (0.2,0.45,0.7,0.9): WIN(4,0,seg,t,1.05,4.7,6.9); WIN(4,0,seg,t,1.05,1.0,3.2)
    for u in range(-4,14,4):  # cast canales
        s.box(u-0.18,u+0.18,9.85,11.25,7.0,7.34,mat='accent'); s.box(u-0.18,u+0.18,-11.25,-9.85,7.0,7.34,mat='accent')  # cast canales, enlarged
    s.box(-2.2,-0.6,5.5,7.1,6.5,10.6,mat='wall')  # broad banded chimney
    for h in (8.2,9.3,10.25): s.band(-2.2,-0.6,5.5,7.1,h,h+0.28,mat='trim',off=0.09)
    s.brackets(S(-6,10.45,14,10.45),7.4,n=14); s.brackets(S(14,-10.45,-6,-10.45),7.4,n=14)

    # Stage 6 signature: portal arch keystones + addition parapet steps
    for v in (-9.6,-5.8,-2.0,1.7,5.5,9.2): s.box(17.2,17.5,v-0.18,v+0.18,3.55,3.98,mat='trim')
    M(-2,6,-14,-13.5,3.35,3.85,mat='trim'); M(-2,6,13.5,14,3.35,3.85,mat='trim')  # addition parapet steps

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4/total 9.6m cross-gable from photos; Overture height 6.1m is portal/addition average.',photo_credit='NRHP nomination Photos PDF')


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
