#!/usr/bin/env python3
"""Strahorn, Carrie Adell, Memorial Library (82002510), College of Idaho, Caldwell, Idaho.
Evidence (Section 7 read, Photos viewed): tall one-story on raised basement late neoclassicism, buff coursed ashlar Boise sandstone, north facade three vertical bays central outset entry/hall tall multi-paned round-arched window fanlight outset keystone, two Tuscan columns plain lintel inscription, basement entrance three stairways sunken plaza, flanking identical three-bay wings aluminum windows, attic inset panels shallow parapet molded cornice medallions watertable basement foundation, west/east identical three bays, rear shallow parapet sixteen narrow main windows vents two entrances. Photo view from northeast.
MATCH: point-in named Strahorn Hall outline score90 area483m2 29.9x19.3m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -175deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002510"; NAME='Strahorn, Carrie Adell, Memorial Library'; GERS="c4555047-8f28-4e60-ba3d-0ae5324c21f8"
ANG=-175; EAVE=8.6; TOTAL=8.9
WALL=[0.76, 0.64, 0.46, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
CENTER=(0, 3)
ANCHOR=(-116.676800856,43.652834344)
FOOTPRINTS=[
 {'gersId': 'c4555047-8f28-4e60-ba3d-0ae5324c21f8', 'version': 3, 'outline': [[-116.6768026, 43.6528889], [-116.6768721, 43.6528874], [-116.6768705, 43.6528503], [-116.6769816, 43.6528479], [-116.6769756, 43.6527067], [-116.6766067, 43.652728], [-116.6766194, 43.6528584], [-116.6767388, 43.6528512], [-116.6767404, 43.6528903], [-116.6768026, 43.6528889]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a0000004236dabb502b5dc0f1b50cdd91d34540ca445bdf512b5dc0387c77d091d345402448a5d8512b5dc086d73f9990d345409affa1aa532b5dc092e11d8590d34540298c7791532b5dc0a730a5e48bd34540493030864d2b5dc07d9752978cd34540b5b574bb4d2b5dc09e7532dd90d34540cb7b41b04f2b5dc0c293cca090d345407278f7b64f2b5dc01530cbe891d345404236dabb502b5dc0f1b50cdd91d34540",-116.676800856,43.652834344)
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
    s.walls(-15,15,-6,13,0,EAVE)
    s.walls(-4.5,4.5,-8.2,-6,0,EAVE)
    s.box(-14.7,14.7,-5.7,12.7,EAVE,EAVE+0.35,mat='roof')
    s.box(-15,15,-8.2,13,0,1.5,mat='trim')
def build_openings(s):
    F=((-15,-6),(15,-6))
    for t in (0.10,0.20,0.30,0.70,0.80,0.90):
        s.win(F,t,1.25,3.0,7.3,'rect',bars=2); s.win(F,t,1.05,0.65,1.9,'rect',bars=1)
    s.win(((-4.5,-8.2),(4.5,-8.2)),0.5,2.5,3.2,7.9,'arch',bars=2)
    s.win(((-4.5,-8.2),(4.5,-8.2)),0.5,2.2,0.35,2.35,'door')
    for seg in (((15,-6),(15,13)),((-15,13),(-15,-6))):
        for t in (0.24,0.5,0.76): s.win(seg,t,1.25,3.0,7.3,'rect',bars=2)
    B=((15,13),(-15,13))
    for i in range(16): s.win(B,(i+0.5)/16,0.72,3.4,7.0,'rect',bars=1)
def build_refinement(s):
    for uu in (-3.4,3.4): s.column(uu,-8.45,2.5,8.2,r=0.30)
    s.band(-15,15,-8.2,13,7.85,8.35,mat='trim',off=0.16)
    s.band(-15,15,-8.2,13,2.45,2.75,mat='trim',off=0.13)
    s.steps(((-4.5,-8.2),(4.5,-8.2)),0.5,w=4.4,top=1.5,n=6)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 8.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
