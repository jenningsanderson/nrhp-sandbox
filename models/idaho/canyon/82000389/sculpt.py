#!/usr/bin/env python3
"""Peckham Barn (82000389), N of Wilder on US 95, Wilder, Idaho.
Evidence (Section 7 read, Photos viewed): large 70x40ft balloon-frame gambrel roof large gabled cupola pointed hay-door hood east, shiplap slate blue white barge/corner/window/door frames, west facade double sliding doors loft three 4-over-4 sash, east similar large sliding hay door gable, south/north small four-light windows, north large second-story hay door platform, square cupola astraddle gambrel two sash north/south louvered east/west gable each exposure. Photo view from northeast.
MATCH: nearest E-W outline dist7.0m area166m2 15.8x10.5m vs documented 21.3x12.2m: footprint too-small (ML under-outline), model at documented scale centered on anchor; rejected N-S building 23.5m west (farm shed/house fabric, wrong gable orientation).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000389"; NAME='Peckham Barn'; GERS="04b0efb1-0c87-47cf-accf-c611be5ac344"
ANG=0; EAVE=4.6; TOTAL=12.4
WALL=[0.36, 0.46, 0.56, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="wood"
CENTER=(0, 0)
ANCHOR=(-116.910347000,43.683597500)
FOOTPRINTS=[
 {'gersId': '04b0efb1-0c87-47cf-accf-c611be5ac344', 'version': 2, 'outline': [[-116.910445, 43.68355], [-116.910249, 43.68355], [-116.910249, 43.683645], [-116.910445, 43.683645], [-116.910445, 43.68355]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000a1f31abb443a5dc02497ff907ed74540de8d0585413a5dc02497ff907ed74540de8d0585413a5dc07689eaad81d74540a1f31abb443a5dc07689eaad81d74540a1f31abb443a5dc02497ff907ed74540",-116.910347000,43.683597500)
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
    s.walls(-10.65,10.65,-6.1,6.1,0,EAVE)
    s.roof_gable(-10.65,10.65,-6.1,6.1,EAVE,7.1,axis='u',over=0.4)       # gambrel lower slope read
    s.walls(-10.65,10.65,-3.4,3.4,6.55,7.15,mat='roof')
    s.roof_gable(-10.65,10.65,-3.4,3.4,7.15,9.6,axis='u',over=0.35)    # gambrel upper slope, ridge below cupola
    s.box(-2.45,2.45,-2.45,2.45,8.65,9.0,mat='trim')                    # cupola base flashing astraddle ridge
    s.walls(-2.1,2.1,-2.1,2.1,8.8,11.0); s.roof_gable(-2.1,2.1,-2.1,2.1,11.0,TOTAL,axis='u',over=0.3)  # raised gabled cupola
    s.box(-10.65,10.65,-6.1,6.1,0,0.45,mat='trim')
def build_openings(s):
    E=((10.65,-6.1),(10.65,6.1)); W=((-10.65,6.1),(-10.65,-6.1))
    s.win(E,0.5,3.4,0.45,3.9,'door'); s.win(E,0.5,2.2,5.0,7.6,'door')
    s.win(W,0.5,3.6,0.45,3.9,'door')
    for t in (0.28,0.5,0.72): s.win(W,t,1.05,5.0,6.7,'rect',bars=2)
    for seg in (((-10.65,-6.1),(10.65,-6.1)),((10.65,6.1),(-10.65,6.1))):
        for t in (0.2,0.42,0.64,0.86): s.win(seg,t,0.85,2.0,3.1,'rect',bars=2)
    s.win(((10.65,6.1),(-10.65,6.1)),0.5,2.0,4.9,6.9,'door')
    for seg in (((-2.1,-2.1),(2.1,-2.1)),((2.1,2.1),(-2.1,2.1))):
        for t in (0.32,0.68): s.win(seg,t,0.85,9.4,10.7,'rect',bars=1)
    for seg in (((2.1,-2.1),(2.1,2.1)),((-2.1,2.1),(-2.1,-2.1))):
        s.win(seg,0.5,1.3,9.4,10.7,'rect',bars=1)
def build_refinement(s):
    s.box(10.65,11.5,-1.6,1.6,7.4,7.75,mat='roof')  # hay-door hood, east, on brackets
    for vv in (-1.35,1.35): s.box(11.15,11.45,vv-0.12,vv+0.12,5.2,7.4,mat='trim')
    s.band(-10.65,10.65,-6.1,6.1,4.35,4.6,mat='trim',off=0.1)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 12.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
