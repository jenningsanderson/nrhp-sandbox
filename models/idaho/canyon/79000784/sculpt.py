#!/usr/bin/env python3
"""Caldwell Carnegie Library (79000784), 1101 Cleveland Blvd., Caldwell, Idaho.
Evidence (Section 7 read, Photos viewed): one-story brick Renaissance Revival, raised foundation, three windows each side of centered Doric portico, parapeted pediments over porch and central bay, compound round arch, sandstone plaque/disc 1913, double-hung sash with mullions, low brick parapet with metal cornice, rectangular shape with rear T addition, 1929 portico, 1950 rear basement addition barely visible. Photo view of front from south.
MATCH: point-in-footprint score90 dist0 area408m2, 25.4x22.3m T-ish outline fits rectangular block + rear T; rejected Caldwell Public Library 155m away (modern library).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -43deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000784"; NAME='Caldwell Carnegie Library'; GERS="fe3552af-bc58-4fc6-a271-726384889251"
ANG=-43; EAVE=5.4; TOTAL=6.8
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(-1, 0)
ANCHOR=(-116.686064008,43.662181575)
FOOTPRINTS=[
 {'gersId': 'fe3552af-bc58-4fc6-a271-726384889251', 'version': 2, 'outline': [[-116.6861498, 43.6622243], [-116.6862134, 43.6622667], [-116.6862924, 43.6622048], [-116.6860976, 43.6620747], [-116.6860462, 43.662115], [-116.686026, 43.6621015], [-116.6860079, 43.6621156], [-116.6859921, 43.662105], [-116.685873, 43.6621984], [-116.6859723, 43.6622647], [-116.6860147, 43.6622314], [-116.6860827, 43.6622768], [-116.6861498, 43.6622243]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000000bcad9e0e92b5dc0e98e0fc4c3d44540edc49bebea2b5dc06cddbc27c5d44540935ff536ec2b5dc08aa07b20c3d445404d77e805e92b5dc0270120ddbed44540e322522ee82b5dc074982f2fc0d445402a8d98d9e72b5dc0f790f0bdbfd445400dd3ad8de72b5dc0f1153834c0d445401fb4684be72b5dc050c24cdbbfd44540670dde57e52b5dc055bbcbeac2d44540909d5cf8e62b5dc0cbe5f516c5d44540d14433aae72b5dc031b19effc3d445407db669c7e82b5dc02473767cc5d445400bcad9e0e92b5dc0e98e0fc4c3d44540",-116.686064008,43.662181575)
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
    s.walls(-11,9,-7,5,0,EAVE)                      # main rectangular block
    s.walls(-4,4,5,11.5,0,EAVE-0.4)                 # rear T stack addition
    s.box(-11.2,9.2,-7.2,5.2,EAVE,EAVE+0.45,mat='roof')
    s.box(-4.2,4.2,4.8,11.7,EAVE-0.4,EAVE,mat='roof')
    s.walls(-3.4,1.4,-9.2,-7,0,4.6)                 # 1929 portico volume
    s.box(-3.7,1.7,-9.5,-6.8,4.6,5.0,mat='trim')
    pediment(s,-3.7,1.7,-9.4,5.0,TOTAL-0.6)
    pediment(s,-4.5,2.5,-7.15,EAVE+0.4,TOTAL)       # central-bay parapet pediment
    s.box(-11,9,-7,5,0,0.8,mat='trim')              # raised foundation
def build_openings(s):
    F=((-11,-7),(9,-7))
    for t in (0.10,0.22,0.34,0.66,0.78,0.90): s.win(F,t,1.3,1.7,4.3,'rect',bars=2)
    s.win(((-3.4,-9.2),(1.4,-9.2)),0.5,1.8,0.8,3.6,'arch')
    for seg in (((9,-7),(9,5)),((-11,5),(-11,-7))):
        for t in (0.3,0.65): s.win(seg,t,1.3,1.7,4.3,'rect',bars=2)
    for t in (0.3,0.7): s.win(((4,5),(4,11.5)),t,1.1,1.8,4.0,'rect',bars=1)
def build_refinement(s):
    for u in (-3.1,1.1): s.column(u,-9.0,0.8,4.6,r=0.22)
    s.band(-11,9,-7,5,EAVE-0.35,EAVE,mat='trim',off=0.14)
    s.win(((-3.4,-7),(1.4,-7)),0.5,1.0,4.7,5.7,'disc')
    s.steps(((-3.4,-9.2),(1.4,-9.2)),0.5,w=3.0,top=0.8,n=4)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 6.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
