#!/usr/bin/env python3
"""Coeur d'Alene Federal Building (77000461), 4th and Lakeside, Coeur d'Alene, Idaho.
Evidence (Section 7 read, Photos viewed): three-story cast stone/brick Adamesque Federal building, first-story round-arched openings, cast-stone quoins, ornate terra-cotta portico two engaged columns double doorway entablature denticulated cornice sculpted eagle/flagstaff, terra-cotta frieze/garland panels/plaques/cornice, tiled hipped roof rectangular dormers either end, 93x114ft T-shaped two-story brick rear wing. Photo front/side from southeast.
MATCH: named Coeur d'Alene Federal Building point-in-footprint; T outline main east block + rear west wing modelled at documented heights
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000461"; NAME="Coeur d'Alene Federal Building"; GERS="604f43d0-de90-4129-adf6-8df9f8c44990"
ANG=0; EAVE=11.0; TOTAL=13.6
WALL=[0.63, 0.39, 0.29, 1]; ROOF=[0.52, 0.34, 0.24, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(8, -3)
ANCHOR=(-116.781582813,47.674549481)
FOOTPRINTS=[
 {'gersId': '604f43d0-de90-4129-adf6-8df9f8c44990', 'version': 2, 'outline': [[-116.7817454, 47.6745749], [-116.7817484, 47.6745038], [-116.781655, 47.674502], [-116.7816577, 47.6744385], [-116.7815274, 47.6744361], [-116.7815293, 47.6743888], [-116.7813105, 47.6743847], [-116.7812995, 47.6746541], [-116.7815031, 47.6746579], [-116.781504, 47.6746349], [-116.7815699, 47.6746362], [-116.7815709, 47.6746122], [-116.7816556, 47.6746138], [-116.7816566, 47.6745895], [-116.7816955, 47.6745903], [-116.7816962, 47.674574], [-116.7817454, 47.6745749]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P, Builder, install_panelization
PTS=footprint_from_wkb("010300000001000000110000001ab3db1d08325dc0eb19677858d64740d2ec702a08325dc08c03f92356d647405070b1a206325dc0158bdf1456d64740a98a04ae06325dc0e754320054d6474063fb7f8b04325dc0f35e10ec53d647406917789304325dc0f464485f52d647405f61c1fd00325dc01db6e33c52d6474065389ecf00325dc060cec7105bd647403f0e942504325dc0783ea8305bd647405d6c5a2904325dc0c01eb86f5ad647406e02c23d05325dc04fd99f7a5ad6474057c0f34105325dc0c63d4cb159d647400eaf35a506325dc01437b8be59d64740f76c67a906325dc0cd5ce0f258d647408bfb8f4c07325dc0735996f958d64740149a7f4f07325dc0af5dda7058d647401ab3db1d08325dc0eb19677858d64740",-116.781582813,47.674549481)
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
    s.walls(4.0,21.0,-18.0,12.0,0,EAVE); hip_panel(s,4.0,21.0,-18.0,12.0,EAVE,TOTAL,7.0)
    s.walls(-12.0,4.0,-5.0,7.0,0,7.6); hip_panel(s,-12.0,4.0,-5.0,7.0,7.6,9.3,4.0)  # stage5: rear wing hipped, not blank slab
    s.walls(3.9,21.1,-18.1,12.1,0,1.1,mat='trim'); s.walls(-12.1,4.0,-5.1,7.1,0,1.1,mat='trim')
    s.walls(3.96,21.04,-18.04,12.04,0,5.05,mat='trim')  # stage6: cast-stone first story, brick above

def build_openings(s):
    F=((21.0,-18.0),(21.0,12.0))
    for t in (0.10,0.24,0.38,0.62,0.76,0.90): s.win(F,t,1.25,1.5,4.6,'arch',bars=1)
    s.win(F,0.5,1.9,1.1,4.8,'arch')
    for t in (0.10,0.24,0.38,0.5,0.62,0.76,0.90):
        s.win(F,t,1.15,5.6,8.2,'rect',bars=1); s.win(F,t,1.15,8.9,10.6,'rect',bars=1)
    for seg in (((21.0,-18.0),(4.0,-18.0)),((4.0,12.0),(21.0,12.0))):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.2,1.5,4.6,'arch',bars=1); s.win(seg,t,1.1,5.6,8.2,'rect',bars=1); s.win(seg,t,1.1,8.9,10.6,'rect',bars=1)
    W=((-12.0,7.0),(-12.0,-5.0))
    for t in (0.25,0.5,0.75):
        s.win(W,t,1.05,1.6,4.0,'arch',bars=1); s.win(W,t,1.05,4.8,7.0,'rect',bars=1)
    for seg in (((-12.0,-5.0),(4.0,-5.0)),((4.0,7.0),(-12.0,7.0))):  # rear-wing side bays (was blank)
        for t in (0.16,0.38,0.62,0.86):
            s.win(seg,t,1.05,1.6,4.0,'arch',bars=1); s.win(seg,t,1.05,4.8,7.0,'rect',bars=1)

def build_refinement(s):
    # stage5: terra-cotta portico at documented scale - engaged columns, deep entablature,
    # denticulated cornice, sculpted eagle + flagstaff above, gilded-grill tympanum panel
    for vv in (-5.1,-0.9):  # stage6: portico/eagle at photo scale, proud of cast-stone story
        s.column(21.75,vv,1.1,5.6,0.52)
        for hh in (2.2,3.6): s.box(21.15,22.35,vv-0.52,vv+0.52,hh,hh+0.4,mat='trim')  # smooth/fluted banding
        s.box(21.1,22.4,vv-0.58,vv+0.58,5.2,5.65,mat='trim')  # capital
    s.box(20.95,22.45,-6.3,0.3,5.6,6.35,mat='trim')
    for vv in (-5.8,-5.0,-4.2,-3.4,-2.6,-1.8,-1.0,-0.2): s.box(22.3,22.58,vv-0.17,vv+0.17,6.35,6.62,mat='trim')  # dentils
    s.box(21.0,22.45,-6.2,0.2,6.62,6.85,mat='trim'); pediment_u(s,22.45,-6.2,0.2,6.85,7.85)
    s.box(21.7,22.18,-4.1,-1.9,6.95,7.6,mat='accent')  # tympanum grill
    s.box(21.5,22.1,-3.45,-2.55,7.85,8.6,mat='trim')  # eagle body, seated on pediment
    s.box(21.6,22.0,-3.2,-2.8,8.6,8.98,mat='trim')  # eagle head
    s.box(21.6,21.98,-5.6,-3.4,8.25,8.72,mat='trim'); s.box(21.6,21.98,-2.6,-0.4,8.25,8.72,mat='trim')  # spread wings, 5.2m span
    s.cyl(21.8,-3.0,0.08,8.5,11.2,mat='trim',seg=8)  # flagstaff
    # rectangular dormers at either end, enlarged to photo scale (penthouse-like)
    s.dormer(12.5,-17.4,'S',10.7,w=3.6,h=1.35,depth=2.6); s.dormer(12.5,11.4,'N',10.7,w=3.6,h=1.35,depth=2.6)  # top ~14.0, near TOTAL
    # terra-cotta garland panels between 2nd/3rd stories + frieze above 1st, front face
    for vv in (-15.2,-11.0,-6.8,2.4,6.6,10.8):
        s.box(20.98,21.24,vv-1.0,vv+1.0,8.4,8.85,mat='trim'); s.box(20.98,21.18,vv-0.55,vv+0.55,8.22,8.42,mat='trim')
    s.band(4.0,21.0,-18.0,12.0,4.95,5.35,mat='trim',off=0.12); s.band(4.0,21.0,-18.0,12.0,10.75,11.05,mat='trim',off=0.14)
    for vv in (-17.8,11.8):  # cast-stone quoins, alternating blocks above stone story
        for uu in (4.2,20.8):
            for i in range(6):
                hh=5.05+i*0.95; s.box(uu-0.42,uu+0.42,vv-0.42,vv+0.42,hh,hh+0.62,mat='trim')
    s.steps(((21.0,-5.4),(21.0,-0.6)),0.5,w=4.2,top=1.1,n=6)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 13.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-6.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
