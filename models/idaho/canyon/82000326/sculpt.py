#!/usr/bin/env python3
"""Nampa American Legion Chateau (82000326), 1508 2nd St., S., Nampa, Idaho.
Evidence (Section 7 read, Photos viewed): one-story stucco L-shaped, round corner entrance tower two-story conical roof spear finial bracket eaves, longer 76x31ft wing lateral to Second, 65x24ft forward wing, wings ridge lateral, ends hipped around end-wall dormers miniature dovecoted gables, large multi-light casements end walls, eyebrow vents, double concrete chimney spiral pots, 8-over-8 sash widely spaced, tower tall narrow diamond-pane windows, fictive round arch medallion over rectangular door diamond lights, round stoop rails. Photo view from west.
MATCH: point-in L outline score90 area320m2, wings documented total matches L footprint 23.4x20.3m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -42deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000326"; NAME='Nampa American Legion Chateau'; GERS="9cf294b7-b083-4861-8aff-c4cacb78f62b"
ANG=-42; EAVE=4.0; TOTAL=10.3
WALL=[0.86, 0.79, 0.64, 1]; ROOF=[0.5, 0.32, 0.24, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stucco"
CENTER=(0, 0)
ANCHOR=(-116.557150500,43.575898000)
FOOTPRINTS=[
 {'gersId': '9cf294b7-b083-4861-8aff-c4cacb78f62b', 'version': 2, 'outline': [[-116.557139, 43.575768], [-116.556969, 43.575904], [-116.557185, 43.576045], [-116.557272, 43.575975], [-116.557128, 43.575881], [-116.55721, 43.575815], [-116.557139, 43.575768]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000e014562aa8235dc0aa0a0dc4b2c94540b1f84d61a5235dc05bd1e638b7c94540983446eba8235dc01d03b2d7bbc945407fbe2d58aa235dc024287e8cb9c94540e6eb32fca7235dc0a3b1f677b6c9454044c02154a9235dc0ebc5504eb4c94540e014562aa8235dc0aa0a0dc4b2c94540",-116.557150500,43.575898000)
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
    s.walls(-11,11,1,10.3,0,EAVE); s.roof_gable(-11,11,1,10.3,EAVE,5.6,axis='u',over=0.4)    # long wing, lowered
    s.walls(3,11,-9,2,0,EAVE); s.roof_gable(3,11,-9,2,EAVE,5.5,axis='v',over=0.4)            # forward wing, lowered
    # Tower dominant and clear of the forward-wing roof (stage 6): centre
    # pushed to the street corner so drum+door protrude past both wing faces.
    s.cyl(9.2,-8.2,2.15,0,7.0,mat='wall',seg=16); s.cone(9.2,-8.2,2.6,7.0,9.8,mat='roof',seg=16)
    s.box(-11,11,1,10.3,0,0.5,mat='trim'); s.box(3,11,-9,2,0,0.5,mat='trim')  # L-plan bases, notch left open
def build_openings(s):
    F=((-11,1),(3,1))
    for t in (0.2,0.5,0.8): s.win(F,t,1.35,1.2,3.5,'rect',bars=2)
    s.win(((3,-9),(11,-9)),0.5,2.4,1.1,3.5,'rect',bars=2)
    s.win(((-11,10.3),(-11,1)),0.5,2.4,1.1,3.5,'rect',bars=2)
    s.win(((8.0,-10.28),(10.4,-10.28)),0.5,1.4,0.5,3.2,'door')        # tower door, clear of wing roof
    s.win(((8.1,-10.22),(10.3,-10.22)),0.5,0.7,4.6,6.4,'rect',bars=1) # tall narrow tower light
    s.win(((11.28,-9.3),(11.28,-7.1)),0.5,0.7,4.6,6.4,'rect',bars=1)  # east tower light
    for t in (0.3,0.65): s.win(((11,-9),(11,2)),t,1.3,1.2,3.5,'rect',bars=2)
def build_refinement(s):
    s.chimney(7,0.5,4.8,7.4,w=1.5,mat='trim')
    s.cyl(9.2,-8.2,0.07,9.8,10.3,mat='trim',seg=6)                    # spear finial
    s.dormer(-10.2,5.6,'W',EAVE-0.2,w=2.2,h=1.5,depth=1.8)            # west end dormer, seated
    s.dormer(6.2,-8.2,'S',EAVE-0.2,w=1.7,h=1.4,depth=1.7)             # forward-wing end dormer, seated
    # Eyebrow vents seated into the slopes (stage 6): low wide bodies whose
    # backs bury in the roof plane, shed caps, louvered front -- one per wing.
    s.box(-7.2,-4.8,1.0,2.7,3.85,4.72,mat='wall'); s.roof_shed_v(-7.35,-4.65,0.82,2.85,4.62,5.02,over=0.05)
    s.win(((-6.9,0.97),(-5.1,0.97)),0.5,1.3,4.02,4.52,'rect',bars=1)
    s.box(9.55,11.0,-4.3,-1.7,3.85,4.68,mat='wall'); s.roof_shed_u(9.4,11.18,-4.45,-1.55,4.98,4.58,over=0.05)
    s.win(((11.03,-3.9),(11.03,-2.1)),0.5,1.3,4.02,4.5,'rect',bars=1)
    s.steps(((8.0,-10.28),(10.4,-10.28)),0.5,w=2.4,top=0.5,n=3)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 10.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture already carries WALL colour; factor=WALL would square/darken it
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
