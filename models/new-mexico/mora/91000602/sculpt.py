#!/usr/bin/env python3
"""Santa Clara Hotel (91000602), 111 Railroad Ave., Wagon Mound.
Evidence read/viewed: Two adjacent two-story flat-roofed adobe commercial buildings facing NW on Railroad Ave: lower wider brick-facade building (corner pilasters, segmental-arch lintels, two first-story bays, canopy on 4 metal posts, 3 long 2/2 upper windows + door) and taller narrower cast-concrete-block facade SW (recessed double door, display windows, 2 large upper casements, metal cornice with corner finials); both facades painted light brown. Photos 1-4 viewed.
MATCH: Nearest score33.8 dist6.2 on Railroad Ave (road evidence) chosen; overlapping duplicate footprints adjacent (164/257m2) are same complex from other sources. PROVISIONAL footprint is front strip only.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 22.87m at -33.0deg, v 6.76m, front facade at -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000602"; NAME='Santa Clara Hotel'; GERS="3e89b8e5-7221-478e-92af-8a3ab0c9afe3"
ANG=-33.0; EAVE=7.0; TOTAL=9.0; W=22.87; D=6.76; CU=-0.0; CV=0.0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.66, 0.48, 0.36, 1]; ROOF=[0.40, 0.38, 0.36, 1]; ACCENT=[0.10, 0.13, 0.16, 1]; TRIM=[0.8, 0.66, 0.5, 1]; TEXTURE="brick"
ANCHOR=(-104.70685108, 36.00838275)
FOOTPRINTS=[
 {'gersId': '3e89b8e5-7221-478e-92af-8a3ab0c9afe3', 'version': 1, 'outline': [[-104.7067242, 36.008352], [-104.7069368, 36.0084645], [-104.706978, 36.0084135], [-104.7067653, 36.008301], [-104.7067242, 36.008352]]},
]
PTS_UV=[(11.43, 3.37), (-11.39, 3.38), (-11.44, -3.37), (11.4, -3.38)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ac9223f83a2d5ac0986da7ad11014240b015d9733e2d5ac0a8565f5d15014240753fa7203f2d5ac026ac8db113014240a65c86a43b2d5ac016c3d50110014240ac9223f83a2d5ac0986da7ad11014240",ANCHOR[0],ANCHOR[1])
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
    # Two blocks: lower wider brick west + taller cast-concrete east (trim)
    M(-11.4,3.5,-3.4,3.4,0,6.8); FLAT(-11.4,3.5,-3.4,3.4,6.8,par=0.4)
    M(3.5,11.4,-3.4,3.4,0,7.9,mat='trim'); FLAT(3.5,11.4,-3.4,3.4,7.9,par=0.35)
    for u in (-11.2,-6.2,-1.2,3.3):
        s.box(u-0.36,u+0.36,-3.7,-3.36,0,6.8,mat='trim'); s.box(u-0.46,u+0.46,-3.74,-3.34,6.25,6.8,mat='trim')  # pilasters + caps
    for t in (0.2,0.45,0.7):
        WIN(-4,0,S(-11.4,-3.4,3.5,-3.4),t,1.1,4.3,6.4)  # 3 long upper 2/2
        u=-11.4+14.9*t; s.box(u-0.85,u+0.85,-3.66,-3.38,6.42,6.78,mat='trim')  # segmental-arch lintels, enlarged
    WIN(-4,0,S(-11.4,-3.4,3.5,-3.4),0.9,1.1,3.9,6.2,'door')  # upper door
    for t in (0.25,0.62): WIN(-4,0,S(-11.4,-3.4,3.5,-3.4),t,2.4,0.6,3.1)  # display bays
    WIN(-4,0,S(-11.4,-3.4,3.5,-3.4),0.45,1.5,0.12,3.0,'door')
    s.box(-11.2,3.3,-5.3,-3.4,3.32,3.56,mat='roof')  # canopy
    for u in (-10.8,-6.0,-1.2,3.0): s.column(u,-5.05,0,3.32,0.11,mat='accent')  # canopy posts
    for t in (0.3,0.7): WIN(7.4,0,S(3.5,-3.4,11.4,-3.4),t,1.5,4.6,6.9)  # large casements
    WIN(7.4,0,S(3.5,-3.4,11.4,-3.4),0.5,1.9,0.12,3.1,'door')
    for t in (0.15,0.85): WIN(7.4,0,S(3.5,-3.4,11.4,-3.4),t,1.6,0.6,3.0)
    s.band(3.5,11.4,-3.4,3.4,7.38,7.92,mat='accent',off=0.1)  # metal cornice, strengthened
    for u in (3.7,11.2): s.cone(u,-3.2,0.3,8.25,9.25,mat='accent',seg=8)  # corner finials, enlarged
    for seg in (S(3.5,3.4,-11.4,3.4),S(11.4,3.4,3.5,3.4)):
        for t in (0.25,0.5,0.75): WIN(0,0,seg,t,1.0,4.3,6.3); WIN(0,0,seg,t,1.0,0.9,2.9)

    # Stage 6 signature: cast-block coursing east, brick band west, bulkheads
    for h in (1.6,3.2,4.8,6.4): s.box(3.5,11.4,-3.52,-3.4,h,h+0.09,mat='accent')
    s.box(-11.4,3.5,-3.56,-3.4,3.62,3.92,mat='trim')  # storey band
    for u in (-7.7,-2.2): s.box(u-1.25,u+1.25,-3.58,-3.4,0,0.55,mat='accent')
    for u in (4.7,10.2): s.box(u-0.85,u+0.85,-3.58,-3.4,0,0.55,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/taller block 7.9m two-story from photos.',photo_credit='NRHP nomination Photos PDF')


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
