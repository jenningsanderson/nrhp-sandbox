#!/usr/bin/env python3
"""Vipham, Thomas, House (83002314), 313 E. Ave. D, Jerome, Idaho.
Evidence read/viewed: Section 7 + photo viewed from northwest. 1920 one-story house approx 30ft square, brick on high lava-rock foundation, lot slopes rear (one story street, two rear), shingled hipped roof wide enclosed stuccoed eaves, lava foundation wraps front as low porch walls for full inset porch, piers corners/entrance, concrete belt course dividing stone/brick and porch coping, Flemish-bond patterned red brick, tall square interior brick chimney corbelled cap, larger outset side chimney, four square brick porch columns, concrete lintels/sills, brick planters flanking centred steps.
MATCH: Outline 10.4x15.3m at 2.2m, address 313 E Ave D; documented 9.1m square inset north/front, south remainder low plinth (rear slope), never filled. Candidate e1464593-321d-4a20-bebb-9bdddd14f372 v4 score 37.8 dist 2.2m area 151.6m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5139672, 42.720052], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002314"; NAME='Vipham, Thomas, House'; GERS="e1464593-321d-4a20-bebb-9bdddd14f372"
ANG=0; EAVE=3.6; TOTAL=5.9
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-114.5139672,42.720052)
FOOTPRINTS=[{'gersId': 'e1464593-321d-4a20-bebb-9bdddd14f372', 'version': 4, 'outline': [[-114.514031, 42.7199851], [-114.5139077, 42.719983], [-114.5139034, 42.7201189], [-114.5140267, 42.720121], [-114.514031, 42.7199851]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000558847e2e5a05cc0bc0dc578285c4540682a1fdde3a05cc086562767285c4540681316cbe3a05cc0a25d2adb2c5c454055713ed0e5a05cc0d714c8ec2c5c4540558847e2e5a05cc0bc0dc578285c4540",-114.5139672,42.720052)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+0.6; X1=X0+9.1; Y1=V1-0.2; Y0=Y1-9.1; CX=(X0+X1)/2; CY=(Y0+Y1)/2

def win_u(s,v,fs,w,h0,h1,a=None,b=None):
    a=U0 if a is None else a; b=U1 if b is None else b
    for f in fs: s.win(((a,v),(b,v)),f,w,h0,h1)
def win_v(s,u,fs,w,h0,h1,a=None,b=None):
    a=V0 if a is None else a; b=V1 if b is None else b
    for f in fs: s.win(((u,a),(u,b)),f,w,h0,h1)


def plinth(s,h):
    # low plinth over footprint outline, ear-clipped cap (concave-safe)
    s.prism(PTS,0,h,mat='trim')
    pts=[list(q) for q in PTS]
    area=sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
    if area<0: pts=pts[::-1]
    def cross(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def inside(p,a,b,c):
        return cross(a,b,p)>=0 and cross(b,c,p)>=0 and cross(c,a,p)>=0
    idx=list(range(len(pts))); guard=0
    while len(idx)>3 and guard<500:
        guard+=1; done=False
        for k in range(len(idx)):
            i0,i1,i2=idx[k-1],idx[k],idx[(k+1)%len(idx)]
            a,b,c=pts[i0],pts[i1],pts[i2]
            if cross(a,b,c)<=0: continue
            if any(inside(pts[j],a,b,c) for j in idx if j not in (i0,i1,i2)): continue
            s.B.g.triangle('trim',P(s.T(*a),h),P(s.T(*b),h),P(s.T(*c),h))
            del idx[k]; done=True; break
        if not done: break
    if len(idx)==3:
        a,b,c=[pts[j] for j in idx]
        s.B.g.triangle('trim',P(s.T(*a),h),P(s.T(*b),h),P(s.T(*c),h))
def shed_dormer(s,u,v,face,w,base,top,depth=2.0):
    # wide shed-roof dormer, front at (u,v) facing face, body into roof
    if face=='S':
        s.walls(u-w/2,u+w/2,v,v+depth,base,top,sides='EWS')
        s.roof_shed_v(u-w/2,u+w/2,v,v+depth,top,top+0.75,over=0.18)
        for f in [.2,.5,.8]: s.win(((u-w/2,v),(u+w/2,v)),f,w*0.2,base+0.25,top-0.2)
    elif face=='E':
        s.walls(u-depth,u,v-w/2,v+w/2,base,top,sides='NSE')
        s.roof_shed_u(u-depth,u,v-w/2,v+w/2,top+0.75,top,over=0.18)
        for f in [.2,.5,.8]: s.win(((u,v-w/2),(u,v+w/2)),f,w*0.2,base+0.25,top-0.2)
    else:
        s.walls(u,u+depth,v-w/2,v+w/2,base,top,sides='NSW')
        s.roof_shed_u(u,u+depth,v-w/2,v+w/2,top,top+0.75,over=0.18)
        for f in [.2,.5,.8]: s.win(((u,v-w/2),(u,v+w/2)),f,w*0.2,base+0.25,top-0.2)

def massing(s):
 plinth(s,0.35)
 s.walls(X0,X1,Y0+2.4,Y1,0.9,EAVE)
 s.walls(X0,X1,Y0+2.4,Y1,0.2,0.95,mat='roof')
 s.roof_hip(X0,X1,Y0,Y1,EAVE,TOTAL,2.6,over=0.65)
 s.walls(X0,X1,Y0,Y0+2.4,0.2,0.95,mat='roof')
 s.box(X0-0.16,X1+0.16,Y0-0.16,Y0+0.2,0.15,1.05,mat='roof')
 s.box(X0-0.16,X0+0.2,Y0,Y0+2.4,0.15,1.05,mat='roof')
 s.box(X1-0.2,X1+0.16,Y0,Y0+2.4,0.15,1.05,mat='roof')
 s.box(X0-0.22,X1+0.22,Y0-0.22,Y0+0.26,1.05,1.22,mat='trim')
 s.box(X0-0.14,X1+0.14,Y1-0.05,Y1+0.3,0.1,1.5,mat='roof')

def openings(s):
 s.B.c=s.T(CX,CY)
 s.win(((X0,Y0+2.4),(X1,Y0+2.4)),0.5,1.15,0.95,3.15,'door')
 win_u(s,Y0+2.4,[.2,.8],1.35,1.35,3.15,a=X0,b=X1)
 win_v(s,X0,[.3,.7],1.05,1.35,3.1,a=Y0+2.4,b=Y1)
 win_v(s,X1,[.3,.7],1.05,1.35,3.1,a=Y0+2.4,b=Y1)
 win_u(s,Y1,[.35,.65],1.05,1.35,3.1,a=X0,b=X1)

def details(s):
 s.band(X0,X1,Y0+2.4,Y1,0.9,1.22,mat='trim',off=0.24)
 s.box(CX-2.1,CX-1.15,Y0-0.75,Y0-0.05,0.2,0.95,mat='wall')
 s.box(CX+1.15,CX+2.1,Y0-0.75,Y0-0.05,0.2,0.95,mat='wall')
 win_u(s,Y1+0.3,[.3,.7],0.95,0.45,1.25,a=X0,b=X1)
 for u in (X0+0.45,CX-1.15,CX+1.15,X1-0.45): s.box(u-0.26,u+0.26,Y0+0.15,Y0+0.67,1.0,EAVE,mat='wall')
 s.steps(((X0,Y0),(X1,Y0)),0.5,w=1.9,top=0.95,n=4)
 s.chimney(CX+1.6,CY+1.4,4.4,7.0,w=0.75,mat='wall')
 s.box(X1,X1+0.7,CY-0.4,CY+0.5,0.2,6.2,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
