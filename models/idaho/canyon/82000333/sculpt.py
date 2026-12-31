#!/usr/bin/env python3
"""St. Paul's Rectory and Sisters' House (82000333), 810 15th Ave., S., Nampa, Idaho.
Evidence (Section 7 read, Photos viewed): originally simple 33x45ft rectangle two stories stucco front-facing gable double-level bungalow pitch, rectangular addition right side matching, connector left rear to church north, facade three narrow bays flanking single 6-over-1 sash each level, central entrance steps raked parapets outset gabled porch solid walls Tudor-arch opening multi-pane door sidelights, above porch small square nine-light, round-arched segmented keystoned attic light, rear kitchen/sleeping porches. Photo view from northwest.
MATCH: point-in merged complex strip score90 area898m2 46m long; documented 10x13.7m rectory inset near NRHP point v3..17, remainder demoted. Front NW.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -132deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000333"; NAME="St. Paul's Rectory and Sisters' House"; GERS="2b240042-798a-4c8c-a6d3-efea269c7940"
ANG=-132; EAVE=6.4; TOTAL=9.8
WALL=[0.80, 0.72, 0.54, 1]; ROOF=[0.4, 0.32, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stucco"
CENTER=(0, 10)
ANCHOR=(-116.563463500,43.570976000)
FOOTPRINTS=[
 {'gersId': '2b240042-798a-4c8c-a6d3-efea269c7940', 'version': 2, 'outline': [[-116.563116, 43.570852], [-116.563545, 43.571132], [-116.563587, 43.571098], [-116.56356, 43.57108], [-116.563687, 43.570978], [-116.563286, 43.570716], [-116.563116, 43.570852]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000adf6b0170a245dc0986da7ad11c94540c2340c1f11245dc07bd976da1ac94540d95c35cf11245dc0cf6740bd19c945405c55f65d11245dc029b3412619c945408b8ba37213245dc0245e9ece15c94540dc12b9e00c245dc0e7a6cd380dc94540adf6b0170a245dc0986da7ad11c94540",-116.563463500,43.570976000)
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
    s.walls(-4,8,17,24,0,1.1,mat='roof'); s.box(-4.2,8.2,16.8,24.2,1.1,1.35,mat='roof')   # demoted slabs, shrunk+lowered
    s.walls(-4,8,-8,3,0,1.1,mat='roof'); s.box(-4.2,8.2,-8.2,3.2,1.1,1.35,mat='roof')
    s.walls(-5,5,3,16.7,0,EAVE); s.roof_gable(-5,5,3,16.7,EAVE,TOTAL,axis='v',over=0.5)      # 10x13.7m rectory
    s.walls(5,9.5,5,14,0,5.2); s.roof_gable(5,9.5,5,14,5.2,7.2,axis='v',over=0.35)           # right addition
    s.walls(-2.2,2.2,0.6,3,0,3.6); s.roof_gable(-2.2,2.2,0.6,3,3.6,5.0,axis='v',over=0.3)     # porch
    s.box(-5,9.5,3,16.7,0,0.65,mat='trim')
def build_openings(s):
    F=((-5,3),(5,3))
    for t in (0.18,0.82):
        s.win(F,t,1.15,1.25,3.15,'rect',bars=2); s.win(F,t,1.15,4.05,5.85,'rect',bars=2)
    s.win(F,0.5,0.95,4.55,5.5,'rect',bars=2); s.win(F,0.5,0.95,7.3,8.5,'arch')
    s.win(((-2.2,0.6),(2.2,0.6)),0.5,1.9,0.65,3.35,'arch')
    for seg in (((-5,16.7),(-5,3)),((9.5,5),(9.5,14))):
        for t in (0.3,0.65): s.win(seg,t,1.1,1.4,3.2,'rect',bars=1)
def build_refinement(s):
    s.band(-5,5,3,16.7,3.45,3.68,mat='trim',off=0.1)
    s.steps(((-2.2,0.6),(2.2,0.6)),0.5,w=3.0,top=0.65,n=4)
    s.chimney(2.5,13,7.8,9.8,w=0.8)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
