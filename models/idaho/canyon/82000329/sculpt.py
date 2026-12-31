#!/usr/bin/env python3
"""Nampa and Meridian Irrigation District Office (82000329), 1503 1st St., S., Nampa, Idaho.
Evidence (Section 7 read, Photos viewed): single-story flat-roof rectangular brick on concrete basement, 60x36ft, long front seven bays inset centered entrance, sides four bays, tall narrow windows flat-arched stone heads key/side stones, outset stone sills, triple boxed cross-vents above string course below modillioned iron cornice, parapet smooth coping, recessed entry concrete steps, tall sash nine-light upper, square basement windows beneath. Photo view from northwest.
MATCH: nearest dist2.6m score37.4 area210m2, 18.7x11.3m vs documented 18.3x11.0m exact.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 136deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000329"; NAME='Nampa and Meridian Irrigation District Office'; GERS="89ceacea-155f-4bbb-ac36-e4551a7691ee"
ANG=136; EAVE=4.8; TOTAL=5.1
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(0, 0)
ANCHOR=(-116.556631000,43.576413000)
FOOTPRINTS=[
 {'gersId': '89ceacea-155f-4bbb-ac36-e4551a7691ee', 'version': 2, 'outline': [[-116.556598, 43.576318], [-116.556499, 43.57639], [-116.556664, 43.576508], [-116.556763, 43.576436], [-116.556598, 43.576318]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000037c1374d9f235dc04e0cc9c9c4c945406e50fbad9d235dc0e8dec325c7c9454013b70a62a0235dc0f1f09e03cbc94540dd274701a2235dc0581ea4a7c8c9454037c1374d9f235dc04e0cc9c9c4c94540",-116.556631000,43.576413000)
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
    s.walls(-9.15,9.15,-5.5,5.5,0,EAVE)
    s.box(-8.85,8.85,-5.2,5.2,EAVE,EAVE+0.3,mat='roof')
    s.walls(-1.6,1.6,-6.1,-5.5,0,4.2)
    s.box(-9.15,9.15,-5.5,5.5,0,0.85,mat='trim')
def build_openings(s):
    F=((-9.15,-5.5),(9.15,-5.5))
    for t in (0.09,0.23,0.37,0.63,0.77,0.91):
        s.win(F,t,1.15,1.35,4.05,'rect',bars=2); s.win(F,t,0.95,0.18,0.72,'rect')
    s.win(((-1.6,-6.1),(1.6,-6.1)),0.5,1.7,0.85,3.9,'door')
    for seg in (((9.15,-5.5),(9.15,5.5)),((-9.15,5.5),(-9.15,-5.5))):
        for t in (0.16,0.39,0.62,0.85): s.win(seg,t,1.1,1.35,4.05,'rect',bars=2)
def build_refinement(s):
    s.band(-9.15,9.15,-5.5,5.5,4.25,4.55,mat='trim',off=0.15)
    s.brackets(((-9.15,-5.5),(9.15,-5.5)),4.78,n=16)
    for uu in (-4.5,0,4.5): s.box(uu-0.55,uu+0.55,-5.72,-5.42,4.58,4.82,mat='trim')
    s.steps(((-1.6,-6.1),(1.6,-6.1)),0.5,w=2.6,top=0.85,n=4)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 5.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
