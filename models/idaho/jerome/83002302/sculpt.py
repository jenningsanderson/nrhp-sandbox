#!/usr/bin/env python3
"""Silbaugh, W. H., House (83002302), W of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photo viewed from northeast. c.1920 1.5-story bungaloid house on high foundation/ridge, original stone part approx 24x26ft, steeply pitched flared gable roof close eaves, tall narrow gable dormer centred on front roof, shed porch roof from facade eaves on tall stone porch foundation with low stone walls/piers and square white columns, daylight basement left/rear, T-shaped frame additions rear 8-18ft wide, two 1/1 windows in each gable, concrete lintels/lug sills, random rubble walls.
MATCH: Point-in-footprint score 90; outline 9.8x16.5m contains stone house north plus rear frame additions south, dims converge. Candidate 5de13401-afd2-4a41-a4b6-92bb4e377788 v4 score 90.0 dist 0.0m area 143.7m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5928538, 42.7236883], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002302"; NAME='Silbaugh, W. H., House'; GERS="5de13401-afd2-4a41-a4b6-92bb4e377788"
ANG=0; EAVE=3.4; TOTAL=7.0
WALL=[0.32, 0.25, 0.2, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5928538,42.7236883)
FOOTPRINTS=[{'gersId': '5de13401-afd2-4a41-a4b6-92bb4e377788', 'version': 4, 'outline': [[-114.5928079, 42.7237068], [-114.592832, 42.7237064], [-114.5928336, 42.7237536], [-114.5929247, 42.723752], [-114.5929199, 42.7236043], [-114.5928046, 42.7236064], [-114.5928079, 42.7237068]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000ded38b90f0a55cc048f2a66ca25c45406d01a1f5f0a55cc0f4f34b69a25c454014fe56fcf0a55cc05f2e3df5a35c454066df707af2a55cc01135d1e7a35c454072e94e66f2a55cc05bdfd1109f5c4540c67ab482f0a55cc091966f229f5c4540ded38b90f0a55cc048f2a66ca25c4540",-114.5928538,42.7236883)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+1.1; X1=X0+7.6; Y1=V1-0.2; Y0=Y1-7.9; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 plinth(s,0.4)
 s.walls(X0,X1,Y0,Y1,0.3,EAVE)
 s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='v',over=0.35,gable='trim')
 s.walls(CX-1.9,CX+1.9,V0+0.3,Y0+0.2,0.3,3.0,mat='trim')
 s.roof_gable(CX-1.9,CX+1.9,V0+0.3,Y0+0.2,3.0,4.4,axis='v',over=0.3,gable='trim')
 s.walls(X0+0.5,X1-0.5,V0+2.6,Y0+0.2,0.3,2.75,mat='roof')
 s.roof_gable(X0+0.5,X1-0.5,V0+2.6,Y0+0.2,2.75,4.0,axis='u',over=0.25,gable='trim')
 s.walls(X0,X1,Y1,Y1+2.2,0.3,2.9)
 s.roof_shed_v(X0,X1,Y1,Y1+2.2,3.5,2.9,over=0.3)
 s.box(X0,X1,Y1+1.9,Y1+2.2,0.3,1.25,mat='wall')

def openings(s):
 s.B.c=s.T(CX,CY)
 win_u(s,Y1,[.32,.68],0.95,1.2,2.9,a=X0,b=X1)
 win_u(s,Y1,[.38,.62],0.8,4.3,5.9,a=X0,b=X1)
 s.win(((X0,Y1+2.2),(X1,Y1+2.2)),0.5,1.1,0.4,2.5,'door')
 win_v(s,X1,[.3,.7],1.0,1.2,2.9,a=Y0,b=Y1)
 win_v(s,X0,[.3,.7],1.0,0.7,2.6,a=Y0,b=Y1)
 win_u(s,Y0,[.35,.65],0.9,1.2,2.8,a=X0,b=X1)

def details(s):
 s.dormer(X1-0.1,CY,'E',h_base=4.4,w=1.3,h=1.7,depth=1.3)
 s.box(X0,X1,Y1+1.9,Y1+2.25,0.3,1.3,mat='wall')
 s.box(X0,X0+0.35,Y1,Y1+2.25,0.3,1.3,mat='wall')
 s.box(X1-0.35,X1,Y1,Y1+2.25,0.3,1.3,mat='wall')
 s.box(X0-0.06,X1+0.06,Y1+1.84,Y1+2.31,1.3,1.45,mat='trim')
 for u in (X0+0.45,CX,X1-0.45):
  s.box(u-0.34,u+0.34,Y1+1.72,Y1+2.32,0.3,1.45,mat='wall')
  s.box(u-0.17,u+0.17,Y1+1.88,Y1+2.22,1.45,2.95,mat='trim')
 win_v(s,CX-1.9,[.35,.7],0.9,1.15,2.6,a=V0+0.3,b=Y0)
 win_v(s,CX+1.9,[.35,.7],0.9,1.15,2.6,a=V0+0.3,b=Y0)
 win_u(s,V0+0.3,[.5],0.95,0.4,2.5,a=CX-1.9,b=CX+1.9)
 win_u(s,V0+2.6,[.25,.75],0.9,1.1,2.5,a=X0+0.5,b=X1-0.5)
 win_v(s,X0+0.5,[.5],0.9,1.1,2.5,a=V0+2.6,b=Y0)
 win_v(s,X1-0.5,[.5],0.9,1.1,2.5,a=V0+2.6,b=Y0)
 s.steps(((X0,Y1+2.2),(X1,Y1+2.2)),0.5,w=1.8,top=0.4,n=3)
 s.chimney(CX-1.5,Y0+1.5,4.8,7.4,w=0.65,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 7.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
