#!/usr/bin/env python3
"""Asposas, James, House (94001366), 1610 Fifteenth Ave., Lewiston, Idaho.
Evidence read/viewed: Two-story, coursed stone foundation, narrow wood clapboards, bar-tile roof (not original), symmetrical cross-gable, two one-story hipped ells south rear, one-story porch north wrapping NW corner on six Tuscan columns, turned balusters, triangular pediment over entrance, open porch east half south, cutaway bays NE corner/east walls with fixed center windows, Palladian window center broad north gable second story, eave brackets, cornice returns east/west gables. Photo: north facade, porch, Palladian gable. Name spelled Asposas in NRIS, Aspoas in nomination.
MATCH: ASSUMPTIVE nearest<=25m matching Fifteenth Ave sequence: chosen d3070360 v4 score33.9 dist6.1m area217m2, between McLaren (1602) and Hester (1622) point-in footprints, consistent with 1610 address order. Rejected 625b9018 (Hester, point-in for 94001365) and 0f6386d5 (McLaren) — duplicate-claim grouping resolved by address sequence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, W=15.0m D=18.5m center offset CU=-1.3 CV=-2.1. Front north +v; main block north, rear ells south demoted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001366"; NAME='Asposas, James, House'; GERS="d3070360-5117-4683-b891-5fcba5c5ae08"
ANG=0; EAVE=6.6; TOTAL=9.6; W=15.0; D=18.5; CU=-1.3; CV=-2.1
WALL=[0.83, 0.79, 0.69, 1]; ROOF=[0.45, 0.3, 0.24, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="clapboard"
ANCHOR=(-117.008813070,46.404837390)
FOOTPRINTS=[
 {'gersId': 'd3070360-5117-4683-b891-5fcba5c5ae08', 'version': 4, 'outline': [[-117.0087316, 46.4048336], [-117.008745, 46.4048336], [-117.0087446, 46.4048873], [-117.0087928, 46.4048874], [-117.0087927, 46.4049022], [-117.0089268, 46.4049027], [-117.0089274, 46.4048287], [-117.0088684, 46.4048285], [-117.0088691, 46.4047352], [-117.0087323, 46.4047347], [-117.0087316, 46.4048336]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000461cfc0e8f405dc036296096d13347403a4030478f405dc036296096d133474010c182458f405dc06a08d858d33347402d1cad0f90405dc0ffc7ae59d333474063bc410f90405dc00b8ad5d5d3334740b583b64192405dc0f34707dad333474074c23a4492405dc0b97d456dd1334740f1fdc34c91405dc08ffe976bd13347407a9cb34f91405dc01fc5ef5cce334740cfbaeb118f405dc03707be58ce334740461cfc0e8f405dc036296096d1334740",-117.008813070,46.404837390)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=CU,CV+2.5
    def _plain(seg,t,w,h0,h1,kind='rect',mat=None):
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
            if kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
                if w>1.45:
                    for f in (-1/6,1/6):
                        if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                        else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:  # diagonal facet: solid plain quads, trim behind
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    s.walls(u0,u1,CV-2.0,v1,0,EAVE)
    s.roof_gable(u0,u1,CV-2.0,v1,EAVE,TOTAL,axis='v',over=0.45)
    s.roof_gable(CU-3.7,CU+3.7,CV+1.8,v1,EAVE-0.6,TOTAL-1.15,axis='u',over=0.3)  # stage-5: cross-gable no longer dominates
    for a,b in ((u0+0.5,CU-0.4),(CU+0.4,u1-0.5)):
     s.walls(a,b,v0,CV-1.7,0,3.4); s.roof_hip(a,b,v0,CV-1.7,3.4,5.0,1.6,over=0.3)
    s.win(FN,0.45,1.15,0.85,3.2,'door')
    for t in (0.16,0.7,0.89): s.win(FN,t,1.0,1.5,3.3); s.win(FN,t,1.0,4.4,6.1)
    s.win(FN,0.45,1.25,6.85,8.45,'arch')  # Palladian centre seated in north gable
    for t in (0.345,0.555): s.win(FN,t,0.5,6.85,7.95)
    for vv in (CV+0.5,CV+4.0):  # stage-5: side windows on main-block faces only
     s.win(((u1,vv-0.7),(u1,vv+0.7)),0.5,1.05,1.5,3.3); s.win(((u1,vv-0.7),(u1,vv+0.7)),0.5,1.0,4.4,6.1)
     s.win(((u0,vv+0.7),(u0,vv-0.7)),0.5,1.0,1.5,3.3); s.win(((u0,vv+0.7),(u0,vv-0.7)),0.5,1.0,4.4,6.1)
    s.roof_shed_v(u0-0.1,CU+2.4,v1,v1+2.0,3.95,3.55,over=0.18)
    s.roof_shed_u(u0-2.0,u0,CV+2.2,v1+2.0,3.55,3.95,over=0.18)
    for uu in (u0+0.3,CU-2.4,CU-0.1,CU+2.2): s.column(uu,v1+1.8,0.55,3.6,0.11)
    for vv in (CV+3.2,CV+6.2): s.column(u0-1.8,vv,0.55,3.6,0.11)
    s.rail(((u0,v1+1.95),(CU+2.35,v1+1.95)),0.6,1.45,n=11)
    s.pyramid(CU-0.85,v1+1.0,1.5,1.0,3.95,4.85,mat='roof')
    s.brackets(((CU-3.7,v1),(CU+3.7,v1)),EAVE-0.15,n=8)  # seated under front eave only
    # stage-5: porch pediment trim + six seated Tuscan columns + fascia
    s.box(CU-2.35,CU+0.65,v1+1.82,v1+2.02,3.55,3.85,mat='trim')
    for uu in (u0+0.3,CU-2.4,CU-0.85,CU+0.7,CU+2.2): s.cyl(uu,v1+1.8,0.14,0.55,3.6,mat='trim')
    s.cyl(u0-1.8,CV+4.7,0.14,0.55,3.6,mat='trim')
    s.band(u0,u1,CV-2.0,v1,0,0.8,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
