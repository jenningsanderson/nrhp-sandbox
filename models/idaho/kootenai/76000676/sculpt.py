#!/usr/bin/env python3
"""Roosevelt School (76000676), 1st and Wallace Sts., Coeur d'Alene, Idaho.
Evidence (Section 7 read, Photos viewed): 1905 two-story brick school Queen Anne/Romanesque, four classrooms projecting bays east/west each five windows group three dominating, raised black basalt basement, cream pressed-brick band + segmental arches + sill bands + corbel course, hipped roof, shingled belfry low square tower south facade front bay above entry, louvered round-arched openings two each side, fish-scale shingles tower + low porch over entry. Photo looking north to front.
MATCH: named Roosevelt Inn dist32.6m; outline includes north addition protrusion demoted, school block inset south; nearer unnamed outline rejected against name
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000676"; NAME='Roosevelt School'; GERS="070d5b8f-12d9-473b-85b4-18112b465c24"
ANG=0; EAVE=7.2; TOTAL=11.4
WALL=[0.53, 0.29, 0.21, 1]; ROOF=[0.31, 0.29, 0.27, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(0, 0)
ANCHOR=(-116.785062531,47.677091887)
FOOTPRINTS=[
 {'gersId': '070d5b8f-12d9-473b-85b4-18112b465c24', 'version': 2, 'outline': [[-116.785106, 47.6771452], [-116.7851838, 47.6771465], [-116.7851864, 47.6770754], [-116.7851483, 47.6770747], [-116.7851496, 47.6770393], [-116.7850896, 47.6770383], [-116.7850898, 47.6770322], [-116.7850315, 47.6770312], [-116.7850313, 47.677037], [-116.7849704, 47.677036], [-116.7849691, 47.6770727], [-116.784931, 47.6770721], [-116.7849284, 47.6771421], [-116.7850414, 47.677144], [-116.7850397, 47.6771912], [-116.7851042, 47.6771923], [-116.785106, 47.6771452]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000002d793c2d3f325dc05a52a4b1acd6474056968d7340325dc0e90c8cbcacd64740e550757e40325dc08bf61d68aad64740a4c0a7de3f325dc079b93e62aad64740eb9d1be43f325dc0a9cd4939a9d64740811b73e83e325dc0d951e630a9d6474015db49e93e325dc062abbafda8d647401cb5c2f43d325dc0922f57f5a8d6474087f5ebf33d325dc04a97fe25a9d64740ff147df43c325dc07a1b9b1da9d64740b73709ef3c325dc0d8c17751aad6474076a73b4f3c325dc05b446f4caad64740e7ec53443c325dc0541fa397acd6474063c0481e3e325dc0605793a7acd64740f26327173e325dc0cb918433aed64740f2bcaf253f325dc030cdbe3caed647402d793c2d3f325dc05a52a4b1acd64740",-116.785062531,47.677091887)
T,_th=uv_transform(ANG)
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
                for m,off,dep,pad in (('trim',.03,.16,.09),('accent',.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            if bars>=1 and kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            if bars>=2 and kind!='disc':
                for f in (-1/6,1/6):
                    if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                    else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    return s
def build_massing(s):
    s.walls(-2.6,1.0,6.0,9.6,0,1.2,mat='roof'); s.box(-2.6,1.0,6.0,9.6,1.2,1.45,mat='roof')  # stage5: north addition demoted low/small
    s.walls(-8.0,8.0,-6.0,6.0,0,EAVE); s.roof_hip(-8.0,8.0,-6.0,6.0,EAVE,10.0,4.6)
    s.walls(-9.2,-8.0,-3.5,3.5,0,EAVE); s.walls(8.0,9.2,-3.5,3.5,0,EAVE)
    s.walls(-2.1,2.1,-7.4,-5.6,0,10.2); s.box(-2.35,2.35,-7.65,-5.35,10.2,10.45,mat='trim'); s.pyramid(0,-6.5,2.35,1.15,10.45,11.4,mat='roof')  # belfry raised, low hip cap
    s.box(-2.8,2.8,-8.6,-6.8,0,0.8,mat='wall'); s.roof_gable(-2.8,2.8,-8.6,-6.8,3.4,4.7,axis='v')

def build_openings(s):
    F=((-8.0,-6.0),(8.0,-6.0))
    for t in (0.14,0.30,0.70,0.86):
        s.win(F,t,1.05,1.8,3.9,'arch',bars=1); s.win(F,t,1.05,4.7,6.7,'arch',bars=1)
    s.win(((-2.1,-7.4),(2.1,-7.4)),0.5,1.6,0.8,3.3,'arch')
    for t in (0.32,0.68): s.win(((-2.1,-7.4),(2.1,-7.4)),t,0.8,8.15,9.95,'arch')  # paired louvered belfry arches, front
    for seg in (((2.1,-7.4),(2.1,-5.6)),((-2.1,-5.6),(-2.1,-7.4))):
        for t in (0.3,0.7): s.win(seg,t,0.55,8.15,9.95,'arch')  # two louvered openings each side
    for hh in (8.55,8.95,9.35):  # louver slats across front belfry openings
        for uu in (-0.76,0.76): s.box(uu-0.36,uu+0.36,-7.62,-7.38,hh,hh+0.09,mat='trim')
    for seg in (((9.2,-3.5),(9.2,3.5)),((-9.2,3.5),(-9.2,-3.5))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,0.95,1.8,3.9,'arch',bars=1); s.win(seg,t,0.95,4.7,6.7,'arch',bars=1)
    R=((8.0,6.0),(-8.0,6.0))
    for t in (0.2,0.4,0.6,0.8):
        s.win(R,t,1.0,1.8,3.9,'arch',bars=1); s.win(R,t,1.0,4.7,6.7,'arch',bars=1)

def build_refinement(s):
    s.band(-8.0,8.0,-6.0,6.0,0.95,1.35,mat='trim',off=0.1); s.band(-8.0,8.0,-6.0,6.0,4.25,4.5,mat='trim',off=0.08)
    s.band(-8.0,8.0,-6.0,6.0,6.85,7.15,mat='trim',off=0.12)
    for uu in (-2.5,2.5): s.column(uu,-8.3,0.8,3.4,0.13)
    s.steps(((-2.8,-8.6),(2.8,-8.6)),0.5,w=3.0,top=0.8,n=5)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 11.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
