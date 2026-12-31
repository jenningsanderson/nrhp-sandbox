#!/usr/bin/env python3
"""Wyatt, W. R. and Louisa E., House (94001362), 1524 Eighteenth Ave., Lewiston, Idaho.
Evidence read/viewed: Two-story frame clapboard, side-gable roof with broad lower-ridge gable center front (north), cornice returns, patterned shingles in gables, one-story rear ell ridge perpendicular, stone foundation, wood shingle roof, 1/1 sash, tripartite + fixed window north, fixed round-head windows east/west gable ends, wrap-around porch across front and NE corner with Doric columns. Photo: front gable two upper windows, porch below.
MATCH: Chosen f330ecb7 v4 score90 point-in-footprint area143m2. Rejected e9682bc3 neighbor 14m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, W=9.1m D=15.8m center offset CU=0 CV=0. Front north +v; main block north, rear ell south demoted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001362"; NAME='Wyatt, W. R. and Louisa E., House'; GERS="f330ecb7-2e68-4f89-9ca3-4eabb8375766"
ANG=0; EAVE=6.3; TOTAL=9.0; W=9.1; D=15.8; CU=0; CV=0
WALL=[0.85, 0.81, 0.71, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="clapboard"
ANCHOR=(-117.009781150,46.401744925)
FOOTPRINTS=[
 {'gersId': 'f330ecb7-2e68-4f89-9ca3-4eabb8375766', 'version': 4, 'outline': [[-117.0097184, 46.401815], [-117.0098363, 46.401818], [-117.0098439, 46.4016748], [-117.009726, 46.4016719], [-117.0097184, 46.401815]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d88aec399f405dc0680586ac6e33474013b46e28a1405dc0d978b0c56e3347402b244f48a1405dc04dd070146a334740f0facc599f405dc0701c1dfc69334740d88aec399f405dc0680586ac6e334740",-117.009781150,46.401744925)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=CU,CV+3.0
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
    s.walls(u0,u1,CV-1.5,v1,0,EAVE)
    s.roof_gable(u0,u1,CV-1.5,v1,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(CU-3.6,CU+3.6,CV+2.0,v1,EAVE-0.4,TOTAL-1.1,sides='EW')  # stage-5: broader central front gable
    s.roof_gable(CU-3.6,CU+3.6,CV+2.0,v1,EAVE-0.4,TOTAL-1.1,axis='v',over=0.35)
    s.walls(CU-3.0,CU+3.4,v0,CV-1.2,0,3.3)
    s.roof_gable(CU-3.0,CU+3.4,v0,CV-1.2,3.3,5.2,axis='v',over=0.3)
    s.win(FN,0.62,1.1,0.55,2.95,'door')
    for du in (-0.75,0,0.75): s.win(((CU-1.8+du-0.35,v1),(CU-1.8+du+0.35,v1)),0.5,0.55,1.3,3.0)  # tripartite north
    s.win(FN,0.85,0.9,1.3,3.0)
    for t in (0.38,0.62): s.win(FN,t,0.95,4.5,6.2)
    # stage-5: round-heads seated at gable apex (v=CV+3.2), inside roof slope
    s.win(((u1,CV+2.4),(u1,CV+4.0)),0.5,0.8,6.65,7.85,'arch'); s.win(((u0,CV+4.0),(u0,CV+2.4)),0.5,0.8,6.65,7.85,'arch')
    for t in (0.45,0.7): s.win(FE,t,0.95,1.3,3.0); s.win(FW,t,0.95,1.3,3.0)
    s.roof_shed_v(u0-0.1,u1+1.7,v1,v1+1.9,3.75,3.4,over=0.16)
    for uu in (u0+0.3,CU-1.4,CU+1.4,u1+1.45): s.column(uu,v1+1.7,0.45,3.45,0.11)
    s.column(u1+1.45,CV+5.2,0.45,3.45,0.11)
    s.rail(((u0,v1+1.85),(u1+1.6,v1+1.85)),0.5,1.35,n=12)
    s.band(u0,u1,CV-1.5,v1,0,0.5,mat='trim',off=0.06)
    s.chimney(CU+2.6,CV+0.5,6.0,9.5,0.75)
    # stage-5: patterned-shingle gable band, porch fascia + seated columns
    s.box(CU-3.6,CU+3.6,v1-0.05,v1+0.14,EAVE-0.55,EAVE-0.25,mat='trim')
    s.box(u0-0.1,u1+1.7,v1+1.78,v1+1.95,3.32,3.62,mat='trim')
    for uu in (u0+0.3,CU-1.4,CU+1.4,u1+1.45): s.cyl(uu,v1+1.7,0.13,0.45,3.4,mat='trim')
    s.cyl(u1+1.45,CV+5.2,0.13,0.45,3.4,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 9.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
