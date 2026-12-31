#!/usr/bin/env python3
"""St. Mary's Catholic Church (82000332), 616 Dearborn, Caldwell, Idaho.
Evidence (Section 7 read, Photos viewed): red brick Italianate Romanesque Revival, rectangular main block front-facing gable parapet elbows corner pilasters, left of facade 80ft tall 13ft square outset tower side entry Seventh Street low hipped roof, round arch/circle motifs, centered pair double doors shallow vaulted portico coffered arch entablature Tuscan columns, pair small round-arched dark lights each side hood molds, large stained oculus over portico, blind arcade corbel table below parapet, round-arched hood-molded nave windows, tower lights levels oculi paired narrow round-arched louver openings, small ells sides. Photo view from east.
MATCH: chosen candidate1 dist4.0m area334m2 28.3x15.2m nave rectangle over candidate0 SE complex 504m2 (adjacent hall/school fabric); point at junction, nave+tower identity by size/orientation. One-of-several split outlines.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 137deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000332"; NAME="St. Mary's Catholic Church"; GERS="db6c9ef8-6ae2-4f37-b1db-7df17b09d8b8"
ANG=137; EAVE=7.2; TOTAL=24.4
WALL=[0.56, 0.27, 0.2, 1]; ROOF=[0.32, 0.28, 0.24, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(0, 1)
ANCHOR=(-116.692428350,43.664406730)
FOOTPRINTS=[
 {'gersId': 'db6c9ef8-6ae2-4f37-b1db-7df17b09d8b8', 'version': 2, 'outline': [[-116.6923754, 43.6645007], [-116.6924088, 43.664523], [-116.6925676, 43.6643989], [-116.6925041, 43.6643564], [-116.6925647, 43.6643091], [-116.6924889, 43.6642583], [-116.6923571, 43.6643613], [-116.6923845, 43.6643796], [-116.6922769, 43.6644637], [-116.6923555, 43.6645163], [-116.6923754, 43.6645007]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000084e3e8e04f2c5dc0a555e35b0ed545409bddff6c502c5dc04c38f4160fd545403b110e07532c5dc0cb7fed050bd545402376b7fc512c5dc0b47169a109d545404d37e4fa522c5dc0b477a11408d54540f495f6bc512c5dc05c4c7d6a06d54540d16927944f2c5dc0311d84ca09d5454078f01307502c5dc0951007640ad54540ae51c5434e2c5dc0887082250dd545402b6d718d4f2c5dc05814c0de0ed5454084e3e8e04f2c5dc0a555e35b0ed54540",-116.692428350,43.664406730)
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
        if kind=='disc': rows=[(w_,h0+(h1-h0)*i/9,h0+(h1-h0)*(i+1)/9) for i,w_ in enumerate((.44,.71,.87,.97,1.0,.97,.87,.71,.44))]  # 9-row round oculus, not plus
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
    s.walls(-7.2,7.2,-12,15,0,EAVE)
    s.roof_gable(-7.2,7.2,-12,15,EAVE,10.8,axis='v',over=0.4)
    pediment(s,-7.4,7.4,-12.25,EAVE,11.8)
    s.walls(3.2,7.4,-14.2,-10.2,0,20.5)                                                      # 4m square tower, left of facade
    s.roof_hip(3.2,7.4,-14.2,-10.2,20.5,TOTAL,1.7,over=0.35)
    s.box(-4.3,4.3,-14.3,-11.8,5.6,6.15,mat='trim')                   # portico entablature, scaled up (stage 6)
    s.box(-7.2,7.2,-12,15,0,0.7,mat='trim'); s.box(3.2,7.4,-14.2,-10.2,0,0.7,mat='trim')
def build_openings(s):
    F=((-7.2,-12),(7.2,-12))
    s.win(F,0.5,2.8,0.7,4.6,'door')                                   # centred pair of doors, scaled up
    s.win(((-2.2,-14.32),(2.2,-14.32)),0.5,3.6,0.7,5.6,'arch')        # vaulted portico arch, seated on columns
    s.win(((-1.3,-12.3),(1.3,-12.3)),0.5,2.6,6.6,9.2,'disc')          # large round oculus over portico
    for uu in (-6.0,-4.9): s.win(((uu-0.6,-12),(uu+0.6,-12)),0.5,1.0,1.4,3.9,'arch')
    # Blind arcade / corbel table below the parapet, flanking the oculus.
    for uu in (-6.2,-5.0,-3.8,-2.6,2.6,3.8,5.0,6.2):
        s.win(((uu-0.45,-12.3),(uu+0.45,-12.3)),0.5,0.62,6.3,7.05,'arch')  # corbel-table row seated on facade, below eave
    for seg in (((-7.2,15),(-7.2,-12)),((7.2,-10.2),(7.2,15))):
        for t in (0.22,0.45,0.68,0.88): s.win(seg,t,1.4,1.8,5.9,'arch')
    T=((3.2,-14.2),(7.4,-14.2))
    for h0,h1 in ((1.2,3.6),(7.0,9.4),(13.0,14.4)):
        s.win(T,0.5,1.0 if h1<13 else 1.3,h0,h1,'arch' if h1<13 else 'disc')
    for t in (0.35,0.65): s.win(T,t,0.8,17.2,19.8,'arch')
def build_refinement(s):
    for uu in (-3.7,-2.9,2.9,3.7): s.column(uu,-13.9,0.7,5.6,r=0.32)  # paired Tuscan columns, scaled up
    s.band(-7.2,7.2,-12,15,7.0,7.25,mat='trim',off=0.13)              # corbel-table band
    # Cross on the front gable peak, not the tower.
    s.box(-0.14,0.14,-12.45,-12.2,11.75,13.15,mat='trim'); s.box(-0.62,0.62,-12.45,-12.2,12.5,12.76,mat='trim')
    s.steps(((-7.2,-12),(7.2,-12)),0.5,w=4.6,top=0.7,n=3)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 24.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture already carries WALL colour; factor=WALL would square/darken it
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
