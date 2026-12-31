#!/usr/bin/env python3
"""Miller, George Tambling and Ninette Stocker, House (95000465), Elenora St. S side, W of Union Church, Hillsboro.
Evidence read/viewed: 1894 one-story Late Victorian Vernacular black slag-block house, T-plan front + intersecting cross-gable metal roof, fish-scale shingle gable ends, decorative front window arrangement (large fixed pane, flanking casements, three fixed above, leaded beveled glass), 2/2 windows, east-facing entrance off open porch wrapping east side with chamfered posts/brackets, flat shingle porch roof, iron railing/steps, adobe kitchen + frame shed addition rear. Photos 1-2 viewed.
MATCH: Point-in-footprint score90 on Elenora St south side west of Union Church.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 16.49m at -72.4deg, v 14.62m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95000465"; NAME='Miller, George Tambling and Ninette Stocker, House'; GERS="caa3f630-06b6-44c6-aee3-d4c512c35f83"
ANG=-72.4; EAVE=3.6; TOTAL=6.5; W=16.49; D=14.62; CU=1.26; CV=-0.95
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.16, 0.15, 0.14, 1]; ROOF=[0.55, 0.56, 0.57, 1]; ACCENT=[0.10, 0.16, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-107.56864097, 32.91940578)
FOOTPRINTS=[
 {'gersId': 'caa3f630-06b6-44c6-aee3-d4c512c35f83', 'version': 4, 'outline': [[-107.5686341, 32.9194316], [-107.5686408, 32.9194621], [-107.568729, 32.9194485], [-107.5686999, 32.9193156], [-107.5685598, 32.9193373], [-107.5685822, 32.9194396], [-107.5686341, 32.9194316]]},
]
PTS_UV=[(-2.53, 1.47), (-5.93, 1.89), (-6.98, -6.42), (7.84, -8.26), (9.51, 4.95), (-1.91, 6.36)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000fcb8478064e45ac0597446efaf754040f6ca619c64e45ac0abb420efb07540405bd2510e66e45ac09aed0a7db075404043ef439465e45ac0ef593222ac75404080b4a44863e45ac019bf3ad8ac7540409d8598a663e45ac0db526232b0754040fcb8478064e45ac0597446efaf754040",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
SN=((U0,V1),(U1,V1)); SS=((U1,V0),(U0,V0)); SE=((U1,V0),(U1,V1)); SW=((U0,V1),(U0,V0))
F=SN; Bk=SS; Lf=SW; Rt=SE
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix (judge largest discrepancy; see README): split masses,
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
        # Offset panes clear of panelized walls so painter-sorted renders
        # keep openings regular (no half-covered X windows).
        C(cu,cv); a,b=T(*seg[0]),T(*seg[1])
        if kind=='disc':
            s.B.disc(a,b,t,w,(h0+h1)/2,mat,off=0.22,ring=True); return
        if kind=='arch': s.B.arch(a,b,t,w,h0,h1,mat,keystone=True)
        elif kind=='door': s.B.door(a,b,t,w,h0,h1,double=(w>1.3))
        else:
            s.B.poly(a,b,t,w+0.2,[(-.5,h0-.07),(.5,h0-.07),(.5,h1+.07),(-.5,h1+.07)],'trim',0.16)
        s.B.poly(a,b,t,w*0.92,[(-.5,h0+0.04),(.5,h0+0.04),(.5,h1-0.04),(-.5,h1-0.04)],mat,0.22)
        L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        for dt in (-w/6,w/6):
            s.B.poly(a,b,t+dt/L,0.07,[(-.5,h0+0.04),(.5,h0+0.04),(.5,h1-0.04),(-.5,h1-0.04)],'trim',0.26)
        s.B.poly(a,b,t,w*0.92,[(-.5,(h0+h1)/2-0.035),(.5,(h0+h1)/2-0.035),(.5,(h0+h1)/2+0.035),(-.5,(h0+h1)/2+0.035)],'trim',0.26)
    # T-plan black slag block, cross gables, fish-scale (trim) gable ends
    M(-6,8,0,6,0,3.6); GABLE(-6,8,0,6,3.6,5.6,axis='u',gmat='trim')
    M(-1,6,-8,0,0,3.6); GABLE(-1,6,-8,0,3.6,5.4,axis='v',gmat='trim')
    M(-2,3,0,6.4,0,3.6); GABLE(-2,3,0,6.4,3.6,5.9,axis='v',gmat='trim')  # front gable
    for h in (0.9,1.8,2.7): s.band(-6,8,0,6,h,h+0.09,mat='trim',off=0.03)  # slag coursing
    # Decorative leaded front window: large pane + casements + three above
    WIN(0.5,3,S(-2,6.4,3,6.4),0.5,1.7,1.0,2.9)
    for t in (0.14,0.86): WIN(0.5,3,S(-2,6.4,3,6.4),t,0.65,1.15,2.75)
    for t in (0.28,0.5,0.72): WIN(0.5,3,S(-2,6.4,3,6.4),t,0.6,3.05,3.5)
    for seg in (S(-6,6,-2,6),S(3,6,8,6)):
        WIN(1,3,seg,0.5,1.05,0.95,2.8)
    for seg,c in ((S(-6,6,-6,0),(1,3)),(S(6,-8,-1,-8),(2.5,-4)),(S(-1,0,-1,-8),(2.5,-4))):
        for t in (0.3,0.7): WIN(c[0],c[1],seg,t,1.0,0.95,2.75)
    # Wrap porch east side
    s.box(8,10.2,-6,6.4,0,0.45,mat='trim'); s.box(7.9,10.4,-6.2,6.6,3.0,3.22,mat='roof')
    for v in (-5.5,-2,1.5,5.8): s.column(9.9,v,0.45,3.0,0.11)
    s.rail(((9.9,-5.8),(9.9,6.2)),0.45,1.35,n=15)
    WIN(1,0,S(8,6,8,-6),0.35,1.1,0.45,2.65,'door')
    s.chimney(-4,3,5.0,6.5,0.6)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/total 5.8m from photos.',photo_credit='NRHP nomination Photos PDF')


def main():
    import json
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
