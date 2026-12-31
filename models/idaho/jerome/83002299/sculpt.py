#!/usr/bin/env python3
"""Allton Building (83002299), 160 E. Main St., Jerome, Idaho.
Evidence read/viewed: Section 7 + photos viewed (southwest front; northeast rear). 1909 one-story flat-roofed store facing south on Main, 25x60ft, west and north walls exposed lava masonry (west painted white), front and east white pressed-brick veneer, outset brick columns with concrete coping on south/east, display window with later black/white tile surround, east door with transom and wide former warehouse opening and segmental-arch window (plain flat sash), casement windows six panes below/four above, basement with north graded entrance and double door, small shed-roof frame structure at rear.
MATCH: Merged 2274m2 Main St block outline; documented 7.6x18.3m inset at east lobe by NRHP point/address (160 E Main, east of bank), remainder low plinth, never filled. Rejected eastern 1319m2 block 24m away as neighbouring merged mass. Candidate 6d0be489-ac5b-4af1-b846-9da7d90db34b v2 score 36.2 dist 3.8m area 2274.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5173107, 42.7244562], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002299"; NAME='Allton Building'; GERS="6d0be489-ac5b-4af1-b846-9da7d90db34b"
ANG=0; EAVE=4.4; TOTAL=4.9
WALL=[0.26, 0.21, 0.18, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5173107,42.7244562)
FOOTPRINTS=[{'gersId': '6d0be489-ac5b-4af1-b846-9da7d90db34b', 'version': 2, 'outline': [[-114.5177655, 42.7245422], [-114.5178573, 42.7245407], [-114.5178531, 42.7242615], [-114.5173876, 42.7242567], [-114.5172787, 42.7243744], [-114.5171143, 42.724376], [-114.5171121, 42.7242583], [-114.5169178, 42.7242599], [-114.5169221, 42.7245611], [-114.5170225, 42.7245595], [-114.5170225, 42.7245956], [-114.5171249, 42.7245924], [-114.5171228, 42.7244591], [-114.5172872, 42.7244607], [-114.5174196, 42.7246018], [-114.5177634, 42.7245987], [-114.5177655, 42.7245422]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000d05fe81123a15cc034c97eccbd5c4540acdff19224a15cc07b8fe9bfbd5c45407628548124a15cc03e20d099b45c4540c856e1e01ca15cc056348c71b45c4540b7da1e181ba15cc0a207e34cb85c4540d0b2936618a15cc0ef004f5ab85c45406b77595d18a15cc0a42df87eb45c4540196e652e15a15cc0f126648cb45c454019856e4015a15cc0163a0a6bbe5c4540f4328ae516a15cc0c8409e5dbe5c4540f4328ae516a15cc0aa69728cbf5c4540a05c099318a15cc00f779a71bf5c454005813a8a18a15cc011e56613bb5c4540eca8c53b1ba15cc05fded220bb5c4540cd1319671da15cc0b6cf74c0bf5c45403684190923a15cc0b09c73a6bf5c4540d05fe81123a15cc034c97eccbd5c4540",-114.5173107,42.7244562)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X1=U1-0.2; X0=X1-7.6; Y0=V0+0.2; Y1=Y0+18.3; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 plinth(s,0.3)
 s.walls(X0,X1,Y0,Y1,0.2,EAVE)
 s.box(X0-0.2,X1+0.2,Y0-0.2,Y1+0.2,EAVE,TOTAL,mat='roof')
 s.box(X0-0.22,X0+0.02,Y0,Y1,0.2,EAVE,mat='trim')
 s.box(X0-0.1,X1+0.1,Y0-0.26,Y0+0.02,0.2,EAVE,mat='trim')
 s.box(X1-0.02,X1+0.26,Y0,Y1,0.2,EAVE,mat='trim')
 s.box(X0-0.34,X1+0.34,Y0-0.34,Y0+0.02,EAVE,EAVE+0.32,mat='trim')
 s.box(X1-0.02,X1+0.34,Y0,Y1,EAVE,EAVE+0.32,mat='trim')
 s.walls(X0+3.8,X1,Y1,Y1+3.2,0,2.6,mat='trim')
 s.roof_shed_v(X0+3.8,X1,Y1,Y1+3.2,2.9,2.5,over=0.2)

def openings(s):
 s.B.c=s.T(CX,CY)
 win_u(s,Y0,[.38],3.6,0.7,3.3,a=X0,b=X1)
 s.win(((X0,Y0),(X1,Y0)),0.82,1.2,0.3,3.0,'door')
 win_v(s,X1,[.18,.5,.82],1.3,1.1,3.2,a=Y0,b=Y1)
 s.win(((X1,Y0),(X1,Y1)),0.18,1.2,0.3,3.0,'door')
 win_v(s,X0,[.3,.65],1.1,1.4,3.2,a=Y0,b=Y1)
 win_u(s,Y1,[.3],1.1,1.6,3.2,a=X0,b=X1)
 s.win(((X0,Y1),(X1,Y1)),0.3,1.8,-0.1,1.4,'door')

def details(s):
 for f in [0,.5,1.0]: s.box(X0+(X1-X0)*f-0.3,X0+(X1-X0)*f+0.3,Y0-0.3,Y0+0.05,0.2,EAVE+0.25,mat='trim')
 for f in [0,.34,.67,1.0]: s.box(X1-0.05,X1+0.3,Y0+(Y1-Y0)*f-0.3,Y0+(Y1-Y0)*f+0.3,0.2,EAVE+0.25,mat='trim')
 s.chimney(X0+1.2,Y1-2.0,EAVE,5.9,w=0.7,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 4.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
