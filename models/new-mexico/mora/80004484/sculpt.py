#!/usr/bin/env python3
"""Valdez, Narciso, House (80004484), NM 120, Ocate.
Evidence read/viewed: 1895-98 Queen Anne 1.5-story L-plan adobe house, scored plaster imitating masonry, gable roof (one gable truncated, other shingled, now corrugated metal), several chimneys, wood gable dormer, sunburst in all gables, 2/2 windows with plaster lintels/sills, entrance porch at wing intersection with turned posts + sunburst gable, wood sunroom with hip roof above porch. Photos 1-4 viewed.
MATCH: REASSIGNED: top candidate (32m2, 6.2x5.3m) rejected as shed/outbuilding; chosen 185.9m2 20.9x8.7m house-scale footprint dist15.3m opposite Strong's Store on NM120, score24.7. Provisional: L-plan not distinct, adjacent similar footprint SE may be part of complex.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 20.9m at 46.0deg, v 8.71m, front facade at -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004484"; NAME='Valdez, Narciso, House'; GERS="f9675eeb-f70d-4a8b-ab31-19185d8cdcc1"
ANG=46.0; EAVE=4.4; TOTAL=8.8; W=20.9; D=8.71; CU=0.0; CV=0.01
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.50, 0.50, 0.52, 1]; ACCENT=[0.12, 0.16, 0.14, 1]; TRIM=[0.92, 0.86, 0.72, 1]; TEXTURE="ashlar"
ANCHOR=(-105.048331, 36.17581943)
FOOTPRINTS=[
 {'gersId': 'f9675eeb-f70d-4a8b-ab31-19185d8cdcc1', 'version': 4, 'outline': [[-105.0484464, 36.1757785], [-105.0483763, 36.1757245], [-105.0482156, 36.1758603], [-105.0482857, 36.1759144], [-105.0484464, 36.1757785]]},
]
PTS_UV=[(-10.45, 4.32), (-10.38, -4.35), (10.45, -4.33), (10.38, 4.36)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f9e6edbe19435ac0836beee87f164240b299e89818435ac0904df2237e1642400d4ae2f615435ac016951e97821642405397e71c17435ac09f72f15c84164240f9e6edbe19435ac0836beee87f164240",ANCHOR[0],ANCHOR[1])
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
    # L-plan: main wing + front cross wing (notch at rear east)
    M(-10.4,3.0,-4.3,4.3,0,4.4); GABLE(-10.4,3.0,-4.3,4.3,4.4,7.0,axis='u')
    M(3.0,10.4,-4.3,1.5,0,4.4); GABLE(3.0,10.4,-4.3,1.5,4.4,7.2,axis='v')
    for t in (0.15,0.38,0.62,0.85):
        WIN(-3,0,S(-10.4,-4.3,3.0,-4.3),t,1.0,0.9,2.8); WIN(-3,0,S(3.0,4.3,-10.4,4.3),t,1.0,0.9,2.8)
    for t in (0.3,0.7): WIN(6.7,-1,S(3.0,-4.3,10.4,-4.3),t,1.0,0.9,2.8)
    WIN(6.7,-1,S(10.4,-4.3,10.4,1.5),0.5,1.0,0.9,2.8)
    WIN(6.7,-1,S(3.0,-4.3,10.4,-4.3),0.5,1.15,5.2,6.55,'disc',mat='trim')  # sunburst, front gable
    WIN(-3,0,S(-10.4,4.3,-10.4,-4.3),0.5,1.15,5.1,6.45,'disc',mat='trim')
    s.dormer(-5.5,-3.2,'S',4.55,w=1.5,h=1.6,depth=1.7)
    # Entrance porch at wing intersection + glazed sunroom above
    s.box(0.2,3.6,-6.2,-4.3,0,0.3,mat='trim')
    for u in (0.5,1.9,3.3): s.column(u,-5.9,0.3,2.95,0.10)
    s.box(0.1,3.7,-6.3,-4.2,2.95,3.15,mat='roof')
    M(-0.1,3.9,-6.3,-4.3,3.15,5.35,mat='wall')  # glazed sunroom, enlarged, not a black box
    for t in (0.22,0.5,0.78): WIN(1.9,-5.1,S(-0.1,-6.3,3.9,-6.3),t,0.95,3.4,5.1)  # sunroom glazing
    WIN(1.9,-5.1,S(-0.1,-4.3,-0.1,-6.3),0.5,0.95,3.4,5.1); WIN(1.9,-5.1,S(3.9,-6.3,3.9,-4.3),0.5,0.95,3.4,5.1)
    HIP(-0.3,4.1,-6.5,-4.1,5.35,6.2,0.95,over=0.15)  # sunroom hip roof
    WIN(1.9,0,S(-10.4,-4.3,3.0,-4.3),0.93,1.2,0.15,2.7,'door')
    s.chimney(-8.2,0,6.2,8.6,0.65); s.chimney(6.7,-1.4,6.4,8.8,0.65); s.chimney(-1.5,2.5,6.0,8.2,0.6)

    # Stage 6 signature: sunburst rays, dormer pane, plaster lintels/sills
    for du,dh in ((-0.85,0),(0.85,0),(0,0.85),(-0.6,0.6),(0.6,0.6)):
        s.box(6.7+du-0.08,6.7+du+0.08,-4.52,-4.34,5.88+dh-0.08,5.88+dh+0.08,mat='trim')
    WIN(-5.5,-2.0,S(-6.25,-3.2,-4.75,-3.2),0.5,0.95,4.8,5.95)  # dormer 2/2 pane on its face
    for u in (-8.9,-5.9,-2.9,0.1,5.2,8.2):
        s.box(u-0.68,u+0.68,-4.48,-4.32,2.82,3.02,mat='trim'); s.box(u-0.68,u+0.68,-4.48,-4.32,0.72,0.9,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/total 7.2m 1.5-story gable from photos.',photo_credit='NRHP nomination Photos PDF')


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
