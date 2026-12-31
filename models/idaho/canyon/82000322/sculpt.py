#!/usr/bin/env python3
"""Caldwell Odd Fellow Home for the Aged (82000322), N. 14th Ave., Caldwell, Idaho.
Evidence (Section 7 read, Photos viewed): two-story stucco Second Renaissance Revival, minimally U-shaped, 139ft6in hip-and-ridge lateral block, 45ft deep at short forward end wings with lower hipped roofs, two-story outset end sections flat roofs lower than main eaves, west outset absorbed into long one-story addition, central entry porch, metal-tile roofs, modillion eaves, seven bays coffered Ionic pilasters, central five bays one 3-over-1 sash each, outer bays two windows wide, end wings three windows, first-story extra tall trisected transoms. Photo from south-southwest (gate).
MATCH: point-in merged outline score90 area1097m2 70.7m long vs documented 42.5m historic block + west addition; historic inset at documented scale u-16..26, west addition demoted low.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -43deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000322"; NAME='Caldwell Odd Fellow Home for the Aged'; GERS="446cacbe-1b1c-49c9-9c05-1c14b58704fe"
ANG=-43; EAVE=7.6; TOTAL=10.2
WALL=[0.80, 0.68, 0.50, 1]; ROOF=[0.42, 0.3, 0.24, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stucco"
CENTER=(5, 0)
ANCHOR=(-116.673442833,43.666414250)
FOOTPRINTS=[
 {'gersId': '446cacbe-1b1c-49c9-9c05-1c14b58704fe', 'version': 2, 'outline': [[-116.673811, 43.66655], [-116.673563, 43.66648], [-116.673404, 43.666371], [-116.673418, 43.666344], [-116.673376, 43.666315], [-116.673271, 43.666285], [-116.673196, 43.666234], [-116.673174, 43.666228], [-116.673047, 43.666326], [-116.673417, 43.666579], [-116.673789, 43.666684], [-116.673848, 43.666575], [-116.673811, 43.66655]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000d82b2cb81f2b5dc00c93a98251d54540ec32fca71b2b5dc013b875374fd54540b83f170d192b5dc05c001aa54bd545406aa2cf47192b5dc063f19bc24ad54540537aa697182b5dc0c8ea56cf49d5454018963fdf162b5dc05e68aed348d5454013f3aca4152b5dc0dcbddc2747d545401fa16648152b5dc0f9d687f546d54540f06ab933132b5dc0bc3c9d2b4ad5454082e49d43192b5dc0a699ee7552d54540e4d9e55b1f2b5dc01b62bce655d54540679e5c53202b5dc065aa605452d54540d82b2cb81f2b5dc00c93a98251d54540",-116.673442833,43.666414250)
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
    s.walls(-28,-16,-2,4,0,1.2,mat='roof'); s.box(-28.2,-15.8,-2.2,4.2,1.2,1.45,mat='roof')  # demoted west addition, shrunk+lowered
    s.walls(-16,26,-2,7,0,EAVE)                                     # lateral block 42m
    s.roof_hip(-16,26,-2,7,EAVE,TOTAL,7.0,over=0.45)
    s.walls(-16,-9,-7,2,0,EAVE-1.0); s.roof_hip(-16,-9,-7,2,EAVE-1.0,EAVE+0.7,3.2,over=0.4)  # end wings
    s.walls(19,26,-7,2,0,EAVE-1.0); s.roof_hip(19,26,-7,2,EAVE-1.0,EAVE+0.7,3.2,over=0.4)
    s.box(1.7,8.3,-6.8,-1.8,4.4,4.8,mat='roof')                  # open entry porch roof
    s.box(-16,26,-7,7,0,0.7,mat='trim')
def build_openings(s):
    F=((-9,-2),(19,-2))
    for t in (0.14,0.30,0.46,0.62,0.78): 
        s.win(F,t,1.25,1.0,3.5,'rect',bars=2); s.win(F,t,1.25,4.6,6.7,'rect',bars=1)
    for uu in (-13.8,-11.2,21.2,23.8):
        s.win(((uu-1,-7),(uu+1,-7)),0.5,1.2,1.0,3.5,'rect',bars=2)
        s.win(((uu-1,-7),(uu+1,-7)),0.5,1.2,4.6,6.4,'rect',bars=1)
    s.win(((2,-2),(8,-2)),0.5,1.9,0.7,3.6,'door')
    B=((26,7),(-16,7))
    for t in (0.18,0.38,0.58,0.78): s.win(B,t,1.25,4.6,6.7,'rect',bars=1)
def build_refinement(s):
    for uu in (-9,-3,3,9,15,19): s.box(uu-0.32,uu+0.32,-2.35,-1.95,0.7,EAVE,mat='trim')
    s.band(-16,26,-2,7,EAVE-0.55,EAVE-0.1,mat='trim',off=0.16)
    s.brackets(((-9,-2),(19,-2)),7.45,n=14)
    for uu in (2.4,7.6): s.column(uu,-6.2,0.7,4.4,r=0.26)
    s.rail(((2,-6.5),(8,-6.5)),4.8,5.7,n=11)
    s.steps(((2,-6.5),(8,-6.5)),0.5,w=3.4,top=0.7,n=4)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
