#!/usr/bin/env python3
"""Wiley, Orton H., House (86002163), 524 E. Dewey, Nampa, Idaho.
Evidence (Section 7 read, Photos viewed): detached brick residence corner Ivy/Dewey, central block two-story rectangular shallow east-west gable exposed eaves, two outset one-story ells: gabled front south wing full length front wall roof perpendicular main, one-story gabled northeast wing outset north/east roof parallel, three-bay front centered panel door two double-hung sash either side, second story small sliding window flanked sash, 5-over-1 sash/five-light fixed, common bond soldier courses bands lintels/story/foundation, slanted header sills, decorative piers corners/door stepped eaves, two brick chimneys east wall + centered rear, concrete foundation, cloth awnings front door/windows. Photo view from southeast.
MATCH: nearest named Wiley Alumni House dist2.5m score55.1 area175m2 14.9x13.2m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002163"; NAME='Wiley, Orton H., House'; GERS="583a0ac2-2e07-4a9a-ad63-5879d687deb6"
ANG=0; EAVE=6.2; TOTAL=9.0
WALL=[0.55, 0.3, 0.23, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(-1, 0)
ANCHOR=(-116.566070400,43.563685113)
FOOTPRINTS=[
 {'gersId': '583a0ac2-2e07-4a9a-ad63-5879d687deb6', 'version': 2, 'outline': [[-116.5661673, 43.5637224], [-116.5661701, 43.5636087], [-116.5660203, 43.5636068], [-116.5660187, 43.5636686], [-116.5660045, 43.5636684], [-116.5660027, 43.5637417], [-116.5660895, 43.5637429], [-116.5660901, 43.5637214], [-116.5661673, 43.5637224]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000002364c5153c245dc0e6023c0e28c8454046de83213c245dc0dc1e735424c84540d15735ad39245dc0d0e6824424c845402a5b7fa639245dc01c64ed4a26c84540e338f06a39245dc0f2e43f4926c84540a77c636339245dc01b7222b028c84540fa4674cf3a245dc0156d33ba28c84540b885f8d13a245dc01587d80528c845402364c5153c245dc0e6023c0e28c84540",-116.566070400,43.563685113)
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
    s.walls(-6.5,4.5,-2,6.2,0,EAVE); s.roof_gable(-6.5,4.5,-2,6.2,EAVE,TOTAL,axis='u',over=0.55)   # central block
    s.walls(-6.5,4.5,-6.2,-2,0,3.5); s.roof_gable(-6.5,4.5,-6.2,-2,3.5,5.3,axis='v',over=0.45)    # front ell
    s.walls(4.5,8.2,2.5,7.8,0,3.5); s.roof_gable(4.5,8.2,2.5,7.8,3.5,5.1,axis='u',over=0.4)        # NE ell
    s.box(-6.5,8.2,-6.2,7.8,0,0.5,mat='trim')
def build_openings(s):
    F=((-6.5,-6.2),(4.5,-6.2))
    s.win(F,0.5,1.25,0.5,2.85,'door')
    for t in (0.18,0.34,0.66,0.82): s.win(F,t,1.15,1.05,2.95,'rect',bars=2)
    U=((-6.5,-2),(4.5,-2))
    s.win(U,0.5,0.95,4.35,5.55,'rect')
    for t in (0.22,0.78): s.win(U,t,1.15,4.1,5.95,'rect',bars=2)
    for seg in (((4.5,-2),(4.5,2.5)),((-6.5,6.2),(-6.5,-2))):
        for t in (0.35,0.7): s.win(seg,t,1.1,1.2,3.0,'rect',bars=2)
    s.win(((8.2,2.5),(8.2,7.8)),0.5,1.2,1.1,2.9,'rect',bars=2)
def build_refinement(s):
    for uu in (-4.6,-2.8,0.8,2.6): s.box(uu-0.85,uu+0.85,-7.15,-6.15,3.02,3.22,mat='accent')   # awnings
    s.box(-1.85,-0.15,-7.15,-6.15,2.92,3.12,mat='accent')
    s.chimney(4.7,0.5,5.6,8.2,w=0.85); s.chimney(-1,5.2,6.8,9.0,w=0.85)
    s.band(-6.5,4.5,-6.2,6.2,3.55,3.8,mat='trim',off=0.1)
    s.steps(((-6.5,-6.2),(4.5,-6.2)),0.5,w=2.2,top=0.5,n=3)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
