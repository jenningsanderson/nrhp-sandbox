#!/usr/bin/env python3
"""Sacred Hearts of Jesus and Mary Church (82000334), 608 7th St., Parma, Idaho.
Evidence (Section 7 read, Photos viewed): frame bungalow church 26x50ft rectangle, steepled belfry crossed gables set back on ridge near apex front-facing gable, outset enclosed gabled porch, gables figure-four brackets, exposed rafters, openings pointed-arched lancet sash four bays sides, secondary entrance left rear, square shingle flared base shiplap to eaves shingle belfry/tall tent steeple cross, concrete foundation stoop. Photo view from west-northwest.
MATCH: nearest outline dist3.0m area293m2 vs documented 121m2 church; historic 15.2x7.9m inset in north part of merged outline, south addition demoted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000334"; NAME='Sacred Hearts of Jesus and Mary Church'; GERS="e559f04a-a6f0-442d-8d67-d1f902b9cbff"
ANG=0; EAVE=4.2; TOTAL=13.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="wood"
CENTER=(3, 6)
ANCHOR=(-116.938148429,43.787456214)
FOOTPRINTS=[
 {'gersId': 'e559f04a-a6f0-442d-8d67-d1f902b9cbff', 'version': 4, 'outline': [[-116.9382336, 43.7873999], [-116.9382331, 43.7873669], [-116.9381188, 43.7873678], [-116.9381193, 43.7874053], [-116.9380781, 43.7874056], [-116.9380789, 43.7874637], [-116.9380333, 43.787464], [-116.9380341, 43.7875221], [-116.9380807, 43.7875217], [-116.9380813, 43.7875617], [-116.9382358, 43.7875606], [-116.9382346, 43.7874741], [-116.9382587, 43.7874739], [-116.9382577, 43.7873997], [-116.9382336, 43.7873999]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f0000008900f1040c3c5dc0d4af1985c9e445409521d8020c3c5dc0f9b94670c8e44540d1706f230a3c5dc03476d377c8e44540c54f88250a3c5dc03a1966b2c9e445400126ba78093c5dc0f857eab4c9e445405424157c093c5dc0c2244b9ccbe44540c683d2bc083c5dc08063cf9ecbe4454019822dc0083c5dc049303086cde4454090e0a183093c5dc0f631d582cde445404e1f2686093c5dc0848a60d2cee44540ee3b2b0e0c3c5dc01f4f26c9cee4454071be22090c3c5dc038f988f3cbe4454000ec376e0c3c5dc00f7adbf1cbe44540172e066a0c3c5dc0ab306c83c9e445408900f1040c3c5dc0d4af1985c9e44540",-116.938148429,43.787456214)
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
    s.walls(-4,6,-5,1.5,0,1.0,mat='roof'); s.box(-4.2,6.2,-5.2,1.7,1.0,1.25,mat='roof')    # demoted south addition, shrunk+lowered
    s.walls(-4.5,10.7,2.2,10.1,0,EAVE); s.roof_gable(-4.5,10.7,2.2,10.1,EAVE,7.6,axis='u',over=0.5)  # nave, moderate pitch
    s.walls(-7.2,-4.5,3.6,8.7,0,3.5); s.roof_gable(-7.2,-4.5,3.6,8.7,3.5,5.1,axis='u',over=0.35)      # porch
    s.box(-3.9,-0.3,4.4,7.9,5.6,6.1,mat='trim')                       # flared belfry base seated on ridge
    s.walls(-3.6,-0.6,4.7,7.6,5.8,9.4); s.cone(-2.1,6.15,2.2,9.4,12.6,mat='roof',seg=4)               # tall belfry + tent steeple
    s.box(-7.2,10.7,2.2,10.1,0,0.55,mat='trim')
def build_openings(s):
    s.win(((-7.2,3.6),(-7.2,8.7)),0.5,1.9,0.55,3.1,'door')
    s.win(((-4.5,2.2),(-4.5,10.1)),0.5,1.1,4.7,6.2,'gothic')
    for seg in (((-4.5,2.2),(10.7,2.2)),((10.7,10.1),(-4.5,10.1))):
        for t in (0.18,0.42,0.66,0.88): s.win(seg,t,1.05,1.35,3.75,'gothic')
    for seg in (((-3.6,4.7),(-0.6,4.7)),((-0.6,7.6),(-3.6,7.6)),((-3.6,7.6),(-3.6,4.7))):
        s.win(seg,0.5,1.1,7.3,9.0,'gothic')
def build_refinement(s):
    s.box(-2.22,-1.98,6.03,6.27,12.6,13.4,mat='trim'); s.box(-2.55,-1.65,6.03,6.27,13.05,13.25,mat='trim')
    s.brackets(((-4.5,2.2),(10.7,2.2)),4.05,n=10); s.brackets(((10.7,10.1),(-4.5,10.1)),4.05,n=10)
    s.steps(((-7.2,3.6),(-7.2,8.7)),0.5,w=2.6,top=0.55,n=3)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 13.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
