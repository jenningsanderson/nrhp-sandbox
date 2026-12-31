#!/usr/bin/env python3
"""Roswell Grade School (82000331), ID 18 and Stephan Lane, Roswell, Idaho.
Evidence (Section 7 read, Photos viewed): one-story 139ft2in lateral block hip-and-ridge to Highway 18, red brick concrete trim wide base/sills/continuous lintel/geometric insets/parapet coping, originally minimally U-shaped, 1956 rear addition solid rear, main roof laterally ridged end wings front-back lower pitch, front exactly symmetrical low peaked parapet each end, entrances inside margins end bays, triple restroom windows beside doors flanking centered five large windows stepped cresting, doubled figure-four brackets hipped overdoors, large central windows waist base to lintel. Photo view from northeast.
MATCH: point-in rectangle score90 area1197m2 42.1x28.5m vs documented 42.4m frontage; rear addition included in rectangle.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000331"; NAME='Roswell Grade School'; GERS="5ff2156a-b35d-4b8e-891b-0c3fe38d1215"
ANG=180; EAVE=4.4; TOTAL=6.3
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(0, 0)
ANCHOR=(-116.961452000,43.748725750)
FOOTPRINTS=[
 {'gersId': '5ff2156a-b35d-4b8e-891b-0c3fe38d1215', 'version': 2, 'outline': [[-116.961715, 43.748853], [-116.961712, 43.748595], [-116.961189, 43.748599], [-116.961192, 43.748856], [-116.961715, 43.748853]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000a64412bd8c3d5dc07841446adadf4540ee0a7db08c3d5dc07d7901f6d1df45409911de1e843d5dc0be688f17d2df4540514b732b843d5dc0eab46e83dadf4540a64412bd8c3d5dc07841446adadf4540",-116.961452000,43.748725750)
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
    # Shallow U (stage 6): dominant lateral front block, lower front-back
    # end wings whose roofs stop at the front block (no donut ring), and the
    # auditorium/rear addition filling the back, leaving only a 3 m court
    # slot -- 'minimally U-shaped, rear essentially solid' per nomination.
    s.walls(-21,21,-14.2,4,0,EAVE)
    s.roof_hip(-21,21,-14.2,4,EAVE,TOTAL,6.0,over=0.55)               # lateral ridge, dominant
    for a,b in ((-21,-13),(13,21)):
        s.walls(a,b,4,14.2,0,EAVE-0.5)
        s.roof_gable(a,b,4.2,14.2,EAVE-0.5,5.4,axis='v',over=0.45,gable='roof')  # gable infill roof-coloured, no cream triangles on front hip    # lower end wing, front-back ridge
    s.walls(-13,13,7,14.2,0,3.6); s.box(-13.2,13.2,6.8,14.4,3.6,3.9,mat='roof')  # auditorium/rear addition
    s.box(-21,21,-14.2,4,0,0.95,mat='trim')
    s.box(-21,-13,4,14.2,0,0.95,mat='trim'); s.box(13,21,4,14.2,0,0.95,mat='trim')
    s.box(-13,13,7,14.2,0,0.95,mat='trim')
def build_openings(s):
    F=((-21,-14.2),(21,-14.2))
    for t in (0.38,0.44,0.50,0.56,0.62): s.win(F,t,2.0,1.05,3.75,'rect',bars=1)
    for t in (0.20,0.80): s.win(F,t,2.2,0.95,3.6,'door')
    for t in (0.10,0.13,0.16,0.84,0.87,0.90): s.win(F,t,0.8,1.5,3.5,'rect',bars=1)
    for seg in (((21,-14.2),(21,14.2)),((-21,14.2),(-21,-14.2))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.9,1.05,3.75,'rect',bars=1)
def build_refinement(s):
    s.band(-21,21,-14.2,4,3.78,4.08,mat='trim',off=0.14)             # continuous lintel, front block
    pediment(s,-21,-13,-14.35,EAVE+0.2,EAVE+1.15); pediment(s,13,21,-14.35,EAVE+0.2,EAVE+1.15)
    s.box(-3.2,3.2,-14.45,-14.05,EAVE+0.2,EAVE+0.95,mat='wall')
    for uu in (-12.6,12.6): s.box(uu-1.7,uu+1.7,-15.3,-14.0,3.75,4.05,mat='roof')
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 6.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture already carries WALL colour; factor=WALL would square/darken it
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
