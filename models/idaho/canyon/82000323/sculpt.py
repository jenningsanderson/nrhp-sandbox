#!/usr/bin/env python3
"""Dewey, E. H., Stores (82000323), 1013-15 1st. St., S., Nampa, Idaho.
Evidence (Section 7 read, Photos viewed): surviving First Street wing of L-shaped stores wrapping bank: 50ft frontage, 100ft deep, brick, stone-framed glass fronts, parapet wide low-peaked gable-like form between notches, stone cornice, frieze entablature on stylized Tuscan corner pilasters, mezzanine lights long band, two shopfronts symmetrical beveled inset centered entries glazed transomed doors, display windows stone bases. Photo view from north.
MATCH: nearest merged downtown outline dist2.6m area1772m2; documented wing 15.2x30.5m inset at NW/front corner u5..20 v-20..10, remainder of merged block demoted. Identity medium: merged outline also contains adjacent commercial/bank fabric.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 137deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000323"; NAME='Dewey, E. H., Stores'; GERS="574b820e-692d-42ba-a37e-2470747fea15"
ANG=137; EAVE=5.2; TOTAL=6.6
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(12, -5)
ANCHOR=(-116.561515833,43.579498833)
FOOTPRINTS=[
 {'gersId': '574b820e-692d-42ba-a37e-2470747fea15', 'version': 1, 'outline': [[-116.561751, 43.57941], [-116.561464, 43.579214], [-116.561075, 43.579513], [-116.56146, 43.579775], [-116.561721, 43.579574], [-116.561624, 43.579507], [-116.561751, 43.57941]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000b35f77baf3235dc0d97c5c1b2aca45406878b306ef235dc053b131af23ca45409be61da7e8235dc0ad4d637b2dca4540c780ecf5ee235dc0ea04341136ca45407e1ea33cf3235dc053ce177b2fca45408429caa5f1235dc0cb660e492dca4540b35f77baf3235dc0d97c5c1b2aca4540",-116.561515833,43.579498833)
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
    s.walls(-12,5,-10,8,0,1.1,mat='roof'); s.box(-12.2,5.2,-10.2,8.2,1.1,1.35,mat='roof')  # demoted merged remainder, shrunk+lowered
    s.walls(5,20,-20,10,0,EAVE)                                                             # 15x30m wing
    s.box(5.3,19.7,-19.7,9.7,EAVE,EAVE+0.35,mat='roof')
    pediment(s,7.5,17.5,-20.15,EAVE+0.3,TOTAL)                                               # low-peaked parapet
    s.box(5,20,-20,10,0,0.5,mat='trim')
def build_openings(s):
    F=((5,-20),(20,-20))
    for t in (0.27,0.73):
        s.win(F,t,5.6,0.55,3.4,'rect'); s.win(F,t,1.4,0.5,3.1,'door')
    s.win(F,0.5,13.5,3.75,4.55,'rect')                                                # mezzanine band
    for t in (0.3,0.6): s.win(((20,-20),(20,10)),t,1.2,2.2,4.2,'rect',bars=1)
def build_refinement(s):
    s.band(5,20,-20,10,4.75,5.15,mat='trim',off=0.18)
    for uu in (5.3,12.5,19.7): s.box(uu-0.35,uu+0.35,-20.35,-19.9,0.5,EAVE,mat='trim')
    s.box(5,20,-20.3,-19.95,3.45,3.7,mat='trim')
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 6.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
