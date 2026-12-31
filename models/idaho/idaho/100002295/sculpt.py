#!/usr/bin/env python3
"""Gardiner Peak Lookout (100002295), Gardiner Peak, West Fork District, Bitterroot NF, Darby (MT), Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1936-pattern L-4 lookout: 14x14ft wood-frame cab pyramidal cedar-shingle roof atop 10ft timber tower, four cross-braced legs on concrete footings, single-flight stair north corner to catwalk trap, catwalk two-rail with diagonal corner bracing, drop siding lower cab, stove pipe SE slope, entry east edge of SW wall (3-light door), four 3-light windows west of entry, other three walls five 3-light windows each, centre casement. Photos in Text PDF (interior/exterior). Outhouse 150ft east not modelled.
MATCH: score 79.2, name-sim 1.00, dist 0.8m; 41.6m2 outline = tower/catwalk extent, cab inset documented 4.27m square.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -22.9deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: White cab with drop-siding lower band and shallow light cedar-shingle pyramidal roof with wide eaves, apex block removed; dark timber legs with cross-bracing on concrete footings; stair stringers to the catwalk trap; two-rail catwalk with diagonal corner bracing; three-light sash pattern on five windows per wall and four plus entry on the SW wall. Stage-6 fix: windows five clear sash per wall (four + entry SW) with two horizontal bars = three lights, no vertical barcode stripes; white cab texture with white baseColorFactor (no double-darkening); accent stays dark timber for legs/stove pipe; catwalk rails sparse two-rail.
"""
import math, sys
from pathlib import Path
REF="100002295"; NAME='Gardiner Peak Lookout'; GERS="bdf68ad5-4382-427a-b186-873abbd9943e"
ANG=-22.9; EAVE=5.9; TOTAL=7.6
MU0=-3.5; MU1=3.5; MV0=-3; MV1=3; W=MU1-MU0; D=MV1-MV0
WALL=[0.93,0.92,0.90,1]; ROOF=[0.72,0.62,0.48,1]; ACCENT=[0.14,0.11,0.09,1]; TEXTURE="clapboard"
ANCHOR=(-114.7665444,45.969951325)
FOOTPRINTS=[{'gersId': 'bdf68ad5-4382-427a-b186-873abbd9943e', 'version': 1, 'outline': [[-114.7664877, 45.9699638], [-114.7665707, 45.9699884], [-114.7666011, 45.9699388], [-114.7665181, 45.9699143], [-114.7664877, 45.9699638]]}]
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


    for u in (-2.7,2.7):
        for v in (-2.7,2.7):
            s.box(u-0.17,u+0.17,v-0.17,v+0.17,0.3,3.05,mat='accent')
            s.box(u-0.38,u+0.38,v-0.38,v+0.38,0,0.34,mat='roof')
    def brace(p,q):
        a=s.T(*p[:2]); b=s.T(*q[:2])
        s.B.g.quad('accent',[a[0],p[2],-a[1]],[b[0],q[2],-b[1]],[b[0],q[2]+0.22,-b[1]],[a[0],p[2]+0.22,-a[1]])
    for v in (-2.7,2.7):
        brace((-2.7,v,0.35),(2.7,v,2.75)); brace((2.7,v,0.35),(-2.7,v,2.75))
        s.box(-2.7,2.7,v-0.09,v+0.09,1.5,1.68,mat='accent')
    for u in (-2.7,2.7):
        brace((u,-2.7,0.35),(u,2.7,2.75)); brace((u,2.7,0.35),(u,-2.7,2.75))
        s.box(u-0.09,u+0.09,-2.7,2.7,1.5,1.68,mat='accent')
    s.box(-3.35,3.35,-3.35,3.35,3.05,3.28,mat='accent')
    s.walls(-2.14,2.14,-2.14,2.14,3.28,5.9)
    s.band(-2.14,2.14,-2.14,2.14,3.28,4.08,mat='wall',off=0.06)
    for h in (3.5,3.72,3.94):
        s.band(-2.14,2.14,-2.14,2.14,h,h+0.05,mat='roof',off=0.075)
    s.pyramid(0,0,2.72,2.72,5.9,7.55)
    s.cyl(1.15,-1.15,0.11,6.55,7.6,mat='accent',seg=8)
    for seg in (segN(-2.14,2.14,2.14),segE(2.14,-2.14,2.14),segW(-2.14,-2.14,2.14)):
        wins(seg,[-1.62,-0.81,0,0.81,1.62],0.68,4.18,5.65,vbars=0,bars=2)
    F=segS(-2.14,2.14,-2.14)
    wins(F,[-1.62,-0.81,0,0.81],0.68,4.18,5.65,vbars=0,bars=2)
    win(F,1.62,0.85,3.35,5.65,vbars=0,bars=2)
    for a,b in (((-3.3,-3.3),(3.3,-3.3)),((3.3,-3.3),(3.3,3.3)),((3.3,3.3),(-3.3,3.3)),((-3.3,3.3),(-3.3,-3.3))):
        s.rail((a,b),3.28,4.28,n=3)
        s.rail((a,b),3.72,3.82,n=2)
    for p,q in (((-3.3,-3.3),(-2.2,-3.3)),((3.3,-3.3),(3.3,-2.2)),((3.3,3.3),(2.2,3.3)),((-3.3,3.3),(-3.3,2.2))):
        brace((p[0],p[1],3.35),(q[0],q[1],4.2))
    for i in range(8):
        s.box(-3.3+i*0.42,-2.92+i*0.42,2.55,3.32,0.32+i*0.38,0.5+i*0.38,mat='accent')
    brace((-3.35,2.62,0.18),(0.05,2.62,3.05)); brace((-3.35,3.28,0.18),(0.05,3.28,3.05))
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.9m/total 7.6m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture carries WALL; white factor avoids texture x factor double-darkening
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
