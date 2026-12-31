#!/usr/bin/env python3
"""Coeur d'Alene Masonic Temple (78001071), 525 Sherman Ave., Coeur d'Alene, Idaho.
Evidence (Section 7 read, Photos viewed): two-story Renaissance Revival brick Masonic Temple raised foundation, centered inset bay terra-cotta Corinthian columns facade, entrance brick pilasters terra-cotta entablature, second windows fanlights brick round arches ornate keystones, brick pilasters Corinthian caps six side bays, iron cornice brick parapet modillions garlanded frieze. Photo front northeast, front narrow north, long side west/east.
MATCH: named Masonic Temple outline 15.1x29.2m; NRHP point 88m NW locator offset, nearer unnamed outline is north of City Hall not 525 Sherman sequence, rejected
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001071"; NAME="Coeur d'Alene Masonic Temple"; GERS="286bba67-5236-452b-9983-ed2191708508"
ANG=0; EAVE=9.2; TOTAL=10.2
WALL=[0.60, 0.36, 0.27, 1]; ROOF=[0.46, 0.44, 0.41, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(0, 0)
ANCHOR=(-116.778526700,47.673147550)
FOOTPRINTS=[
 {'gersId': '286bba67-5236-452b-9983-ed2191708508', 'version': 2, 'outline': [[-116.7784202, 47.6732775], [-116.7786212, 47.6732817], [-116.7786332, 47.6730176], [-116.7784322, 47.6730134], [-116.7784202, 47.6732775]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P, Builder, install_panelization
PTS=footprint_from_wkb("01030000000100000005000000ee62f5a2d1315dc0fad005f52dd647403a7e03eed4315dc0653f41182ed647401c655820d5315dc0f3d0d27025d64740d0494ad5d1315dc08862974d25d64740ee62f5a2d1315dc0fad005f52dd64740",-116.778526700,47.673147550)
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
    s.walls(-7.5,7.5,-14.5,14.5,0,EAVE)
    s.walls(-7.65,7.65,-14.65,14.65,EAVE,EAVE+0.8,mat='wall')  # stage7: brick parapet hiding roof
    s.band(-7.65,7.65,-14.65,14.65,EAVE+0.8,EAVE+0.95,mat='trim',off=0.12)  # iron cornice coping
    for i in range(8): s.box(-7.5,7.5,-14.5+3.625*i,-10.875+3.625*i,EAVE-0.02,EAVE+0.10,mat='roof')  # flat deck behind parapet
    hip_panel(s,-6.2,6.2,-13.2,13.2,EAVE+0.10,EAVE+0.85,4.5,over=0)  # stage7: roof inset, ridge 10.05 below coping 10.15
    s.walls(-7.62,7.62,-14.62,14.62,0,1.4,mat='trim')  # raised foundation
    # stage7: inset-bay block (was walls -2.2..2.2, v14.5..15.0) REMOVED - its v15.0 face buried door/upper window

def build_openings(s):
    F=((-7.5,14.5),(7.5,14.5))
    s.win(F,0.5,1.9,1.4,4.6,'rect')
    for t in (0.16,0.84):
        s.win(F,t,1.3,2.2,4.8,'rect',bars=1); s.win(F,t,1.45,5.8,8.6,'arch',bars=1)
    s.win(((-2.2,14.62),(2.2,14.62)),0.5,1.6,5.8,8.6,'arch',bars=1)  # seated on inset panel, not floating
    for seg in (((7.5,14.5),(7.5,-14.5)),((-7.5,-14.5),(-7.5,14.5))):
        for t in (0.12,0.27,0.42,0.58,0.73,0.88):
            s.win(seg,t,1.3,2.2,4.8,'rect',bars=1); s.win(seg,t,1.45,5.8,8.6,'arch',bars=1)  # stage6: full sash, not slits
    R=((7.5,-14.5),(-7.5,-14.5))
    for t in (0.3,0.7):
        s.win(R,t,1.1,2.2,4.8,'rect',bars=1); s.win(R,t,1.25,5.8,8.6,'arch',bars=1)

def build_refinement(s):
    # stage5: centered inset bay read - recessed dark bay panel flanked by large terra-cotta
    # Corinthian columns with capitals + entablature; garlanded frieze + modillions at cornice
    s.box(-2.05,2.05,14.5,14.58,1.4,8.6,mat='wall')  # stage7: brick inset panel BEHIND opening fronts (door accent to v14.73, upper to v14.85)
    for sgn in (-1,1): s.box(min(sgn*0.98,sgn*1.18),max(sgn*0.98,sgn*1.18),14.5,14.82,1.4,4.75,mat='trim')  # proud door jambs
    s.box(-1.18,1.18,14.5,14.82,4.6,4.88,mat='trim')  # proud door header
    for uu in (-2.2,2.2): s.box(uu-0.16,uu+0.16,14.55,14.78,1.4,8.6,mat='trim')  # inset-bay frame
    s.box(-2.36,2.36,14.55,14.78,8.35,8.62,mat='trim'); s.box(-2.36,2.36,14.55,14.78,1.4,1.68,mat='trim')
    for uu in (-2.85,2.85):
        s.column(uu,15.55,1.4,8.55,0.5); s.box(uu-0.62,uu+0.62,14.95,16.15,1.4,1.95,mat='trim')
        s.box(uu-0.7,uu+0.7,14.88,16.22,8.0,8.6,mat='trim')  # Corinthian capital block
    s.box(-3.6,3.6,14.55,16.15,8.6,9.25,mat='trim')
    for uu in (-6.4,-4.3,-2.15,0.0,2.15,4.3,6.4):  # garland swags, front frieze
        s.box(uu-0.85,uu+0.85,14.6,14.86,8.78,9.08,mat='trim'); s.box(uu-0.45,uu+0.45,14.6,14.84,8.58,8.8,mat='trim')
    for seg in (((7.5,14.5),(7.5,-14.5)),((-7.5,-14.5),(-7.5,14.5))): s.brackets(seg,8.85,n=14)  # modillions
    for vv in (-13.2,-8.85,-4.5,0.0,4.5,8.85,13.2):  # brick pilasters BETWEEN six bays (was overlapping sash -> slits)
        for sgn in (1,-1):
            s.box(min(sgn*7.45,sgn*7.72),max(sgn*7.45,sgn*7.72),vv-0.25,vv+0.25,1.4,8.3,mat='wall')
            s.box(min(sgn*7.42,sgn*7.8),max(sgn*7.42,sgn*7.8),vv-0.34,vv+0.34,8.3,8.85,mat='trim')  # Corinthian cap
    s.band(-7.5,7.5,-14.5,14.5,5.25,5.6,mat='trim',off=0.1); s.band(-7.5,7.5,-14.5,14.5,8.85,9.2,mat='trim',off=0.13)
    s.steps(((-2.2,14.5),(2.2,14.5)),0.5,w=3.4,top=1.4,n=7)  # stage7: steps meet door face v14.5

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 10.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=3,wall_color_from_stage=3)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-7.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
