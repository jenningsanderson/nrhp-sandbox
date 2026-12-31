#!/usr/bin/env python3
"""Riggins Motel (01000979), 615 S ID 95, Riggins, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). Riggins Motel complex: two cottages + three multi-unit sections (18 rooms) U-drive; matched footprint is cottage #613 (1946, ~35x20ft, square side-gabled, lean-tos south+west, brick chimney centred in gable, east facade symmetrical central door flanked by casement windows of four horizontal lights, fixed windows N/S, small gabled porch roof, exposed rafters, decorative verge boards, vertical tongue-and-groove gable siding with scalloped border, shiplap/aluminum siding, asphalt roof). Photos #617/#615/#613.
MATCH: score 90 point-in-footprint, 65.1m2 = documented #613 footprint exactly; one-of-several contributing buildings, only matched cottage modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -19.2deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Casement and fixed windows rebuilt with four horizontal lights and wood trim; brick chimney centred in the gable; decorative verge boards, exposed rafter tails and vertical tongue-and-groove gable siding band with scalloped border; porch gable thickened with bargeboards and posts; north/south fixed-window counts kept to the photographed cottage #613 only. Wider motel complex remains footprintProblem one-of-several.
"""
import math, sys
from pathlib import Path
REF="01000979"; NAME='Riggins Motel'; GERS="3e487e4b-bdd0-40ec-97a8-e4e83f4bb685"
ANG=-19.2; EAVE=3.1; TOTAL=5.9
MU0=-5.2; MU1=5.2; MV0=-3.2; MV1=3.2; W=MU1-MU0; D=MV1-MV0
WALL=[0.90,0.88,0.84,1]; ROOF=[0.34,0.32,0.30,1]; ACCENT=[0.15,0.19,0.23,1]; TEXTURE="clapboard"
ANCHOR=(-116.318121425,45.4180395)
FOOTPRINTS=[{'gersId': '3e487e4b-bdd0-40ec-97a8-e4e83f4bb685', 'version': 1, 'outline': [[-116.3180457, 45.4180511], [-116.3181701, 45.4180818], [-116.3181971, 45.4180279], [-116.3180728, 45.4179972], [-116.3180457, 45.4180511]]}]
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


    s.walls(-4.2,5.2,-3.2,3.2,0.35,3.1)
    s.band(-4.2,5.2,-3.2,3.2,0,0.4,mat='roof',off=0.07)
    s.roof_gable(-4.2,5.2,-3.2,3.2,3.1,5.0,axis='u',over=0.42)
    s.walls(-4.2,3.6,-4.5,-3.2,0.35,2.3,sides='SEW')
    s.roof_shed_v(-4.2,3.6,-4.5,-3.2,2.3,2.88,over=0.25)
    s.walls(-5.4,-4.2,-3.2,3.2,0.35,2.3,sides='SWN')
    s.roof_shed_u(-5.4,-4.2,-3.2,3.2,2.3,2.88,over=0.25)
    s.box(5.2,6.25,-1.25,1.25,0.35,0.55,mat='trim')
    s.roof_gable(4.95,6.35,-1.35,1.35,2.78,3.62,axis='u',over=0.18)
    for v in (-1.12,1.12):
        s.column(6.08,v,0.55,2.78,0.10)
        s.box(5.05,6.42,v-0.09,v+0.09,2.62,2.86,mat='trim')
    F=segE(5.2,-3.2,3.2)
    win(F,0,1.12,0.4,2.58,vbars=1,bars=0)
    wins(F,[-2.1,2.1],1.28,1.12,2.68,bars=3)
    wins(segN(-4.2,5.2,3.2),[-2.2,0.6,3.4],1.2,1.12,2.68,bars=3)
    wins(segS(-4.2,3.6,-4.5),[-2.4,0.4,2.8],1.1,1.02,2.18,bars=3)
    win(segW(-5.4,-3.2,3.2),0,1.1,0.4,2.3,vbars=1,bars=0)
    s.box(0.14,0.86,-0.36,0.36,4.15,5.75,mat='roof')
    s.box(0.03,0.97,-0.47,0.47,5.75,5.9,mat='trim')
    for u0,u1 in ((5.16,5.34),(-4.38,-4.20)):
        s.box(u0,u1,-2.55,2.55,3.12,4.2,mat='wall')
        for v in [x*0.51-2.3 for x in range(10)]:
            s.box(u0-0.03,u1+0.03,v-0.05,v+0.05,3.12,4.2,mat='trim')
        for v in [x*0.51-2.04 for x in range(9)]:
            s.cyl((u0+u1)/2,v,0.13,3.02,3.16,mat='trim',seg=8)
    for sgn in (-1,1):
        for u in [x*1.05-3.7 for x in range(9)]:
            s.box(u-0.07,u+0.07,sgn*3.2-0.28,sgn*3.2+0.28,2.88,3.08,mat='roof')
    s.band(-4.2,5.2,-3.2,3.2,2.9,3.1,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1m/total 5.9m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
