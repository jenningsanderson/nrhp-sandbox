#!/usr/bin/env python3
"""Alert--Hatcher Building (95000460), Jct. of Second Ave. and Main St., SE corner, Hillsboro.
Evidence read/viewed: Long basically L-shaped one-story adobe (rough stucco) along south side Main St and east side Second Ave, side-gable metal roof on Main wing, flat metal roof on Second Ave wing, varied fenestration: double door flanked by 2/2 windows west end, then 3/1 pair, 2/2 pair, second door, 2/2 and 4/1 windows east, cement apron at base, rear portal to courtyard. Photos 1-3 viewed.
MATCH: REASSIGNED: point-in candidate (246.5m2) is contiguous eastern neighbor; chosen 525.5m2 L-shaped footprint dist1.2m score38.8 whose L matches documented Main/Second Ave plan exactly.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 46.07m at 44.4deg, v 31.01m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95000460"; NAME='Alert--Hatcher Building'; GERS="8bf2784c-e403-4837-aa98-bc63058f98ad"
ANG=44.4; EAVE=3.9; TOTAL=5.2; W=46.07; D=31.01; CU=-2.75; CV=5.26
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.80, 0.68, 0.52, 1]; ROOF=[0.55, 0.54, 0.50, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TRIM=[0.84, 0.78, 0.66, 1]; TEXTURE="stucco"
ANCHOR=(-107.56911435, 32.92003016)
FOOTPRINTS=[
 {'gersId': '8bf2784c-e403-4837-aa98-bc63058f98ad', 'version': 1, 'outline': [[-107.5689763, 32.9201383], [-107.5689904, 32.9201791], [-107.5689929, 32.9201877], [-107.5693271, 32.9201168], [-107.5693169, 32.9200706], [-107.5692708, 32.9198319], [-107.5691748, 32.9198502], [-107.5691824, 32.9198814], [-107.5692209, 32.9198771], [-107.5692311, 32.9199394], [-107.569194, 32.9199469], [-107.5692157, 32.9200448], [-107.5690044, 32.9200867], [-107.568998, 32.9200652], [-107.5689443, 32.9200738], [-107.568943, 32.9200835], [-107.5689609, 32.9201394], [-107.5689763, 32.9201383]]},
]
PTS_UV=[(17.58, -0.5), (19.8, 3.65), (20.29, 4.49), (-7.49, 20.76), (-10.39, 16.44), (-25.78, -5.42), (-17.96, -10.25), (-16.05, -7.29), (-18.95, -5.11), (-14.81, 0.47), (-11.76, -1.36), (-5.63, 7.79), (11.71, -2.73), (10.47, -4.85), (14.72, -7.68), (15.56, -7.0), (18.69, -1.42)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000be2c921b6ae45ac005268117c77540403befb5566ae45ac03a7bc26dc8754040ff4932616ae45ac03ad7e6b5c87540407fceeeda6fe45ac006402663c6754040d9a326b06fe45ac06c8198dfc47540405624cbee6ee45ac0a5283c0dbd75404045ed235c6de45ac00a1cbfa6bd7540405d5d047c6de45ac06f9978acbe754040c86c7f1d6ee45ac06f6b6688be7540406e9747486ee45ac0a3a60293c075404015c5abac6de45ac03ec7ecd1c0754040aaf7af076ee45ac06c6d2b07c4754040ed516e916ae45ac006fea666c5754040525f96766ae45ac007184cb2c4754040b86f5a9569e45ac0067470fac47540407192e68f69e45ac06b0bcf4bc5754040f98cfada69e45ac06a61bb20c7754040be2c921b6ae45ac005268117c7754040",ANCHOR[0],ANCHOR[1])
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
    # L split: side-gable Main St wing + flat Second Ave wing (no fan cap)
    M(-20,19,-8,-0.5,0,3.9); GABLE(-20,19,-8,-0.5,3.9,5.2,axis='u')
    M(-14,-6,-0.5,18,0,3.6); FLAT(-14,-6,-0.5,18,3.6,par=0.28)  # Second Ave wing, demoted
    # Documented Main St fenestration on south face, west to east
    WIN(0,-4,S(-20,-8,19,-8),0.08,1.7,0.12,2.85,'door')
    for t,w in ((0.16,1.05),(0.24,1.05),(0.36,1.2),(0.44,1.2),(0.56,1.05),(0.64,1.05),(0.82,1.05),(0.92,1.2)):
        WIN(0,-4,S(-20,-8,19,-8),t,w,0.95,2.85)
    WIN(0,-4,S(-20,-8,19,-8),0.72,1.25,0.12,2.85,'door')
    for t in (0.16,0.34,0.52,0.7,0.88): WIN(0,-4,S(19,-0.5,-6,-0.5),t,1.1,0.9,2.9)  # courtyard face rhythm
    for seg in (S(-14,18,-14,-0.5),S(-6,-0.5,-6,18)):
        for t in (0.2,0.45,0.7,0.9): WIN(-10,9,seg,t,1.0,0.95,2.85)
    WIN(-10,9,S(-14,18,-6,18),0.5,1.1,0.95,2.85)
    s.band(-20,19,-8,-0.5,0,0.7,mat='trim',off=0.05); s.band(-14,-6,-0.5,18,0,0.7,mat='trim',off=0.05)  # cement apron
    for u in (-4.8,-1.5,1.8): s.column(u,2.25,0,2.95,0.15,mat='accent')  # courtyard portal posts, enlarged
    s.box(-5.8,2.8,-0.5,2.65,2.95,3.16,mat='roof')  # courtyard portal roof, deepened

    # Stage 6 signature: courtyard portal beam/door, Main St door surrounds
    s.box(-5.8,2.8,2.3,2.62,2.62,2.95,mat='accent')
    WIN(0,-4,S(-6,-0.5,4,-0.5),0.5,1.35,0.12,2.85,'door')  # courtyard door under portal
    s.box(-5.8,2.8,-0.5,2.65,0,0.22,mat='trim')  # portal deck

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9/gable total 5.2m one-story from photos.',photo_credit='NRHP nomination Photos PDF')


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
