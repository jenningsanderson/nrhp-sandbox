#!/usr/bin/env python3
"""Whitestone Hotel (80001292), 2nd Ave. and Main St., Lava Hot Springs, Idaho.
Evidence read/viewed: Two-story stone hotel corner lot, first story rusticated terminating pair belt courses, second smooth capped pair belt courses + corbeled cornice + parapet cast-stone crenellations, pair double-arched Main St openings (lobby window / theatre entrance) approximating arcade, flat-arched second windows with awnings in photo, keystoned arches, dentil brackets, short corner entrance wall, truncated-triangle roofline ornament, balcony door double-scroll lintel rectangular balcony on consoles (floor extant), semicircular fan-light panel over main entrance. Photo: long stone block, arched ground floor short front, crenellated parapet.
MATCH: Chosen 6588273a v2 score36.4 dist3.6m area349m2 margin over 28.2. Rejected 55d5c2fc neighbor 11.8m and cfb71a82 (Riverside vicinity block).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.2deg, W=9.8m D=35.6m center offset CU=0 CV=0. Long axis v; Main St short front -v, long side -u. Crenellations as small parapet blocks (documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001292"; NAME='Whitestone Hotel'; GERS="6588273a-6ac1-4077-bf9a-e3291a280ce7"
ANG=1.2; EAVE=8.0; TOTAL=9.1; W=9.8; D=35.6; CU=0; CV=0
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="ashlar"
ANCHOR=(-112.009320725,42.619500400)
FOOTPRINTS=[
 {'gersId': '6588273a-6ac1-4077-bf9a-e3291a280ce7', 'version': 2, 'outline': [[-112.0092655, 42.6196622], [-112.0093851, 42.6196604], [-112.009376, 42.6193386], [-112.0092563, 42.6193404], [-112.0092655, 42.6196622]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cade52ce97005cc0a1c84917514f45407664f6c399005cc02a503008514f45408257cb9d99005cc04113bc7c464f45400c72bca797005cc0b88bd58b464f4540cade52ce97005cc0a1c84917514f4540",-112.009320725,42.619500400)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=CU,CV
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
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0-0.28,u1+0.28,v0-0.28,v1+0.28,EAVE,TOTAL,mat='roof')  # stage-5: roof-coloured cap behind stone parapet
    s.box(u0+0.5,u1-0.5,v0+0.5,v1-0.5,TOTAL-0.2,TOTAL,mat='roof')
    for t in (0.28,0.72): s.win(FS,t,1.85,0.5,3.6,'arch')
    s.win(FS,0.5,1.25,0.35,3.3,'door')
    for t in (0.22,0.5,0.78): s.win(FS,t,1.15,4.9,7.2)
    for i in range(8):
     t=(i+0.5)/8; s.win(FW,t,1.05,4.9,7.2); s.win(FE,t,1.05,4.9,7.2)
    for i in range(6):  # stage-5: double-arched ground openings both long elevations
     vv=v0+(i+0.5)*D/6
     for dv in (-0.72,0.72):
      s.win(((u0,vv+dv+0.55),(u0,vv+dv-0.55)),0.5,0.95,0.65,3.55,'arch')
      s.win(((u1,vv+dv-0.55),(u1,vv+dv+0.55)),0.5,0.95,0.65,3.55,'arch')
    s.band(u0,u1,v0,v1,3.85,4.35,mat='trim',off=0.12)
    s.band(u0,u1,v0,v1,EAVE-0.85,EAVE-0.3,mat='trim',off=0.15)
    s.brackets(FS,EAVE-0.9,n=9); s.brackets(FW,EAVE-0.9,n=20)
    for i in range(18):
     vv=v0+0.7+i*(D-1.4)/17
     s.box(u0-0.32,u0+0.05,vv-0.32,vv+0.32,TOTAL,TOTAL+0.55,mat='wall')
     s.box(u1-0.05,u1+0.32,vv-0.32,vv+0.32,TOTAL,TOTAL+0.55,mat='wall')
    for i in range(6):
     uu=u0+0.7+i*(W-1.4)/5; s.box(uu-0.32,uu+0.32,v0-0.32,v0+0.05,TOTAL,TOTAL+0.55,mat='wall')
    s.pyramid(CU,v0+0.1,1.5,0.45,TOTAL,TOTAL+0.95,mat='wall')
    s.box(CU-1.5,CU+1.5,v0-1.05,v0,4.55,4.8,mat='trim')
    s.win(FS,0.5,1.5,3.55,4.45,'arch')  # semicircular fanlight over main entrance
    # stage-5: balcony consoles + rail, awnings over upper windows (photo)
    for du in (-1.1,0,1.1): s.box(CU+du-0.16,CU+du+0.16,v0-0.95,v0-0.1,4.05,4.58,mat='trim')
    s.rail(((CU-1.45,v0-1.0),(CU+1.45,v0-1.0)),4.8,5.6,n=9)
    for t in (0.22,0.5,0.78):
     uu=u0+t*W; s.box(uu-0.75,uu+0.75,v0-0.85,v0-0.02,7.28,7.48,mat='roof')
    for i in range(8):
     vv=v0+(i+0.5)*D/8; s.box(u0-0.85,u0-0.02,vv-0.75,vv+0.75,7.28,7.48,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 9.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
