#!/usr/bin/env python3
"""Kootenai County Jail (01000834), 802 Second St., Rathdrum, Idaho.
Evidence (Section 7 read, Photos viewed): 1892 one-and-half-story brick jail, pyramidal roof front section 37x27ft, rear section 34x26ft slightly narrower/lower hipped roof, faces northwest, symmetrical 3-bay facade, center projecting bay tall round-arched entry, side bays 2/2 sash first story and narrow barred four-pane bands upper, two narrow round-arched windows center upper, side walls two 2/2 each, gabled dormer north wall fish-scale shingles, rear three tall narrow barred windows per wall, belt courses, two corbeled brick chimneys, painted brick in photos. Belfry removed, not modelled.
MATCH: named Westwood Historical Society dist2.5m; outline 298m2 includes side merged fabric, documented front+rear inset on NW-SE axis, side fabric demoted low
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000834"; NAME='Kootenai County Jail'; GERS="ba7b1233-af17-484e-8108-c376c7ad5b88"
ANG=45; EAVE=6.4; TOTAL=9.6
WALL=[0.81, 0.79, 0.73, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(0, 0)
ANCHOR=(-116.894344675,47.811211250)
FOOTPRINTS=[
 {'gersId': 'ba7b1233-af17-484e-8108-c376c7ad5b88', 'version': 2, 'outline': [[-116.8945294, 47.8111754], [-116.8943856, 47.8110657], [-116.8942784, 47.8111291], [-116.894354, 47.8111868], [-116.8943034, 47.8112167], [-116.8942813, 47.8111999], [-116.8941849, 47.811257], [-116.8942726, 47.8113239], [-116.8943795, 47.8112607], [-116.8943615, 47.811247], [-116.8943925, 47.8112286], [-116.894413, 47.8112442], [-116.8945294, 47.8111754]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000df933df83f395dc0ed287398d4e74740db80199d3d395dc024343800d1e747403b6178db3b395dc0beaa0e14d3e74740ff428f183d395dc0347914f8d4e74740e7ec53443c395dc00a3ce6f2d5e74740293ba2e73b395dc05d82f865d5e74740ee844d533a395dc056d3f544d7e747405ead24c33b395dc0497b2876d9e747409fad83833d395dc0d983ff63d7e747404c5304383d395dc033fd12f1d6e7474069520aba3d395dc0394ab956d6e74740810706103e395dc0eb0896d9d6e74740df933df83f395dc0ed287398d4e74740",-116.894344675,47.811211250)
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
    # stage5: demoted merged side fabric shrunk + lowered (1.1m) so inset jail dominates plan/elevation
    s.walls(-10.2,-6.8,-3.8,3.8,0,0.9,mat='roof'); s.box(-10.2,-6.8,-3.8,3.8,0.9,1.1,mat='roof')
    s.walls(6.8,10.2,-3.4,3.4,0,0.9,mat='roof'); s.box(6.8,10.2,-3.4,3.4,0.9,1.1,mat='roof')
    s.walls(-5.6,5.6,-1.0,7.0,0,EAVE); s.pyramid(0,3.0,5.9,4.3,EAVE,TOTAL,mat='roof')
    s.walls(-5.0,5.0,-9.0,-1.0,0,5.2); s.roof_hip(-5.0,5.0,-9.0,-1.0,5.2,7.6,3.4)
    s.walls(-1.6,1.6,7.0,7.7,0,6.8)

def build_openings(s):
    F=((-5.6,7.0),(5.6,7.0))
    for t in (0.18,0.82): s.win(F,t,1.05,1.6,3.8,'rect',bars=1)
    for t in (0.14,0.28,0.72,0.86): s.win(F,t,0.62,4.9,5.9,'rect')
    s.win(((-1.6,7.7),(1.6,7.7)),0.5,1.5,0.5,4.2,'arch')
    for t in (0.32,0.68): s.win(((-1.6,7.7),(1.6,7.7)),t,0.55,5.0,6.5,'arch')
    for seg in (((5.6,7.0),(5.6,-1.0)),((-5.6,-1.0),(-5.6,7.0))):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.6,3.8,'rect',bars=1)
        for t in (0.22,0.42,0.68,0.86): s.win(seg,t,0.6,4.9,5.9,'rect')
    for seg in (((5.0,-1.0),(5.0,-9.0)),((-5.0,-9.0),(-5.0,-1.0)),((5.0,-9.0),(-5.0,-9.0))):
        for t in (0.25,0.5,0.75): s.win(seg,t,0.8,1.7,4.3,'rect',bars=1)

def build_refinement(s):
    s.dormer(-5.6,3.0,'W',5.0,w=1.7,h=1.5,depth=1.4)
    s.band(-5.6,5.6,-1.0,7.0,1.45,1.65,mat='trim',off=0.08); s.band(-5.6,5.6,-1.0,7.0,4.65,4.9,mat='trim',off=0.1)
    s.box(-3.4,-2.5,1.5,2.4,5.6,10.0,mat='wall'); s.box(-3.55,-2.35,1.35,2.55,9.6,10.0,mat='trim'); s.box(2.4,3.3,-6.5,-5.6,4.6,8.4,mat='wall'); s.box(2.25,3.45,-6.65,-5.45,8.0,8.4,mat='trim')  # corbeled chimneys embedded
    s.steps(((-1.6,7.7),(1.6,7.7)),0.5,w=2.2,top=0.5,n=3)

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
