#!/usr/bin/env python3
"""Coeur d'Alene City Hall (79000792), 5th and Sherman Sts., Coeur d'Alene, Idaho.
Evidence (Section 7 read, Photos viewed): three-story Renaissance Revival brick city hall raised smooth stone foundation, round-arched entry modillion keystone terra-cotta spandrels, outset brick Ionic pilasters terra-cotta caps frieze/cornice balustrade separating first/second, two-story Corinthian pilasters upper bays garlanded galvanized cornice dentils, third flat-arched lintels leaf keystones. Photo corner, paired windows three bays front.
MATCH: First Interstate Bank candidate dist1.0m at 5th/Sherman, historic city hall reused as bank; named modern City Hall 305m away rejected; L outline simplified
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000792"; NAME="Coeur d'Alene City Hall"; GERS="b06bb57d-190a-4f18-aeb8-e690538dd391"
ANG=0; EAVE=12.0; TOTAL=13.0
WALL=[0.59, 0.43, 0.33, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(1, -4)
ANCHOR=(-116.779485967,47.673215817)
FOOTPRINTS=[
 {'gersId': 'b06bb57d-190a-4f18-aeb8-e690538dd391', 'version': 2, 'outline': [[-116.7796174, 47.6730466], [-116.7793466, 47.673041], [-116.7793342, 47.6733141], [-116.7795049, 47.6733177], [-116.7795063, 47.6732867], [-116.7796064, 47.6732888], [-116.7796174, 47.6730466]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000020196140e5315dc08dd7176426d64740eccf8fd0e0315dc0feee1d3526d64740e0698d9ce0315dc0c4b70b282fd6474098248568e3315dc0b2a83e462fd64740a961646ee3315dc077aa32422ed6474026f03d12e5315dc0ad61d0532ed6474020196140e5315dc08dd7176426d64740",-116.779485967,47.673215817)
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
    s.walls(-9.0,11.0,-19.0,8.0,0,EAVE); s.box(-9.3,11.3,-19.3,8.3,EAVE,EAVE+0.65,mat='trim')
    s.box(-8.2,10.2,-18.2,7.2,EAVE+0.65,TOTAL,mat='roof'); s.box(-9.2,11.2,-19.2,8.2,0,1.3,mat='trim')
    # stage5: L outline restored - north-east leg (footprint notch NW), not squared off
    s.walls(-1.5,11.0,8.0,11.0,0,EAVE); s.box(-1.8,11.3,7.7,11.3,EAVE,EAVE+0.65,mat='trim')
    s.box(-0.7,10.2,8.6,10.4,EAVE+0.65,TOTAL,mat='roof'); s.box(-1.7,11.2,7.8,11.2,0,1.3,mat='trim')

def build_openings(s):
    F=((-9.0,-19.0),(11.0,-19.0))
    s.win(F,0.5,2.2,1.3,5.2,'arch')
    for t in (0.16,0.27,0.73,0.84):
        s.win(F,t,1.05,2.0,5.0,'rect',bars=1)
    for t in (0.14,0.25,0.42,0.58,0.75,0.86):
        s.win(F,t,1.05,6.2,9.0,'rect',bars=1); s.win(F,t,1.05,9.7,11.7,'rect',bars=1)
    for seg in (((11.0,-19.0),(11.0,8.0)),((-9.0,8.0),(-9.0,-19.0))):
        for t in (0.16,0.36,0.56,0.76,0.92):
            s.win(seg,t,1.05,2.0,5.0,'rect',bars=1); s.win(seg,t,1.05,6.2,9.0,'rect',bars=1); s.win(seg,t,1.05,9.7,11.7,'rect',bars=1)
    for seg in (((11.0,8.0),(11.0,11.0)),((-1.5,11.0),(11.0,11.0)),((-9.0,8.0),(-1.5,8.0))):  # L-leg + notch faces
        for t in (0.3,0.7):
            s.win(seg,t,1.0,2.0,5.0,'rect',bars=1); s.win(seg,t,1.0,6.2,9.0,'rect',bars=1); s.win(seg,t,1.0,9.7,11.7,'rect',bars=1)

def build_refinement(s):
    s.band(-9.0,11.0,-19.0,8.0,5.45,6.0,mat='trim',off=0.14); s.band(-9.0,11.0,-19.0,8.0,11.75,12.05,mat='trim',off=0.14)
    for uu in (-7.5,-3.5,5.5,9.5):  # two-story Corinthian pilasters, outset, with caps
        s.box(uu-0.42,uu+0.42,-19.48,-18.98,5.9,11.85,mat='trim'); s.box(uu-0.55,uu+0.55,-19.55,-18.95,11.35,11.85,mat='trim')
    for uu in (-7.5,-3.5,5.5,9.5): s.box(uu-0.38,uu+0.38,-19.42,-18.98,1.3,5.45,mat='trim')  # Ionic pilasters, first story
    s.rail(((-8.8,-19.35),(10.8,-19.35)),6.0,6.85,n=33)  # balustrade separating first/second, front
    for uu in (-6.0,-1.0,4.0,8.5): s.box(uu-0.9,uu+0.9,-19.45,-19.25,11.0,11.35,mat='trim')  # garlanded cornice swags
    s.box(-0.35,2.35,-19.5,-19.05,5.05,5.5,mat='trim')  # arched-entry keystone/spandrel band
    s.steps(((-9.0,-19.0),(11.0,-19.0)),0.5,w=3.4,top=1.3,n=6)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 13.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
