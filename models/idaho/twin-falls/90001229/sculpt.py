#!/usr/bin/env python3
"""Kimberly High School (90001229), 141 Center St. W., Kimberly, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1916 two-story reddish-brown brick high school, T plan: E-W classroom block north, one-story auditorium ell south; flat roof stepped parapet north, seven north bays (blank outer bays with masonry rectangles/letter K, entrances bays 2+6 with concrete arches, centre three bays 1/1 sash both floors continuous concrete sills), east/west ends repeat pattern, ell large windows E/W, south single+triple sets, thunderbird raised brick south. Photos north/NE/SE.
MATCH: score 90 point-in-footprint, 1417m2 outline includes later south additions; historic T inset (2-story north block + centre ell).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Auditorium ell centred on the classroom block restoring the T plan, later-addition extent excluded; entrances moved to bays 2 and 6 with concrete arches/pendants and double 2/2 sets above, blank outer bays with raised masonry rectangles; stepped north parapet with coping and year panels; plain 1/1 centre sash with continuous concrete sills/lintel and bracketed shade roof; raised-brick thunderbird motif on ell south wall; boarded basement windows; flat roofs inset inside parapets. Outline remains footprintProblem too-big.
"""
import math, sys
from pathlib import Path
REF="90001229"; NAME='Kimberly High School'; GERS="f3903e07-4093-4f55-8963-0d4d08af1807"
ANG=0; EAVE=8.4; TOTAL=11.0
MU0=-16; MU1=17; MV0=-20; MV1=15; W=MU1-MU0; D=MV1-MV0
WALL=[0.48,0.28,0.20,1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.15,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-114.3661577,42.533214)
FOOTPRINTS=[{'gersId': 'f3903e07-4093-4f55-8963-0d4d08af1807', 'version': 3, 'outline': [[-114.366362, 42.533349], [-114.366364, 42.532975], [-114.366095, 42.532974], [-114.366095, 42.533021], [-114.365945, 42.53302], [-114.365944, 42.533346], [-114.366083, 42.533346], [-114.366083, 42.53338], [-114.366303, 42.533381], [-114.366303, 42.533348], [-114.366362, 42.533349]]}]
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


    s.walls(-16,17,0,15,0,8.4)
    s.box(-15.6,16.6,0.4,14.6,8.3,8.5,mat='roof')
    s.walls(-16,17,0,15,8.4,8.82,sides='NESW')
    s.walls(-7,8,-20,0,0,5.2)
    s.box(-6.6,7.6,-19.6,-0.3,5.1,5.3,mat='roof')
    s.walls(-7,8,-20,0,5.2,5.62,sides='SEW')
    s.band(-7,8,-20,0,5.62,5.76,mat='trim',off=0.07)
    s.box(-4.2,-2.9,6,7.3,8.2,10.85,mat='wall')
    s.box(-4.38,-2.72,5.82,7.48,10.85,11.0,mat='trim')
    for u0,u1,h in ((-16,-12,9.12),(-12,-7.5,9.48),(-7.5,8.5,9.28),(8.5,13,9.48),(13,17,9.12)):
        s.box(u0,u1,14.72,15.18,8.82,h,mat='wall')
        s.box(u0-0.06,u1+0.06,14.66,15.24,h,h+0.14,mat='trim')
    for u in (-9.8,10.8):
        s.box(u-1.15,u+1.15,15.16,15.30,8.95,9.38,mat='trim')
    F=segN(-16,17,15)
    for u in (-14.3,15.3):
        for h0,h1 in ((1.1,3.9),(4.6,7.6)):
            s.box(u-1.55,u+1.55,14.98,15.20,h0,h0+0.3,mat='wall')
            s.box(u-1.55,u+1.55,14.98,15.20,h1-0.3,h1,mat='wall')
            s.box(u-1.55,u-1.25,14.98,15.20,h0,h1,mat='wall')
            s.box(u+1.25,u+1.55,14.98,15.20,h0,h1,mat='wall')
    for u in (-9.8,10.8):
        win(F,u,2.0,0.2,3.15,vbars=1,bars=0)
        win(F,u,2.7,3.2,4.35,kind='arch',mat='trim',bars=0)
        s.box(u-0.16,u+0.16,15.05,15.32,3.05,3.55,mat='trim')
        wins(F,[u-0.85,u+0.85],1.05,4.75,7.55,bars=1,vbars=1)
    for c in (-4.8,0.5,5.8):
        wins(F,[c-1.5,c,c+1.5],0.98,1.35,3.95,bars=1)
        wins(F,[c-1.5,c,c+1.5],0.98,4.75,7.55,bars=1)
    for h in (1.22,4.62):
        s.box(-7.3,8.3,14.98,15.22,h,h+0.16,mat='trim')
    s.box(-7.3,8.3,14.98,15.22,4.02,4.22,mat='trim')
    s.box(-7.3,8.3,15.0,15.62,7.68,7.86,mat='roof')
    for u in range(-7,9,2):
        s.box(u-0.11,u+0.11,15.0,15.5,7.25,7.7,mat='wall')
    for seg in (segE(17,0,15),segW(-16,0,15)):
        wins(seg,[3.2,5.0,6.8],1.05,1.35,3.95,bars=1)
        wins(seg,[3.2,5.0,6.8],1.05,4.75,7.55,bars=1)
        wins(seg,[10.2,12.0],1.05,1.35,3.95,bars=1)
        wins(seg,[10.2,12.0],1.05,4.75,7.55,bars=1)
    Sb=segS(-16,17,0)
    win(Sb,-11,2.0,0.2,3.15,vbars=1,bars=0)
    wins(Sb,[3.2,5.0,6.8],1.05,1.35,3.95,bars=1); wins(Sb,[3.2,5.0,6.8],1.05,4.75,7.55,bars=1)
    wins(Sb,[11.5,13.3],1.05,1.35,3.95,bars=1); wins(Sb,[11.5,13.3],1.05,4.75,7.55,bars=1)
    wins(segE(8,-20,0),[-15,-8],2.3,1.35,3.9,bars=1)
    wins(segW(-7,-20,0),[-15,-8],2.3,1.35,3.9,bars=1)
    E=segS(-7,8,-20)
    wins(E,[-5.2,6.2],1.05,1.35,3.9,bars=1)
    wins(E,[-1.1,0.5,2.1],1.05,1.35,3.9,bars=1)
    for u0,u1,h0,h1 in ((-0.1,1.1,4.15,5.05),(-1.5,-0.1,4.55,4.9),(1.1,2.5,4.55,4.9),
                         (-2.6,-1.5,4.85,5.12),(2.5,3.6,4.85,5.12),(0.18,0.82,5.05,5.42)):
        s.box(u0,u1,-20.24,-20.02,h0,h1,mat='wall')
    for u in (-13,-6,1,8,14):
        win(F,u,1.1,0.28,0.92,mat='roof',bars=0)
    for u in (-4.5,0.5,5.5):
        win(E,u,1.1,0.28,0.92,mat='roof',bars=0)
    s.band(-16,17,0,15,0,0.72,mat='trim',off=0.07)
    s.band(-7,8,-20,0,0,0.72,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m/total 11.0m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
