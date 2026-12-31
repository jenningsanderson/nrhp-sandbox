#!/usr/bin/env python3
"""Salmon Mountain Lookout (100002296), Salmon Mtn., West Fork District, Bitterroot NF, Darby (MT), Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1936-pattern L-4 lookout: 14x14ft cab pyramidal cedar-shingle roof on mortared stone foundation, short stairs east end of north wall to catwalk, two-rail catwalk diagonal bracing S/W/N, drop siding lower cab, stove pipe south slope, entry north end of east wall (4-light door), four 4-light windows south of entry, other three walls five 4-light windows each, centre casement, flagpole NE corner. Photos in Text PDF.
MATCH: score 79.5, name-sim 1.00, dist 0.5m but outline only 11.8m2 (3.9x3.1m) vs documented 4.27m cab + catwalk; cab modelled at documented size centred on anchor, flagged too-small.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: White cab and light cedar pyramidal roof on a dark mortared-stone foundation with coursing and joints, apex cube removed; four-light door separated from the four east windows, five four-light windows on other walls; north stairs attached to the catwalk with stringers; NE flagpole added; two-rail railing with diagonal bracing. Outline remains footprintProblem too-small; cab at documented 14x14 ft.
"""
import math, sys
from pathlib import Path
REF="100002296"; NAME='Salmon Mountain Lookout'; GERS="565417a7-b90e-4be0-a310-924db6e2f5be"
ANG=0; EAVE=3.9; TOTAL=5.9
MU0=-2.14; MU1=2.14; MV0=-2.14; MV1=2.14; W=MU1-MU0; D=MV1-MV0
WALL=[0.93,0.92,0.90,1]; ROOF=[0.72,0.62,0.48,1]; ACCENT=[0.14,0.11,0.09,1]; TEXTURE="clapboard"
ANCHOR=(-114.8367427,45.616932575)
FOOTPRINTS=[{'gersId': '565417a7-b90e-4be0-a310-924db6e2f5be', 'version': 1, 'outline': [[-114.8367189, 45.6169472], [-114.8367682, 45.6169457], [-114.8367665, 45.616918], [-114.8367172, 45.6169194], [-114.8367189, 45.6169472]]}]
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


    s.walls(-2.5,2.5,-2.5,2.5,0,1.08,mat='accent')
    for h in (0.26,0.54,0.82):
        s.band(-2.5,2.5,-2.5,2.5,h,h+0.07,mat='roof',off=0.06)
    for u in (-1.8,-0.9,0,0.9,1.8):
        s.box(u-0.05,u+0.05,-2.62,-2.5,0,1.08,mat='roof')
        s.box(u-0.05,u+0.05,2.5,2.62,0,1.08,mat='roof')
        s.box(-2.62,-2.5,u-0.05,u+0.05,0,1.08,mat='roof')
        s.box(2.5,2.62,u-0.05,u+0.05,0,1.08,mat='roof')
    s.box(-3.0,3.0,-3.0,3.0,1.08,1.3,mat='accent')
    s.walls(-2.14,2.14,-2.14,2.14,1.3,3.9)
    s.band(-2.14,2.14,-2.14,2.14,1.3,2.08,mat='wall',off=0.06)
    for h in (1.52,1.74,1.96):
        s.band(-2.14,2.14,-2.14,2.14,h,h+0.05,mat='roof',off=0.075)
    s.pyramid(0,0,2.68,2.68,3.9,5.45)
    s.cyl(0.4,-1.3,0.11,4.55,5.9,mat='accent',seg=8)
    for seg in (segN(-2.14,2.14,2.14),segS(-2.14,2.14,-2.14),segW(-2.14,-2.14,2.14)):
        wins(seg,[-1.62,-0.81,0,0.81,1.62],0.68,2.18,3.65,vbars=3,bars=0)
    E=segE(2.14,-2.14,2.14)
    wins(E,[-1.62,-0.81,0,0.81],0.68,2.18,3.65,vbars=3,bars=0)
    s.box(2.12,2.30,1.12,2.12,1.3,3.72,mat='wall')
    win(E,1.62,0.82,1.38,3.65,vbars=3,bars=0)
    for a,b in (((-2.95,-2.95),(2.95,-2.95)),((-2.95,2.95),(-2.95,-2.95)),((2.95,2.95),(-2.95,2.95)),((2.95,-2.95),(2.95,2.95))):
        s.rail((a,b),1.3,2.3,n=11)
        s.rail((a,b),1.74,1.84,n=2)
    def brace(p,q):
        a=s.T(*p[:2]); b=s.T(*q[:2])
        s.B.g.quad('accent',[a[0],p[2],-a[1]],[b[0],q[2],-b[1]],[b[0],q[2]+0.18,-b[1]],[a[0],p[2]+0.18,-a[1]])
    for p,q in (((-2.95,-2.95),(-1.9,-2.95)),((-2.95,2.95),(-2.95,1.9)),((2.95,2.95),(1.9,2.95))):
        brace((p[0],p[1],1.38),(q[0],q[1],2.22))
    for i in range(5):
        s.box(1.55,2.85,3.0+i*0.36,3.34+i*0.36,0.95-i*0.24,1.12-i*0.24,mat='accent')
    brace((1.62,4.85,0.05),(1.62,3.0,1.25)); brace((2.78,4.85,0.05),(2.78,3.0,1.25))
    s.cyl(3.25,3.25,0.045,0,6.4,mat='accent',seg=8)
    s.box(3.02,3.48,3.02,3.48,0,0.35,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9m/total 5.9m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
