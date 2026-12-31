#!/usr/bin/env python3
"""US Post Office--Caldwell Main (89000131), 823 Arthur St., Caldwell, Idaho.
Evidence (Section 7 read, Photos viewed): one-story raised basement original + addition, five-bay original facade flat symmetrical slightly projecting central entry paired flat terra-cotta pilasters above parapet entablature triangular pediment, semi-circular arched entry architrave doors, two semi-circular arched window bays each flanking wing, 1965 northwest addition recessed lower flat five flat-arched bays, red brick terra cotta/marble sandstone basement granite steps iron rails, flat tar roof gable behind pediment red clay tile, side southeast one arched + five flat-arch bays rear loading platform, rear five windows. Photo front southwest.
MATCH: point-in merged outline score90 area2212m2 87m long; original+1965 addition inset SE/NW at documented bay scale u0..42, far NW merged fabric demoted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -43deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000131"; NAME='US Post Office--Caldwell Main'; GERS="2ac864ba-f884-40f1-a911-246f3f6fbc7d"
ANG=-43; EAVE=6.4; TOTAL=8.8
WALL=[0.56, 0.29, 0.21, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
CENTER=(22, 0)
ANCHOR=(-116.687305231,43.665499744)
FOOTPRINTS=[
 {'gersId': '2ac864ba-f884-40f1-a911-246f3f6fbc7d', 'version': 2, 'outline': [[-116.6874969, 43.6656092], [-116.6877016, 43.6657464], [-116.6877543, 43.6657052], [-116.6875406, 43.665562], [-116.6876456, 43.66548], [-116.6873309, 43.6652692], [-116.68731, 43.6652855], [-116.6870412, 43.6651054], [-116.6867421, 43.6653391], [-116.6869157, 43.6654553], [-116.6869825, 43.6654032], [-116.6871814, 43.6655364], [-116.6871165, 43.6655871], [-116.687267, 43.6656879], [-116.6873939, 43.6655887], [-116.6874635, 43.6656353], [-116.6874969, 43.6656092]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000007d66fff2ff2b5dc057f5a8ae32d545400a5a924d032c5dc002b7932d37d54540bc8b9c2a042c5dc07963f7d335d5454006eb49aa002c5dc0edbab72231d5454040cfb062022c5dc03012da722ed54540f041be3afd2b5dc09e84888a27d54540ae0d15e3fc2b5dc06380441328d545404b40a77bf82b5dc04eb27a2c22d5454054122395f32b5dc002a0e5d429d54540f9a6446df62b5dc09539a7a32dd54540289b7285f72b5dc0ae539bee2bd54540d9dab1c7fa2b5dc01726f84b30d54540b0027cb7f92b5dc0db9145f531d54540af27ba2efc2b5dc0e5ebd74235d5454013fefb42fe2b5dc0288bb10232d54540666ce866ff2b5dc015489a8933d545407d66fff2ff2b5dc057f5a8ae32d54540",-116.687305231,43.665499744)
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
    s.walls(-22,0,-8,8,0,1.2,mat='roof'); s.box(-22.2,0.2,-8.2,8.2,1.2,1.45,mat='roof')  # demoted merged fabric, shrunk+lowered
    s.walls(0,18,-11,11,0,EAVE-0.7); s.box(0.3,17.7,-10.7,10.7,EAVE-0.7,EAVE-0.35,mat='roof') # 1965 addition, lower/recessed
    s.walls(18,42,-12,11,0,EAVE); s.box(18.3,41.7,-11.7,10.7,EAVE,EAVE+0.35,mat='roof')       # original
    s.walls(27,34,-13.2,-12,0,7.6); pediment(s,26.6,34.4,-13.35,7.6,TOTAL)                    # entry pediment
    s.box(0,42,-13.2,11,0,1.25,mat='trim')
def build_openings(s):
    F=((18,-12),(42,-12))
    for t in (0.12,0.28,0.72,0.88): s.win(F,t,1.7,2.0,5.5,'arch',bars=2)
    s.win(((27,-13.2),(34,-13.2)),0.5,2.6,1.25,5.2,'arch')
    A=((0,-11),(18,-11))
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(A,t,1.45,2.0,5.1,'rect',bars=2)
    SE=((42,-12),(42,11))
    s.win(SE,0.14,1.6,2.0,5.5,'arch',bars=2)
    for t in (0.36,0.52,0.68,0.84): s.win(SE,t,1.4,2.1,5.2,'rect',bars=2)
    B=((42,11),(0,11))
    for t in (0.18,0.36,0.54,0.72,0.9): s.win(B,t,1.3,2.4,5.0,'rect',bars=2)
def build_refinement(s):
    for uu in (26.8,28.2,32.8,34.2): s.box(uu-0.32,uu+0.32,-13.55,-13.1,1.25,7.6,mat='trim')
    s.band(18,42,-12,11,5.85,6.3,mat='trim',off=0.16)
    s.band(0,18,-11,11,5.2,5.6,mat='trim',off=0.14)
    s.steps(((27,-13.2),(34,-13.2)),0.5,w=4.6,top=1.25,n=7)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
