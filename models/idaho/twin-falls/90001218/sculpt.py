#!/usr/bin/env python3
"""Lincoln School (90001218), 238 Seventh St., Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1937 two-story red-brick Classical Revival school, flat roof parapet centre of west facade, west five bays (centre terra-cotta entry, tripartite above, flanking five-window sets, blank outer bays with soldier-brick rectangles), north two-story arched entrance flanked by five-window sets each floor, south three bays, one-story east ell with six south windows, terra-cotta pilasters/belt course, tall chimney in photos. 1975 east addition is not the nominated building.
MATCH: score 90 point-in-footprint but outline 2361m2 merges 1937 school with 1975 east addition; historic block inset in west portion, addition not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -43deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: North arch rebuilt as recessed double door + brick spandrel + multi-pane window inside a brick arch with quoin blocks; five-wide window sets restored at readable spacing, west terra-cotta entry surround/entablature, tripartite window above and flanking first-floor sets added; centre west parapet raised with coping; chimney raised to photo height; one-story ell seated on foundation with parapet/coping and six windows on its long south face; flat roof inset inside parapet (no overhanging slab). Merged 1975-addition outline remains footprintProblem too-big; historic block only is modelled.
"""
import math, sys
from pathlib import Path
REF="90001218"; NAME='Lincoln School'; GERS="c7ae90cb-8420-405d-9841-ceec60f982ca"
ANG=-43; EAVE=8.2; TOTAL=12.6
MU0=-46; MU1=2; MV0=-11; MV1=18; W=MU1-MU0; D=MV1-MV0
WALL=[0.50,0.24,0.18,1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.15,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-114.47526189999999,42.5619645)
FOOTPRINTS=[{'gersId': 'c7ae90cb-8420-405d-9841-ceec60f982ca', 'version': 4, 'outline': [[-114.475, 42.561969], [-114.475111, 42.562046], [-114.475082, 42.562068], [-114.475563, 42.562402], [-114.475826, 42.562196], [-114.475309, 42.561838], [-114.475382, 42.561781], [-114.475208, 42.56166], [-114.475019, 42.561808], [-114.475119, 42.561877], [-114.475, 42.561969]]}]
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


    s.walls(-46,2,-11,13,0,8.2)
    s.box(-45.6,1.6,-10.6,12.6,8.12,8.32,mat='roof')
    s.walls(-46,2,-11,13,8.2,8.58,sides='NESW')
    s.band(-46,2,-11,13,8.58,8.72,mat='trim',off=0.07)
    s.box(-26,-18,-11.35,-10.85,8.2,9.35,mat='wall')
    s.box(-26.15,-17.85,-11.45,-10.75,9.35,9.52,mat='trim')
    s.walls(-34,2,13,18,0,4.2)
    s.band(-34,2,13,18,0,0.65,mat='trim',off=0.07)
    s.box(-33.6,1.6,13.3,17.6,4.1,4.28,mat='roof')
    s.walls(-34,2,13,18,4.2,4.62,sides='NESW')
    s.band(-34,2,13,18,4.62,4.76,mat='trim',off=0.07)
    wins(segN(-34,2,18),[-28,-22,-16,-10,-4,0.5],1.45,1.25,3.55,bars=1)
    s.box(-14.2,-12.6,3.9,5.5,8.0,12.45,mat='wall')
    s.box(-14.38,-12.42,3.72,5.68,12.45,12.6,mat='trim')
    F=segS(-46,2,-11)
    s.box(-23.55,-20.45,-11.30,-11.02,0.1,3.85,mat='trim')
    win(F,-22,2.0,0.2,3.25,vbars=1,bars=0)
    s.box(-23.8,-20.2,-11.42,-10.95,3.85,4.25,mat='trim')
    wins(F,[-23.7,-22,-20.3],1.05,4.65,7.45,bars=1)
    for c in (-28.2,-15.8):
        wins(F,[c-1.5,c,c+1.5],0.95,1.25,3.65,bars=1)
    for c in (-36.5,-7.5):
        wins(F,[c-3.4,c-1.7,c,c+1.7,c+3.4],0.98,1.25,3.65,bars=1)
        wins(F,[c-3.4,c-1.7,c,c+1.7,c+3.4],0.98,4.65,7.45,bars=1)
    for u in (-43.2,-0.8):
        for h0,h1 in ((1.0,3.8),(4.45,7.45)):
            s.box(u-1.9,u+1.9,-11.22,-11.03,h0,h0+0.28,mat='wall')
            s.box(u-1.9,u+1.9,-11.22,-11.03,h1-0.28,h1,mat='wall')
            s.box(u-1.9,u-1.62,-11.22,-11.03,h0,h1,mat='wall')
            s.box(u+1.62,u+1.9,-11.22,-11.03,h0,h1,mat='wall')
    for u in (-41,-30.5,-13.5,-2.5):
        s.box(u-0.34,u+0.34,-11.24,-10.98,0,8.2,mat='wall')
        s.box(u-0.46,u+0.46,-11.30,-10.95,7.45,7.85,mat='trim')
        s.box(u-0.46,u+0.46,-11.30,-10.95,0,0.55,mat='trim')
    N=segW(-46,-11,13)
    win(N,1,4.0,0.1,7.95,kind='arch',mat='wall',bars=0)
    win(N,1,2.0,0.2,3.25,vbars=1,bars=0)
    s.box(-46.28,-45.95,-0.6,2.6,3.35,4.35,mat='wall')
    win(N,1,2.3,4.5,7.35,bars=1,vbars=1)
    for v in (-1.35,3.35):
        for h in (0.7,2.1,3.5,4.9,6.3):
            s.box(-46.30,-46.02,v-0.28,v+0.28,h,h+0.55,mat='wall')
    for c in (-7.5,9.5):
        wins(N,[c-3.0,c-1.5,c,c+1.5,c+3.0],0.92,1.25,3.65,bars=1)
        wins(N,[c-3.0,c-1.5,c,c+1.5,c+3.0],0.92,4.65,7.45,bars=1)
    S=segE(2,-11,13)
    win(S,1,2.0,0.2,3.25,vbars=1,bars=0); win(S,1,2.2,4.65,7.45,bars=1)
    wins(S,[-8.9,-7.55,-6.2,-4.85,-3.5],0.88,1.25,3.65,bars=1)
    wins(S,[-8.9,-7.55,-6.2,-4.85,-3.5],0.88,4.65,7.45,bars=1)
    wins(S,[7.1,8.45,9.8,11.15,12.3],0.88,1.25,3.65,bars=1)
    wins(S,[7.1,8.45,9.8,11.15,12.3],0.88,4.65,7.45,bars=1)
    s.band(-46,2,-11,13,7.82,8.12,mat='trim',off=0.09)
    s.band(-46,2,-11,13,0,0.7,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/total 12.6m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
