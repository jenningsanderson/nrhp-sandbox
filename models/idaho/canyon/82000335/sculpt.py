#!/usr/bin/env python3
"""Steunenberg, A. K., House (82000335), 409 N. Kimball, Caldwell, Idaho.
Evidence (Section 7 read, Photos viewed): two-story Georgian Revival monumental pedimented porticos two streets corner lot, full two-story cross-gabled large pedimented gables three directions, two-story round tower right front corner balustrade circular top, open colonnaded two-story porch tower to bay left side, Tuscan porticos plain entablature scroll modillions, shaped shingle gables oxeye front/right sash left, tower plain sash first floor geometric pane panels, entrance right of center, two-story three-sided bay left of entrance, narrow clapboards, rear additions. Photo view from south.
MATCH: nearest complex outline dist8.6m score31.4 area358m2 30.7x18.3m fits large corner house + porticos; rejected SE neighbors.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -41deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000335"; NAME='Steunenberg, A. K., House'; GERS="20de0e35-eae6-4e73-8983-7e6e502a8efe"
ANG=-41; EAVE=7.4; TOTAL=11.2
WALL=[0.92, 0.89, 0.82, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="wood"
CENTER=(1, 0)
ANCHOR=(-116.683986531,43.669254956)
FOOTPRINTS=[
 {'gersId': '20de0e35-eae6-4e73-8983-7e6e502a8efe', 'version': 2, 'outline': [[-116.6839616, 43.6693384], [-116.6840071, 43.6693673], [-116.6840292, 43.6693491], [-116.684048, 43.6693611], [-116.6840633, 43.6693485], [-116.684087, 43.6693636], [-116.6841548, 43.6693079], [-116.6840521, 43.6692426], [-116.6840979, 43.6692049], [-116.6839487, 43.66911], [-116.6839277, 43.6691273], [-116.6838924, 43.6691048], [-116.6838182, 43.6691659], [-116.6838521, 43.6691874], [-116.6838396, 43.6691977], [-116.6840048, 43.6693028], [-116.6839616, 43.6693384]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001100000012eedf06c62b5dc07efa74e1acd54540d62eb7c5c62b5dc08341e3d3add5454094e06822c72b5dc0b30d373badd545403b394371c72b5dc078dbe09fadd5454035796fb1c72b5dc036902e36add545409a27d714c82b5dc00091d9b4add54540b1d93631c92b5dc02bba9ae1abd54540a6907582c72b5dc0850bd4bda9d54540c9f08e42c82b5dc056e99381a8d5454012a9c4d0c52b5dc09ab67f65a5d545400615b078c52b5dc02e2e9ff6a5d54540e9fea0e4c42b5dc05ecce039a5d54540375a69adc32b5dc0990c6c3aa7d545404233993bc42b5dc098f2c6eea7d545406c6d2b07c42b5dc07a072e45a8d54540a69311bcc62b5dc0848fd2b6abd5454012eedf06c62b5dc07efa74e1acd54540",-116.683986531,43.669254956)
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
    s.walls(-12,12,-6,9,0,EAVE)
    s.roof_gable(-12,12,-6,9,EAVE,TOTAL,axis='u',over=0.45)
    s.roof_gable(-4,6,-8,9,EAVE-0.3,TOTAL-0.4,axis='v',over=0.4)
    s.cyl(11.5,-6.5,2.7,0,8.6,mat='wall',seg=16); s.cyl(11.5,-6.5,2.85,8.6,8.85,mat='trim',seg=16)  # round tower, flat top
    s.box(-12.4,9.4,-10.0,-5.7,7.0,7.45,mat='trim')                     # open front portico entablature
    s.box(-12,9,-9.6,-6,3.85,4.05,mat='trim')                           # two-story porch balcony slab
    pediment(s,-6,6,-9.9,7.45,9.5)
    s.box(11.8,15.4,-6.4,7.4,7.0,7.45,mat='trim')                          # open side portico entablature
    s.box(12,15,-6,7,3.85,4.05,mat='trim')
    s.prism([(-7,-6),(-2,-6),(-3,-8.2),(-6,-8.2)],0,6.6,mat='wall',cap='roof')                        # 3-sided bay
    s.box(-12,12,-9.6,9,0,0.6,mat='trim'); s.box(12,15,-6,7,0,0.6,mat='trim')
def build_openings(s):
    F=((-12,-6),(12,-6))
    for t in (0.14,0.30,0.62,0.78):
        s.win(F,t,1.25,1.15,3.5,'rect',bars=1); s.win(F,t,1.25,4.35,6.65,'rect',bars=1)
    s.win(F,0.52,1.5,0.6,3.4,'door'); s.win(F,0.5,0.95,8.4,9.35,'disc')
    s.win(((-6,-8.2),(-3,-8.2)),0.5,1.5,1.15,3.5,'rect',bars=1)
    s.win(((-6,-8.2),(-3,-8.2)),0.5,1.5,4.35,6.4,'rect',bars=1)
    for seg in (((12,-6),(12,9)),((-12,9),(-12,-6))):
        for t in (0.3,0.62): s.win(seg,t,1.2,4.35,6.65,'rect',bars=1)
    s.win(((9.2,-8.6),(11,-9.2)),0.5,1.0,1.2,3.5,'rect',bars=1)
    s.win(((9.2,-8.6),(11,-9.2)),0.5,1.0,4.5,6.8,'rect',bars=1)
def build_refinement(s):
    for uu in (-11,-7,-3,1,5,8.6): s.column(uu,-9.35,0.6,7.0,r=0.24)
    for vv in (-4,0,4,6.6): s.column(15.1,vv,0.6,7.0,r=0.24)
    # Tower balustrade: balusters + segmented top rail, no umbrella cap.
    import math as _m
    _pts=[(11.5+2.55*_m.cos(_m.radians(a)),-6.5+2.55*_m.sin(_m.radians(a))) for a in range(0,360,30)]
    for _p in _pts: s.column(_p[0],_p[1],8.85,9.7,r=0.06)
    for _i in range(len(_pts)): s.seg(_pts[_i],_pts[(_i+1)%len(_pts)],9.62,9.82,mat='trim')
    s.win(((12,-6),(12,9)),0.5,0.95,8.3,9.25,'disc')                   # side gable oxeye
    s.band(-12,12,-6,9,3.85,4.1,mat='trim',off=0.1)
    s.chimney(-8,4,8.6,11.2,w=0.9)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
