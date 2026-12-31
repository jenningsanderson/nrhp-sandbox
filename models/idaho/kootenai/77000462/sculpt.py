#!/usr/bin/env python3
"""Kootenai County Courthouse (77000462), 501 Government Way, Coeur d'Alene, Idaho.
Evidence (Section 7 read, Photos viewed): buff brick Georgian Revival courthouse, two-story symmetrical raised basement balancing three-bay wings, terra-cotta ornament, Palladianesque round-arched second windows, story-and-half portico two Roman Doric columns entablature triglyph/metope frieze balustered balcony, cutstone/terra-cotta band, brick pilasters terra-cotta arches, parapet with Idaho seal above cornice. Photo front east.
MATCH: named Kootenai County Courthouse dist5.9m; main east block + west rear protrusion in outline
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000462"; NAME='Kootenai County Courthouse'; GERS="3393157f-2636-43f6-a30a-60e87be3c32c"
ANG=90; EAVE=10.4; TOTAL=11.8
WALL=[0.72, 0.59, 0.44, 1]; ROOF=[0.52, 0.50, 0.46, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(-2, -8)
ANCHOR=(-116.786869880,47.677260700)
FOOTPRINTS=[
 {'gersId': '3393157f-2636-43f6-a30a-60e87be3c32c', 'version': 2, 'outline': [[-116.7866045, 47.6774085], [-116.78697, 47.6774146], [-116.7869731, 47.6773328], [-116.7868641, 47.677331], [-116.7868661, 47.677278], [-116.7870338, 47.6772808], [-116.7870362, 47.6772148], [-116.7868643, 47.6772119], [-116.7868696, 47.6770694], [-116.7866171, 47.6770652], [-116.7866045, 47.6774085]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P, Builder, install_panelization
PTS=footprint_from_wkb("0103000000010000000b000000bb9866ba57325dc026c45c52b5d64740b83b6bb75d325dc09d6a8885b5d647403bd56bc45d325dc00a4158d7b2d6474060f93dfb5b325dc093c83ec8b2d647403075a1035c325dc07026a60bb1d647402ff603c35e325dc0b71a2323b1d6474029f114cd5e325dc0002f7df9aed64740f5b814fc5b325dc0247b29e1aed64740dd8d4f125c325dc0a90fc935aad647405cbe3fef57325dc03ea18d12aad64740bb9866ba57325dc026c45c52b5d64740",-116.786869880,47.677260700)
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
    s.walls(-19.0,15.0,-19.0,-1.0,0,EAVE)
    s.walls(-19.15,15.15,-19.15,-0.85,EAVE,EAVE+0.95,mat='wall')  # stage7: proper brick parapet hiding roof (photo)
    s.band(-19.15,15.15,-19.15,-0.85,EAVE+0.95,EAVE+1.12,mat='trim',off=0.15)  # stone coping only
    for i in range(8): s.box(-19.0+4.25*i,-14.75+4.25*i,-19.0,-1.0,EAVE-0.02,EAVE+0.10,mat='roof')  # flat deck behind parapet
    hip_panel(s,-16.5,12.5,-16.5,-3.5,EAVE+0.10,EAVE+1.0,5.5,over=0)  # stage7: roof inset 2.65m, ridge 11.4 below coping 11.52
    s.walls(-5.0,7.0,-1.0,11.0,0,8.2); hip_panel(s,-5.0,7.0,-1.0,11.0,8.2,9.9,4.2)  # stage5: rear protrusion hipped, not blank slab
    s.walls(-19.08,15.08,-19.08,-0.92,0,1.5,mat='trim')  # raised cutstone basement

def build_openings(s):
    F=((-19.0,-19.0),(15.0,-19.0))
    for t in (0.08,0.17,0.26,0.74,0.83,0.92):
        s.win(F,t,1.25,2.2,4.8,'rect',bars=1); s.win(F,t,1.35,6.0,9.4,'arch',bars=1)
    for t in (0.40,0.50,0.60):
        s.win(F,t,1.3,6.0,9.4,'arch',bars=1)
    s.win(F,0.5,2.0,1.5,5.0,'rect')
    for t in (0.08,0.17,0.26,0.74,0.83,0.92):  # stage7: raised-basement windows under front bays (photo)
        s.win(F,t,1.0,0.35,1.25,'rect')
    R=((-19.0,-1.0),(15.0,-1.0))  # stage7: rear main-block openings aligned with documented front bay rhythm
    for t in (0.08,0.17,0.26,0.83,0.92):  # t=0.74 bay falls behind rear protrusion, omitted
        s.win(R,t,1.15,2.2,4.8,'rect',bars=1); s.win(R,t,1.25,6.0,9.4,'arch',bars=1); s.win(R,t,1.0,0.35,1.25,'rect')
    for seg in (((15.0,-19.0),(15.0,-1.0)),((-19.0,-1.0),(-19.0,-19.0))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.15,2.2,4.8,'rect',bars=1); s.win(seg,t,1.25,6.0,9.4,'arch',bars=1); s.win(seg,t,1.0,0.35,1.25,'rect')
    for seg in (((7.0,-1.0),(7.0,11.0)),((-5.0,11.0),(-5.0,-1.0)),((7.0,11.0),(-5.0,11.0))):  # rear block bays
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.1,2.2,4.8,'rect',bars=1); s.win(seg,t,1.2,5.8,7.8,'arch',bars=1)

def build_refinement(s):
    # stage5: story-and-half portico at scale - tall Roman Doric columns, deep entablature
    # with triglyph/metope frieze, balustered balcony above (not a thin canopy)
    for uu in (-4.8,0.8):  # stage6: balcony/portico enlarged to read above entrance
        s.column(uu,-20.9,1.5,6.4,0.52); s.box(uu-0.62,uu+0.62,-21.52,-20.28,1.5,1.95,mat='trim')
        s.box(uu-0.65,uu+0.65,-21.55,-20.25,6.0,6.45,mat='trim')  # Doric capital
    s.box(-5.9,1.9,-21.7,-18.95,6.45,7.2,mat='trim')
    for uu in (-5.2,-4.0,-2.8,-1.6,-0.4,0.8,1.5): s.box(uu-0.24,uu+0.24,-21.84,-21.68,6.55,7.1,mat='wall')  # triglyphs
    s.box(-6.0,2.0,-21.8,-18.9,7.2,7.45,mat='trim')  # balcony slab
    s.box(-6.0,2.0,-21.88,-21.66,6.95,7.45,mat='trim')  # balcony fascia
    s.rail(((-5.85,-21.65),(1.85,-21.65)),7.45,8.5,n=22)
    s.rail(((-5.85,-21.65),(-5.85,-19.1)),7.45,8.5,n=7); s.rail(((1.85,-21.65),(1.85,-19.1)),7.45,8.5,n=7)
    for uu in (-16.0,-11.0,5.0,10.0):  # brick pilasters (wall mat), terra-cotta cap only
        s.box(uu-0.4,uu+0.4,-19.3,-18.98,1.5,9.9,mat='wall'); s.box(uu-0.48,uu+0.48,-19.36,-18.94,9.9,10.3,mat='trim')
    # stage7: Idaho seal = light trim medallion disc ON parapet face (was dark accent disc on roof slope)
    for ww,r0,r1 in ((1.00,10.70,11.05),(1.40,11.05,11.45),(1.00,11.45,TOTAL)):
        s.box(-2.0-ww/2,-2.0+ww/2,-19.42,-19.10,r0,r1,mat='trim')
    s.band(-19.0,15.0,-19.0,-1.0,5.35,5.75,mat='trim',off=0.12)
    s.steps(((-5.0,-19.0),(1.0,-19.0)),0.5,w=3.4,top=1.5,n=7)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.4m/total 11.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=3,wall_color_from_stage=3)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-7.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
