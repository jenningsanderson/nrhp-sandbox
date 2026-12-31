#!/usr/bin/env python3
"""Post Falls Community United Presbyterian Church (84003851), 4th and William Sts., Post Falls, Idaho.
Evidence (Section 7 read, Photos viewed): two joined frame churches white shiplap wood shingle roofs: former Methodist 50x32 sanctuary +14x28 Sunday school, Gothic windows, gable pierced aprons/eaves brackets, bell tower ground level nave/transept intersection lofty octagonal spire cross, round windows, louvered bell openings, south/east 8x12 Gothic windows, west four 3x8; former Presbyterian 30x52 gabled sanctuary, shiplap, shingled gable ends, double doors, two brick chimneys north. Photo southeast.
MATCH: point-in Jacklin Arts & Cultural Center outline 400m2, joined buildings both in footprint
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003851"; NAME='Post Falls Community United Presbyterian Church'; GERS="fd66c287-d05f-4cec-9669-84946e228dba"
ANG=0; EAVE=5.6; TOTAL=18.6
WALL=[1, 1, 1, 1]; ROOF=[0.36, 0.33, 0.30, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"  # stage6: white baseColorFactor over light clapboard texture
CENTER=(0, 0)
ANCHOR=(-116.945289880,47.711300750)
FOOTPRINTS=[
 {'gersId': 'fd66c287-d05f-4cec-9669-84946e228dba', 'version': 2, 'outline': [[-116.9451733, 47.7114039], [-116.9454386, 47.7114046], [-116.9454392, 47.7113139], [-116.9453945, 47.7113137], [-116.9453953, 47.7111806], [-116.9452105, 47.7111801], [-116.9452099, 47.7112936], [-116.9452319, 47.7112937], [-116.9452318, 47.7113118], [-116.9451738, 47.7113116], [-116.9451733, 47.7114039]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P, Builder, install_panelization
PTS=footprint_from_wkb("0103000000010000000b0000005a2327b87d3c5dc0995f72480fdb474011d8e610823c5dc0ab9c514e0fdb4740cf166b13823c5dc059d878550cdb47405fd4ee57813c5dc02f59cb530cdb4740b2d2495b813c5dc05b4645f707db47407e552e547e3c5dc0738813f307db4740bf16aa517e3c5dc053ed2eab0bdb4740b368f0ad7e3c5dc0e8ac05ac0bdb4740e90885ad7e3c5dc02321db430cdb47404f0240ba7d3c5dc0faa12d420cdb47405a2327b87d3c5dc0995f72480fdb4740",-116.945289880,47.711300750)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.0])  # panelized walls: painter-sort + bay rhythm
def pediment(s,u0,u1,v,h0,h1,mat='wall'):
    s.B.g.triangle(mat,P(s.T(u0,v),h0),P(s.T(u1,v),h0),P(s.T((u0+u1)/2,v),h1))
def pediment_u(s,u,v0,v1,h0,h1,mat='wall'):
    s.B.g.triangle(mat,P(s.T(u,v0),h0),P(s.T(u,v1),h0),P(s.T(u,(v0+v1)/2),h1))
def cross_(s,u,v,h,scale=1.0):
    s.box(u-0.09*scale,u+0.09*scale,v-0.09*scale,v+0.09*scale,h,h+1.5*scale,mat='trim')
    s.box(u-0.5*scale,u+0.5*scale,v-0.09*scale,v+0.09*scale,h+0.95*scale,h+1.13*scale,mat='trim')
def arch_roof(s,u0,u1,v0,v1,eave,ridge):
    prof=[(-1,0),(-0.84,0.42),(-0.58,0.76),(-0.28,0.95),(0,1),(0.28,0.95),(0.58,0.76),(0.84,0.42),(1,0)]
    um=(u0+u1)/2; hu=(u1-u0)/2
    pts=[(um+f*hu,eave+(ridge-eave)*h) for f,h in prof]
    for i in range(len(pts)-1):
        (a,ha),(b,hb)=pts[i],pts[i+1]
        s.B.g.quad('roof',P(s.T(a,v0),ha),P(s.T(b,v0),hb),P(s.T(b,v1),hb),P(s.T(a,v1),ha))
    for v in (v0,v1):
        for i in range(len(pts)-1):
            (a,ha),(b,hb)=pts[i],pts[i+1]
            s.B.g.triangle('wall',P(s.T(um,v),eave),P(s.T(a,v),ha),P(s.T(b,v),hb))
def stepped_gable(s,u0,u1,v,h0,h1,steps=5):
    for i in range(steps):
        f=i/steps; inset=(u1-u0)*0.5*f
        s.box(u0+inset,u1-inset,v-0.35,v+0.05,h0+(h1-h0)*f,h0+(h1-h0)*(i+1)/steps,mat='wall')
def stepped_gable_u(s,u,v0,v1,h0,h1,steps=4):
    for i in range(steps):
        f=i/steps; inset=(v1-v0)*0.5*f
        s.box(u-0.05,u+0.35,v0+inset,v1-inset,h0+(h1-h0)*f,h0+(h1-h0)*(i+1)/steps,mat='wall')
def hip_panel(s,u0,u1,v0,v1,eave,ridge,inset,over=0.3,mat='roof'):
    # panelized hip (segmented slopes + fan ends) for painter-sort renderers
    u0,u1,v0,v1=u0-over,u1+over,v0-over,v1+over; n=8
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset
        for i in range(n):
            x0,x1=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
            rx0,rx1=a+(b-a)*i/n,a+(b-a)*(i+1)/n
            s.B.roof_quad(mat,(s.T(x0,v0),eave),(s.T(x1,v0),eave),(s.T(rx1,vm),ridge),(s.T(rx0,vm),ridge))
            s.B.roof_quad(mat,(s.T(x1,v1),eave),(s.T(x0,v1),eave),(s.T(rx0,vm),ridge),(s.T(rx1,vm),ridge))
            for (uu,rr) in ((u1,b),(u0,a)):
                y0,y1=v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n
                s.B.g.triangle(mat,P(s.T(uu,y0),eave),P(s.T(uu,y1),eave),P(s.T(rr,vm),ridge))
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset
        for i in range(n):
            y0,y1=v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n
            ry0,ry1=a+(b-a)*i/n,a+(b-a)*(i+1)/n
            s.B.roof_quad(mat,(s.T(u1,y0),eave),(s.T(u1,y1),eave),(s.T(um,ry1),ridge),(s.T(um,ry0),ridge))
            s.B.roof_quad(mat,(s.T(u0,y1),eave),(s.T(u0,y0),eave),(s.T(um,ry0),ridge),(s.T(um,ry1),ridge))
            for (vv,rr) in ((v1,b),(v0,a)):
                x0,x1=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
                s.B.g.triangle(mat,P(s.T(x0,vv),eave),P(s.T(x1,vv),eave),P(s.T(um,rr),ridge))
def gable_panel(s,u0,u1,v0,v1,eave,ridge,axis,over=0.3):
    n=8
    if axis=='u':
        vm=(v0+v1)/2
        for i in range(n):
            x0,x1=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(x0-over,v0-over),eave),(s.T(x1+over if i==n-1 else x1,v0-over),eave),(s.T(x1,vm),ridge),(s.T(x0,vm),ridge))
            s.B.roof_quad('roof',(s.T(x1,v1+over),eave),(s.T(x0,v1+over),eave),(s.T(x0,vm),ridge),(s.T(x1,vm),ridge))
        for uu in (u0,u1):
            for i in range(n):
                y0,y1=v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n
                s.B.g.triangle('wall',P(s.T(uu,y0),eave),P(s.T(uu,y1),eave),P(s.T(uu,vm),ridge))
    else:
        um=(u0+u1)/2
        for i in range(n):
            y0,y1=v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(u1+over,y0),eave),(s.T(u1+over,y1),eave),(s.T(um,y1),ridge),(s.T(um,y0),ridge))
            s.B.roof_quad('roof',(s.T(u0-over,y1),eave),(s.T(u0-over,y0),eave),(s.T(um,y0),ridge),(s.T(um,y1),ridge))
        for vv in (v0,v1):
            for i in range(n):
                x0,x1=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
                s.B.g.triangle('wall',P(s.T(x0,vv),eave),P(s.T(x1,vv),eave),P(s.T(um,vv),ridge))
def new_sculptor():
    s=UVSculptor(PTS,T,_th)
    _CU,_CV=CENTER
    def _plain(seg,t,w,h0,h1,kind='rect',bars=0):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.07,.24,.15),('accent',.11,.24,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            if bars>=1 and kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.14-.11,cv+nv*.14+.11,hm-.045,hm+.045,mat='trim')
                else: s.box(cu+nu*.14-.11,cu+nu*.14+.11,cv-w/2,cv+w/2,hm-.045,hm+.045,mat='trim')
            if bars>=2 and kind!='disc':
                for f in (-1/6,1/6):
                    if horiz: s.box(cu+w*f-.045,cu+w*f+.045,cv+nv*.14-.11,cv+nv*.14+.11,h0,h1,mat='trim')
                    else: s.box(cu+nu*.14-.11,cu+nu*.14+.11,cv+w*f-.045,cv+w*f+.045,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.07,.15),('accent',.12,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    return s
def build_massing(s):
    s.walls(-8.0,3.0,-13.0,1.0,0,EAVE); gable_panel(s,-8.0,3.0,-13.0,1.0,EAVE,9.4,axis='v')
    s.walls(-11.0,8.5,0.0,11.0,0,EAVE); gable_panel(s,-11.0,8.5,0.0,11.0,EAVE,9.2,axis='u')
    s.walls(3.0,7.0,-4.0,1.0,0,9.9); s.box(2.8,7.2,-4.2,1.2,9.9,10.25,mat='trim')
    s.cyl(5.0,-1.5,1.68,9.9,10.35,mat='wall',seg=8)  # octagonal transition
    s.cone(5.0,-1.5,1.5,10.2,17.4,mat='wall',seg=8)  # stage6: lofty WHITE slender octagonal spire, nearly as tall as church (documented)
    s.walls(3.0,8.5,-8.0,-4.0,0,3.0,mat='wall'); hip_panel(s,3.0,8.5,-8.0,-4.0,3.0,4.2,1.8)

def build_openings(s):
    s.win(((-8.0,-13.0),(3.0,-13.0)),0.5,2.2,1.6,5.2,'gothic',bars=2)
    s.win(((8.5,0.0),(8.5,11.0)),0.5,2.2,1.6,5.2,'gothic',bars=2)
    for seg in (((3.0,-13.0),(3.0,0.0)),((-8.0,0.0),(-8.0,-13.0))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.1,1.7,4.8,'gothic',bars=1)
    for seg in (((-11.0,0.0),(8.5,0.0)),((8.5,11.0),(-11.0,11.0))):
        for t in (0.18,0.38,0.62,0.84): s.win(seg,t,1.1,1.7,4.6,'gothic',bars=1)
    s.win(((3.0,-4.0),(7.0,-4.0)),0.5,0.9,6.1,7.3,'disc')  # round window below bell chamber
    s.win(((7.0,-4.0),(7.0,1.0)),0.5,0.9,6.1,7.3,'disc')
    for seg in (((3.0,-4.0),(7.0,-4.0)),((7.0,-4.0),(7.0,1.0))):  # paired louvered bell openings
        for t in (0.32,0.68): s.win(seg,t,0.72,7.7,9.7,'arch')
    for hh in (8.15,8.6,9.05):
        for uu in (4.28,5.72): s.box(uu-0.33,uu+0.33,-4.22,-4.0,hh,hh+0.09,mat='trim')
        for vv in (-3.1,-0.1+0.0): s.box(6.98,7.2,vv-0.33,vv+0.33,hh,hh+0.09,mat='trim')
    s.win(((3.0,-4.0),(7.0,-4.0)),0.5,1.5,0.4,3.2,'gothic')

def build_refinement(s):
    cross_(s,5.0,-1.5,17.3,0.85)  # cross atop white spire, total ~18.6m
    s.band(-8.0,3.0,-13.0,1.0,5.25,5.55,mat='trim',off=0.1); s.band(-11.0,8.5,0.0,11.0,5.25,5.55,mat='trim',off=0.1)
    # stage5: two brick chimneys on north wall (inset east / outset west), grounded - no floating
    s.box(-6.4,-5.5,10.55,11.45,0,10.1,mat='roof')  # brick chimney; s.box(-6.55,-5.35,10.4,11.6,9.7,10.1,mat='trim')
    s.box(5.2,6.1,10.55,11.45,0,10.1,mat='roof')  # brick chimney; s.box(5.05,6.25,10.4,11.6,9.7,10.1,mat='trim')
    s.steps(((3.0,-4.0),(7.0,-4.0)),0.5,w=2.6,top=0.4,n=3)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 18.6m: spire nearly as tall as church itself (Section 7), documented 50x32ft sanctuary + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-6.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
