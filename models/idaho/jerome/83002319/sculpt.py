#!/usr/bin/env python3
"""Blessing, Carl, Outbuildings (83002319), NW of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photo viewed from north (smoke house). 1918 smoke house and cellar side by side east of farm residence on lava outcropping; cellar left 20x26ft, bulkhead door down steps to dirt floor, perpendicular unpointed rubble walls about 8ft tall; smoke house right approx 9x9ft about 8ft tall centred wooden plank door, dirt floor below grade; dugout between approx 5ft wide/high/deep with stone back/shared walls; boards/straw/tin/dirt rounded roofs about a foot of dirt; railroad-tie door frames; grapevine cover.
MATCH: Outline 11.5x13.3m at 8.1m contains side-by-side outbuildings; modelled cellar+dugout+smoke house at documented sizes inset in outline, one-of-several complex in one footprint. Candidate 1eb120bf-2827-4bb8-ad1c-c5883b389c83 v4 score 31.9 dist 8.1m area 139.6m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5916636, 42.7531475], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002319"; NAME='Blessing, Carl, Outbuildings'; GERS="1eb120bf-2827-4bb8-ad1c-c5883b389c83"
ANG=0; EAVE=2.45; TOTAL=3.15
WALL=[0.32, 0.25, 0.2, 1]; ROOF=[0.47, 0.44, 0.33, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5916636,42.7531475)
FOOTPRINTS=[{'gersId': '1eb120bf-2827-4bb8-ad1c-c5883b389c83', 'version': 4, 'outline': [[-114.5917243, 42.7530737], [-114.591586, 42.7530758], [-114.5915893, 42.7531939], [-114.5916778, 42.7531925], [-114.5916773, 42.7531748], [-114.5917271, 42.7531741], [-114.5917243, 42.7530737]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000e72f99cfdea55cc0267d10b86460454060b1868bdca55cc05b34aec964604540770a5e99dca55cc0fa0560a8686045403b31900cdea55cc0d68ba19c686045404752770adea55cc0ee152708686045400baa57dbdea55cc0ddd8470268604540e72f99cfdea55cc0267d10b864604540",-114.5916636,42.7531475)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+0.7; Y1=V1-1.0; Y0=Y1-7.9; CX=(U0+U1)/2; CY=(Y0+Y1)/2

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

def mound(s,x0,x1,y0,y1,base,top):
    # earth-covered mound: profile across u, stone end walls at v ends
    xm=(x0+x1)/2; hx=(x1-x0)/2; prof=[]
    for i in range(13):
        t=-1+2*i/12; prof.append((t,base+(top-base)*(max(0.0,1-t*t)**0.55)))
    for (t0,h0),(t1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad('roof',(s.T(xm+t0*hx,y0),h0),(s.T(xm+t1*hx,y0),h1),(s.T(xm+t1*hx,y1),h1),(s.T(xm+t0*hx,y1),h0))
    for y in (y0,y1):
        for (t0,h0),(t1,h1) in zip(prof,prof[1:]):
            s.B.g.triangle('wall',P(s.T(xm+t0*hx,y),h0),P(s.T(xm+t1*hx,y),h1),P(s.T(xm,y),base))

def massing(s):
 plinth(s,0.3)
 mound(s,X0,X0+6.1,Y0,Y1-0.85,0.2,3.15)
 mound(s,X0+7.6,X0+10.3,Y1-2.7,Y1-0.85,0.2,3.0)
 s.box(X0+0.25,X0+5.85,Y1-0.95,Y1-0.55,0.15,2.45,mat='wall')
 s.box(X0+7.85,X0+10.05,Y1-0.95,Y1-0.55,0.15,2.45,mat='wall')
 s.box(X0+0.1,X0+6.0,Y1-1.05,Y1-0.45,2.45,2.62,mat='roof')
 s.box(X0+7.7,X0+10.2,Y1-1.05,Y1-0.45,2.45,2.62,mat='roof')
 s.walls(X0+6.1,X0+7.6,Y1-1.6,Y1,0.2,2.2)
 s.box(X0+6.1,X0+7.6,Y1-1.6,Y1,2.2,2.75,mat='roof')

def openings(s):
 s.B.c=s.T(CX,CY)
 s.win(((X0,Y1-0.55),(X0+6.1,Y1-0.55)),0.5,1.6,0.2,2.3,'door')
 s.win(((X0+7.6,Y1-0.55),(X0+10.3,Y1-0.55)),0.5,1.15,0.2,2.3,'door')
 s.win(((X0+6.1,Y1),(X0+7.6,Y1)),0.5,0.95,0.25,1.95,'door')

def details(s):
 s.steps(((X0,Y1-0.4),(X0+6.1,Y1-0.4)),0.5,w=2.0,top=0.55,n=3)
 for u,w in ((X0+3.05,0.95),(X0+8.95,0.72)):
  s.box(u-w-0.14,u-w+0.14,Y1-0.72,Y1-0.38,0.15,2.45,mat='trim')
  s.box(u+w-0.14,u+w+0.14,Y1-0.72,Y1-0.38,0.15,2.45,mat='trim')
  s.box(u-w-0.14,u+w+0.14,Y1-0.72,Y1-0.38,2.3,2.55,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.45m/total 3.15m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
