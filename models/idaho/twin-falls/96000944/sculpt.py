#!/usr/bin/env python3
"""Twin Falls Canal Company Building (96000944), 162 2nd St., W, Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1909 one-story brick Canal Company building 25x125ft taking whole lot, diagonal NW-corner entrance with sandstone columns/arch/nameplate, brick corbelling, brick piers above cornice, deep-reveal fixed single-pane windows with transoms (some divided/small panes), continuous concrete sill west, windows to sidewalk north, concrete foundation canted water table. Photos NE (long side, garage door) + SE corner entry.
MATCH: score 90 point-in-footprint but 529.9m2 outline 38x14m vs documented 38.1x7.6m; model inset to documented width on street side, merged rear not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 44.2deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Diagonal corner entrance attached to the building corner as a diagonal wall face with sandstone columns, arch and nameplate panel, steps; floating panel geometry deleted; brick corbelling/dentils, deep window reveals with pilasters between, continuous west concrete sill, north windows extending to the sidewalk and photographed garage door on the long side; piers above cornice with coping; flat roof inset inside parapet. Merged rear outline remains footprintProblem too-big; model inset to documented 25x125 ft.
"""
import math, sys
from pathlib import Path
REF="96000944"; NAME='Twin Falls Canal Company Building'; GERS="6b09bc99-b936-4701-bd1a-ce1be3e90b65"
ANG=44.2; EAVE=4.6; TOTAL=5.4
MU0=-19; MU1=19; MV0=-7; MV1=7; W=MU1-MU0; D=MV1-MV0
WALL=[0.52,0.30,0.23,1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.15,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-114.4723461,42.555765825)
FOOTPRINTS=[{'gersId': '6b09bc99-b936-4701-bd1a-ce1be3e90b65', 'version': 2, 'outline': [[-114.4722404, 42.5559304], [-114.4725716, 42.5556913], [-114.4724518, 42.5556013], [-114.4721206, 42.5558403], [-114.4722404, 42.5559304]]}]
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


    s.walls(-19,19,-7,0.6,0,4.6)
    s.box(-18.6,18.6,-6.6,0.2,4.48,4.66,mat='roof')
    s.walls(-19,19,-7,0.6,4.6,5.02,sides='NESW')
    s.band(-19,19,-7,0.6,5.02,5.16,mat='trim',off=0.07)
    s.prism([(-19,-7),(-16.4,-7),(-19,-4.4)],0,4.6,mat='wall',cap='roof')
    D=((-19,-4.4),(-16.4,-7))
    op(D,0.5,2.35,0.1,3.75,kind='arch',mat='trim',bars=0)
    op(D,0.5,1.28,0.15,3.15,vbars=1,bars=0)
    op(D,0.5,2.15,3.82,4.42,mat='trim',bars=0)
    for u,v in ((-19.18,-4.85),(-16.85,-7.18)):
        s.column(u,v,0.15,3.55,0.17,mat='trim')
    s.box(-19.5,-16.1,-7.55,-4.15,0,0.16,mat='trim')
    F=segS(-19,19,-7)
    wins(F,[-13.5,-10,-6.5,3.5,7,10.5,14,17.2],1.5,1.05,3.55,bars=0)
    wins(F,[-13.5,-10,-6.5,3.5,7,10.5,14,17.2],1.5,3.62,4.15,vbars=1,bars=0)
    win(F,-1.5,3.3,0.12,3.45,mat='roof',bars=3)
    N=segN(-19,19,0.6)
    wins(N,[-15,-11.5,-8,-4.5,-1,2.5,6,9.5,13,16.5],1.5,0.35,3.55,bars=0)
    wins(N,[-15,-11.5,-8,-4.5,-1,2.5,6,9.5,13,16.5],1.5,3.62,4.15,vbars=1,bars=0)
    win(segE(19,-7,0.6),-3.2,1.4,1.05,3.9,bars=0)
    win(segW(-19,-7,0.6),0.0,1.2,1.05,3.9,bars=0)
    for u in (-17.6,-11.75,-8.25,-4.75,1.75,5.25,8.75,12.25,15.75,18.55):
        s.box(u-0.36,u+0.36,-7.26,-6.9,0,5.42,mat='wall')
        s.box(u-0.36,u+0.36,0.34,0.7,0,5.42,mat='wall')
        s.box(u-0.44,u+0.44,-7.32,-6.84,5.42,5.56,mat='trim')
        s.box(u-0.44,u+0.44,0.28,0.76,5.42,5.56,mat='trim')
    s.band(-19,19,-7,0.6,4.18,4.58,mat='wall',off=0.13)
    for u in [x*0.95-18.5 for x in range(40)]:
        s.box(u-0.28,u+0.28,-7.24,-7.02,3.92,4.18,mat='wall')
        s.box(u-0.28,u+0.28,0.42,0.64,3.92,4.18,mat='wall')
    s.box(-19,19,-7.26,-7.04,0.82,1.04,mat='trim')
    s.band(-19,19,-7,0.6,0,0.42,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 5.4m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
