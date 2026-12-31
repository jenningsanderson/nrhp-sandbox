#!/usr/bin/env python3
"""Cedar Draw School (91000986), 4300 N. Rd. between 1900 and 2000 E., Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). Rectangle school on raised basement, hipped asphalt roof appearing as two front-facing gables from north with belfry between them, centred south roof gable, interior brick chimney at NE ridge, 1/1 sash (one 6/1 west), boarded basement windows, west below-grade storage shed roof, south basement entry shed roof with parapet, steel siding matching clapboard width, east garage/deck addition demoted. Photos SW/NE show banked classroom windows, open belfry, tall chimney.
MATCH: nearest 6.6m <=25m assumptive flagged (score 33.4); 17.6x16.1m outline matches school incl. raised basement.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Belfry rebuilt open with corner posts, visible bell and pyramidal cap, centred between the two north gables and seated on the roof; brick chimney at NE ridge; plain 1/1 sash split (6/1 west); south basement-entry and west storage shed roofs carried on full walls with parapet, no floating slabs; boarded basement windows as boards. Stage-6 fix: open belfry enlarged (posts at 2.5m square, bell r0.55, cap to 9.9m) between north gables; walls light siding [0.88,0.86,0.80] and light raised basement, white baseColorFactor over texture (no double-darkening), plain sash accent.
"""
import math, sys
from pathlib import Path
REF="91000986"; NAME='Cedar Draw School'; GERS="9709e10b-183d-4551-8da2-a5f2b3506f52"
ANG=0; EAVE=5.4; TOTAL=9.9
MU0=-8.8; MU1=8.8; MV0=-8.1; MV1=8.1; W=MU1-MU0; D=MV1-MV0
WALL=[0.88,0.86,0.80,1]; ROOF=[0.30,0.28,0.26,1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.6686725,42.622185)
FOOTPRINTS=[{'gersId': '9709e10b-183d-4551-8da2-a5f2b3506f52', 'version': 4, 'outline': [[-114.66878, 42.622258], [-114.66878, 42.622112], [-114.668565, 42.622112], [-114.668565, 42.622258], [-114.66878, 42.622258]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
_ring=FOOTPRINTS[0]['outline'][:-1]
assert abs(sum(q[0] for q in _ring)/len(_ring)-ANCHOR[0])<1e-9
assert abs(sum(q[1] for q in _ring)/len(_ring)-ANCHOR[1])<1e-9
PTS=[[(lon-ANCHOR[0])*111320*math.cos(math.radians(ANCHOR[1])),(lat-ANCHOR[1])*110540] for lon,lat in _ring]
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Plain seated openings: trim surround + dark sash + one sash bar.
    def op(seg,t,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=dv,-du  # outward: right side of segment direction
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),(mat,.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            for i in range(1,bars+1):
                hm=h0+(h1-h0)*i/(bars+1)
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            for i in range(1,vbars+1):
                f=i/(vbars+1)-0.5
                if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.04,.10),(mat,.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    def segS(u0,u1,v): return ((u0,v),(u1,v))
    def segN(u0,u1,v): return ((u1,v),(u0,v))
    def segE(u,v0,v1): return ((u,v0),(u,v1))
    def segW(u,v0,v1): return ((u,v1),(u,v0))
    def at(seg,pos):  # t for absolute u (horiz seg) or v (vert seg)
        (au,av),(bu,bv)=seg
        return (pos-au)/(bu-au) if abs(bu-au)>=abs(bv-av) else (pos-av)/(bv-av)
    def win(seg,pos,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0): op(seg,at(seg,pos),w,h0,h1,kind,mat,bars,vbars)
    def wins(seg,poss,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0):
        for p in poss: win(seg,p,w,h0,h1,kind,mat,bars,vbars)


    s.walls(-8.8,8.8,-8.1,8.1,0,5.4)
    s.band(-8.8,8.8,-8.1,8.1,0,1.85,mat='trim',off=0.06)
    s.roof_hip(-8.8,8.8,-8.1,8.1,5.4,8.35,4.2,over=0.45)
    for u in (-4.6,4.6):
        s.roof_gable(u-3.6,u+3.6,2.5,8.4,5.4,7.95,axis='v',over=0.3)
        s.box(u-3.3,u+3.3,8.38,8.52,5.45,6.15,mat='wall')
    s.roof_gable(-3.2,3.2,-8.4,-2.5,5.4,7.75,axis='v',over=0.3)
    s.box(-1.5,1.5,5.9,8.5,5.55,5.95,mat='wall')
    for u in (-1.25,1.25):
        for v in (6.2,8.2): s.box(u-0.14,u+0.14,v-0.14,v+0.14,5.95,8.6,mat='wall')
    s.box(-1.45,1.45,6.05,8.35,8.42,8.72,mat='wall')
    s.cyl(0,7.2,0.55,6.85,7.9,mat='accent',seg=12)
    s.box(-0.08,0.08,7.12,7.28,7.9,8.55,mat='accent')
    s.pyramid(0,7.2,1.85,1.65,8.72,9.9)
    F=segN(-8.8,8.8,8.1)
    win(F,0,1.5,1.9,4.35,vbars=1,bars=0)
    wins(F,[-7.3,-6.1,-4.9,-3.7,3.7,4.9,6.1,7.3],0.95,2.45,4.9,bars=1)
    Sb=segS(-8.8,8.8,-8.1)
    wins(Sb,[-6.5,-5.3,-4.1,4.1,5.3,6.5],0.95,2.45,4.9,bars=1)
    win(Sb,0,1.2,0.2,2.2,vbars=1,bars=0)
    wins(segE(8.8,-8.1,8.1),[-4.5,-1.5,1.5,4.5],0.95,2.45,4.9,bars=1)
    wins(segW(-8.8,-8.1,8.1),[-4.5,4.5],0.95,2.45,4.9,bars=1)
    win(segW(-8.8,-8.1,8.1),0,0.95,2.45,4.9,bars=2,vbars=2)
    wins(F,[-6,-3,3,6],0.9,0.45,1.45,mat='roof',bars=0)
    wins(Sb,[-6,-3,3,6],0.9,0.45,1.45,mat='roof',bars=0)
    s.box(6.85,7.65,3.0,3.8,6.8,9.25,mat='roof')
    s.box(6.72,7.78,2.87,3.93,9.25,9.4,mat='trim')
    s.band(-8.8,8.8,-8.1,8.1,1.85,2.08,mat='trim',off=0.08)
    s.walls(-1.7,1.7,-9.7,-8.1,0,2.45,sides='SEW')
    s.roof_shed_v(-1.7,1.7,-9.7,-8.1,2.45,3.05,over=0.18)
    s.walls(-1.7,1.7,-9.7,-8.1,2.45,2.85,sides='SEW')
    win(segS(-1.7,1.7,-9.7),0,1.1,0.2,2.2,vbars=1,bars=0)
    s.walls(-10.3,-8.8,-3.5,0.5,0,1.95,sides='SWN')
    s.roof_shed_u(-10.3,-8.8,-3.5,0.5,1.95,2.55,over=0.18)
    s.walls(-10.3,-8.8,-3.5,0.5,1.95,2.3,sides='SWN')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m/total 9.9m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture carries WALL; white factor avoids texture x factor double-darkening
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
