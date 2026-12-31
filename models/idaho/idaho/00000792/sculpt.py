#!/usr/bin/env python3
"""Gold Point Mill (00000792), Forest Service Rd. 222, Elk City, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1936 shed-roofed rectangular mill ~25x75ft on hillside, balloon frame vertical-board rough-cut siding, log rafters, top west coarse-ore-bin roof ~6ft higher and not framed in, slanting ore bin on heavy timbers, log-post foundation, east elevation two 5ft window openings, south five windows + two doors (ball-mill door ~10x18ft), north square/horizontal windows + west door, boarded openings no glass. Photos looking north, hopper, jawbreaker level, bottom shaker level.
MATCH: score 90 point-in-footprint but outline 139.4m2 / 16.0m long vs documented 22.9m; model rooted in outline at outline length, flagged too-small, stepped shed massing per text/photos.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -27.8deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Massing lengthened to documented 75 ft in three stepped hillside sections with the west coarse-ore-bin roof about 6 ft higher than the main shed roof; slanting ore bin on heavy dark timbers; short dark log posts on rock/concrete footings with the building seated on the hillside, no cream stilts; shed roof planes single untwisted quads per section; boarded openings modelled as boards, east windows separated, ball-mill opening a plain boarded door. Outline remains footprintProblem too-small.
"""
import math, sys
from pathlib import Path
REF="00000792"; NAME='Gold Point Mill'; GERS="9de383c1-804a-4be6-9957-5d9af4ed3181"
ANG=-27.8; EAVE=6.8; TOTAL=10.0
MU0=-8; MU1=8; MV0=-4.3; MV1=4.3; W=MU1-MU0; D=MV1-MV0
WALL=[0.36,0.29,0.22,1]; ROOF=[0.28,0.25,0.22,1]; ACCENT=[0.20,0.16,0.12,1]; TEXTURE="clapboard"
ANCHOR=(-115.3935828,45.7820809)
FOOTPRINTS=[{'gersId': '9de383c1-804a-4be6-9957-5d9af4ed3181', 'version': 4, 'outline': [[-115.3937006, 45.7820801], [-115.3935177, 45.7820124], [-115.393465, 45.7820817], [-115.3936479, 45.7821494], [-115.3937006, 45.7820801]]}]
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


    def shed(u0,u1,h0,h1):
        s.B.roof_quad('roof',(s.T(u0-0.4,-4.2),h0),(s.T(u1+0.4,-4.2),h1),
                      (s.T(u1+0.4,4.2),h1),(s.T(u0-0.4,4.2),h0))
        for v in (-3.8,3.8):
            a=s.T(u0,v); b=s.T(u1,v)
            s.B.g.quad('wall',[a[0],h1-0.9,-a[1]],[b[0],h1-0.9,-b[1]],[b[0],h1,-b[1]],[a[0],h0,-a[1]])
    s.walls(-11.5,-7.0,-3.8,3.8,3.3,8.7,sides='NEW')
    shed(-11.5,-7.0,9.9,8.85)
    s.box(-11.35,-7.15,-3.55,3.55,3.15,4.05,mat='wall')
    s.box(-10.9,-7.6,-3.0,3.0,2.45,3.2,mat='wall')
    s.box(-10.2,-8.3,-1.6,1.6,1.55,2.5,mat='accent')
    for u in (-11.1,-7.4):
        for v in (-3.35,3.35):
            s.box(u-0.24,u+0.24,v-0.24,v+0.24,0.25,3.35,mat='accent')
            s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,0.3,mat='roof')
    s.walls(-7.0,2.0,-3.8,3.8,0.65,6.75)
    shed(-7.0,2.0,7.85,6.95)
    s.walls(2.0,11.5,-3.8,3.8,0.35,5.15)
    shed(2.0,11.5,6.05,5.35)
    for u in (-6,0,4,8,11):
        for v in (-3.35,3.35):
            s.cyl(u,v,0.21,0,0.75,mat='accent',seg=8)
            s.box(u-0.42,u+0.42,v-0.42,v+0.42,0,0.22,mat='roof')
    s.band(-7,11.5,-3.8,3.8,0.35,0.72,mat='wall',off=0.06)
    Sb=segS(-7,11.5,-3.8)
    win(Sb,-1.5,3.2,0.7,5.55,mat='roof',bars=0)
    for u in (-2.7,-1.5,-0.3):
        s.box(u-0.08,u+0.08,-3.98,-3.84,0.7,5.55,mat='wall')
    win(Sb,6.5,1.35,0.4,3.1,mat='roof',bars=0)
    wins(Sb,[-5.5,3.2,8.8,10.4],1.3,3.55,4.85,mat='roof',bars=0)
    win(Sb,-5.5,1.2,5.15,6.25,mat='roof',bars=0)
    N=segN(-7,11.5,3.8)
    wins(N,[-4.5,0.5,5.5,9.5],1.45,3.6,4.7,mat='roof',bars=0)
    win(N,-6.2,1.25,0.7,3.2,mat='roof',bars=0)
    E=segE(11.5,-3.8,3.8)
    wins(E,[-1.9,1.9],1.5,2.9,4.55,mat='roof',bars=0)
    win(segW(-11.5,-3.8,3.8),0,2.6,4.6,7.9,mat='roof',bars=0)
    wins(segS(-11.5,-7.0,-3.8),[-9.25],1.4,5.6,7.2,mat='roof',bars=0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.0m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
