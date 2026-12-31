#!/usr/bin/env python3
"""Nampa Presbyterian Church (82000330), 2nd St. and 15th Ave., S., Nampa, Idaho.
Evidence (Section 7 read, Photos viewed): Gothic Revival rock-faced random-coursed stone, 60ft frontage, two-story profile half basement + tall auditorium, tall parapeted gables doubled stepped corner buttresses front/sides, minimally T plan outset front foyer/stair ell, pair Tudor-arched doorways stone hoods separated/flanked short buttresses slit lights, large Gothic window recessed lateral stone bank rectangular lights below stained tracery, side full-length Gothic window, tripled louvered lancet windows above stained glass both streets, smooth stone coping, hanging cross/sign present congregation. Photo view from west.
MATCH: point-in rectangle score90 area550m2 26.8x20.6m fits church + rear cast-stone block; front NW per photo caption.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -134deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000330"; NAME='Nampa Presbyterian Church'; GERS="bbe45130-d7e9-4523-9e58-42a4e73aa316"
ANG=-134; EAVE=7.8; TOTAL=11.8
WALL=[0.54, 0.5, 0.45, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
CENTER=(0, 0)
ANCHOR=(-116.558086750,43.575867250)
FOOTPRINTS=[
 {'gersId': 'bbe45130-d7e9-4523-9e58-42a4e73aa316', 'version': 2, 'outline': [[-116.558109, 43.575716], [-116.557879, 43.57589], [-116.558065, 43.576018], [-116.558294, 43.575845], [-116.558109, 43.575716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000009ca6cf0eb8235dc058e4d70fb1c9454003081f4ab4235dc0f60b76c3b6c94540b4024356b7235dc023f433f5bac9454065e3c116bb235dc05648f949b5c945409ca6cf0eb8235dc058e4d70fb1c94540",-116.558086750,43.575867250)
T,_th=uv_transform(ANG)
def pediment(s,u0,u1,v,h0,h1):
    s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h0),P(s.T((u0+u1)/2,v),h1))
def new_sculptor():
    s=UVSculptor(PTS,T,_th)
    _CU,_CV=CENTER
    def _plain(seg,t,w,h0,h1,kind='rect',bars=0):
        # Plain sash helper: seated dark glazing + trim surround, outward
        # from the model centre (not merged-envelope centroid). No fan
        # triangulation; bars only where the caller documents them.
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
    s.walls(-13,13,-5,10.3,0,EAVE); s.roof_gable(-13,13,-5,10.3,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-6,6,-10.3,-5,0,EAVE); s.roof_gable(-6,6,-10.3,-5,EAVE,TOTAL,axis='v',over=0.35)  # entry ell
    s.box(-13,13,-10.3,10.3,0,1.1,mat='trim')
def build_openings(s):
    F=((-6,-10.3),(6,-10.3))
    s.win(F,0.5,4.6,4.3,9.3,'gothic',bars=2)
    for t in (0.36,0.64): s.win(F,t,1.35,1.1,3.7,'arch')
    for t in (0.14,0.86): s.win(F,t,0.55,1.4,3.7,'gothic')
    for seg in (((13,-5),(13,10.3)),((-13,10.3),(-13,-5))):
        s.win(seg,0.5,3.6,2.6,8.6,'gothic',bars=2)
        for t in (0.18,0.82): s.win(seg,t,1.1,3.2,6.4,'gothic')
def build_refinement(s):
    for uu in (-12.6,-6.4,6.4,12.6): s.box(uu-0.55,uu+0.55,-5.55,-4.8,0,6.8,mat='wall')
    for uu in (-2.2,0,2.2): s.win(((-6,-10.3),(6,-10.3)),0.5+uu/24,0.65,9.55,10.55,'gothic')
    s.box(3.9,4.15,-10.75,-10.45,5.2,8.2,mat='trim'); s.box(3.35,4.7,-10.75,-10.45,7.0,7.28,mat='trim')  # hanging cross
    s.steps(((-6,-10.3),(6,-10.3)),0.5,w=4.6,top=1.1,n=5)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 11.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
