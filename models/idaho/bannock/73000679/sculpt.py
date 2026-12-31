#!/usr/bin/env python3
"""Pocatello Carnegie Library (73000679), 105 S. Garfield Ave., Pocatello, Idaho.
Evidence read/viewed: 1907 Carnegie, small Palladian villa, cruciform plan, raised basement (2ft below sidewalk), pedimented gable endings, beige pressed brick, light sandstone trim, hipped roof slightly above gabled cross arms, paired brick pilasters flank arched entry and large rectangular windows, stone triglyphs in narrow frieze, 'Public Library' letters entry facade (lettering not modelled), 14ft reading/stack ceilings, two-story effect. Photo: arched entry, pediments, pilasters. Modern Marshall addition/atrium south connects historic block.
MATCH: ASSUMPTIVE merged footprint: chosen fedc3551 v2 score32.8 dist20.5m area1831m2 named 'Marshall Public Library' — historic Carnegie is incorporated in that complex (105/113 S Garfield), name/address convergence. Rejected 4462d75f (727m2 west across Garfield, nearer but unnamed/different parcel) and 8239583d (246m2 NE neighbor). Historic cruciform block inset at NW/NE end of merged outline; modern addition demoted/not modelled at full scale.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 130.2deg, W=65.6m D=34.0m center offset CU=-4.6 CV=1.2. Inset historic block center u=+19,v=-5 in footprint frame; front NE -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000679"; NAME='Pocatello Carnegie Library'; GERS="fedc3551-13de-406e-bc34-6f56b1536925"
ANG=130.2; EAVE=8.6; TOTAL=11.2; W=65.6; D=34.0; CU=-4.6; CV=1.2
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.452717817,42.860319933)
FOOTPRINTS=[
 {'gersId': 'fedc3551-13de-406e-bc34-6f56b1536925', 'version': 2, 'outline': [[-112.4527925, 42.8606067], [-112.4529188, 42.860529], [-112.4527664, 42.8603959], [-112.4529603, 42.8602765], [-112.4525945, 42.8599572], [-112.4522744, 42.8601543], [-112.4527925, 42.8606067]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f1d7648dfa1c5cc0f79b3f5c286e4540976f229ffc1c5cc03a2174d0256e4540922eec1ffa1c5cc0660eee73216e4540bab8324dfd1c5cc03882548a1d6e45405ef6eb4ef71c5cc0d8fad813136e45405a345310f21c5cc0c3013e89196e4540f1d7648dfa1c5cc0f79b3f5c286e4540",-112.452717817,42.860319933)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=CU+19,CV-5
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
    # stage-5: demoted modern addition low mass in merged outline, gap/atrium
    # band, so historic cruciform block reads inset and rooted on its plinth
    s.walls(CU-27,CU+8,CV-13,CV+13,0,2.8,mat='trim')
    s.box(CU-27.2,CU+8.2,CV-13.2,CV+13.2,2.8,3.1,mat='roof')
    s.box(CU+8.2,CU+10.6,CV-11,CV+1,0,3.8,mat='accent')
    s.box(CU+10.4,CU+27.6,CV-14.9,CV+4.9,0,0.55,mat='trim')
    s.walls(CU+11,CU+27,CV-12,CV+2,0,EAVE)
    s.roof_hip(CU+11,CU+27,CV-12,CV+2,EAVE,TOTAL,4.5,over=0.4)
    s.walls(CU+15.5,CU+22.5,CV-14.5,CV+4.5,0,EAVE-0.4)
    s.roof_gable(CU+15.5,CU+22.5,CV-14.5,CV+4.5,EAVE-0.4,TOTAL-0.5,axis='v',over=0.35)
    F=((CU+15.5,CV-14.5),(CU+22.5,CV-14.5))
    s.win(F,0.5,2.3,0.7,5.6,'arch')
    for uu in (CU+13.2,CU+24.8):
     s.win(((uu-1.1,CV-12),(uu+1.1,CV-12)),0.5,1.5,2.6,6.4)
     s.win(((uu-1.1,CV-12),(uu+1.1,CV-12)),0.5,1.3,0.7,2.1)
    for t in (0.3,0.55,0.8):
     s.win(((CU+27,CV-12),(CU+27,CV+2)),t,1.5,2.6,6.4)
     s.win(((CU+11,CV+2),(CU+11,CV-12)),t,1.5,2.6,6.4)
    for uu in (CU+15.7,CU+17.0,CU+21.0,CU+22.3): s.box(uu-0.28,uu+0.28,CV-14.75,CV-14.35,0.6,EAVE-0.4,mat='wall')
    s.band(CU+11,CU+27,CV-12,CV+2,EAVE-1.0,EAVE-0.45,mat='trim',off=0.12)
    s.band(CU+11,CU+27,CV-12,CV+2,2.25,2.55,mat='trim',off=0.09)
    s.steps(F,0.5,w=3.2,top=0.7,n=4)
    # stage-5: pediment trim + triglyph blocks + entry surround seated on front
    s.box(CU+15.3,CU+22.7,CV-14.85,CV-14.55,EAVE-1.15,EAVE-0.75,mat='trim')
    for uu in (CU+16.2,CU+17.8,CU+19.4,CU+21.0,CU+22.0): s.box(uu-0.22,uu+0.22,CV-14.9,CV-14.5,EAVE-1.7,EAVE-1.2,mat='trim')
    for uu in (CU+11.4,CU+14.6,CU+23.4,CU+26.6): s.box(uu-0.3,uu+0.3,CV-12.35,CV-11.95,0.55,EAVE-0.45,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 11.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
