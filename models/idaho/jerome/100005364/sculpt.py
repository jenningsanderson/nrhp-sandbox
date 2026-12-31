#!/usr/bin/env python3
"""Greenwood School (100005364), 2398 East 990 South, Hazelton, Idaho.
Evidence read/viewed: SHPO substitute (NPS Text/Photos not digitized, placeholder PNG): 2020 nomination Section 7 + Photos 3-7 viewed. One-story Craftsman cross-gable school c.1914, main massing approx 50x60ft, faces south, clapboard walls, shingle gables with stickwork, wide eaves/exposed rafters, cupola with pyramidal roof and louvered openings over south entry, projecting south gable bay flanked by shed-roof bays, small gabled portico (later) over double-door entry with 20-light transom, east/west side-gable elevations each with three pairs of classroom windows and louvered gable opening, shed bays with three 6/1 windows each, NE round-arch gabled entry (plain modelled), north rear wall plain with two small windows, three interior brick chimneys, basalt foundation. Photo 3 south+west looking northeast; Photo 6 east looking west; Photo 7 south+east looking northwest.
MATCH: Point-in-footprint score 90; outline 17.3x18.9m vs documented 15.2x18.3m, identity verified by address/dims/south front. Candidate 1dc12440-367d-48b5-9f2b-ead634917e58 v4 score 90.0 dist 0.0m area 288.6m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.0501332, 42.5767902], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="100005364"; NAME='Greenwood School'; GERS="1dc12440-367d-48b5-9f2b-ead634917e58"
ANG=0; EAVE=4.2; TOTAL=9.6
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.35, 0.38, 0.34, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.0501332,42.5767902)
FOOTPRINTS=[{'gersId': '1dc12440-367d-48b5-9f2b-ead634917e58', 'version': 4, 'outline': [[-114.050134, 42.576858], [-114.050134, 42.576824], [-114.050235, 42.576826], [-114.050238, 42.576689], [-114.050031, 42.576687], [-114.050027, 42.576857], [-114.050134, 42.576858]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000bb9a3c6535835cc0ce37a27bd6494540bb9a3c6535835cc022c66b5ed54945405587dc0c37835cc0c2bd326fd54945400dc1711937835cc0427bf5f1d0494540513239b533835cc0a1832ee1d0494540b03a72a433835cc0fdbb3e73d6494540bb9a3c6535835cc0ce37a27bd6494540",-114.0501332,42.5767902)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+1.0; X1=X0+15.2; Y0=V0+0.3; Y1=Y0+18.3; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 plinth(s,0.45)
 s.walls(X0,X1,Y0+3.0,Y1-3.0,0.3,EAVE)
 s.roof_gable(X0,X1,Y0+3.0,Y1-3.0,EAVE,7.0,axis='u',over=0.55,gable='wall')
 s.walls(CX-3.6,CX+3.6,Y0,Y1,0.3,EAVE)
 s.roof_gable(CX-3.6,CX+3.6,Y0,Y1,EAVE,7.3,axis='v',over=0.55,gable='wall')
 for sx in (-1,1):
  a=CX+sx*3.6; b=X0 if sx<0 else X1
  s.walls(min(a,b),max(a,b),Y0+0.3,Y0+3.2,0.3,3.4)
  s.roof_shed_v(min(a,b),max(a,b),Y0+0.3,Y0+3.2,3.0,3.7,over=0.3)
 s.walls(CX-1.4,CX+1.4,Y0-1.5,Y0+0.2,0.3,3.1)
 s.roof_gable(CX-1.4,CX+1.4,Y0-1.5,Y0+0.2,3.1,4.0,axis='v',over=0.3,gable='trim')
 s.walls(X1-0.2,X1+1.3,Y1-4.2,Y1-1.2,0.3,3.2)
 s.roof_gable(X1-0.2,X1+1.3,Y1-4.2,Y1-1.2,3.2,4.3,axis='u',over=0.3,gable='trim')
 s.box(CX-1.0,CX+1.0,Y0+2.2,Y0+4.2,6.7,8.3,mat='trim')
 s.pyramid(CX,Y0+3.2,1.45,1.45,8.3,9.6)

def openings(s):
 s.B.c=s.T(CX,CY)
 s.win(((CX-3.6,Y0),(CX+3.6,Y0)),0.5,1.7,0.45,2.9,'door')
 s.win(((CX-3.6,Y0),(CX+3.6,Y0)),0.5,1.7,3.15,3.95)
 for u in (X0,X1):
  win_v(s,u,[.42,.52,.62],1.5,1.3,3.5,a=Y0,b=Y1)
  win_v(s,u,[.17],1.9,1.3,3.1,a=Y0,b=Y1)
  s.win(((u,CY-0.5),(u,CY+0.5)),0.5,0.7,5.2,6.1)
 win_u(s,Y1,[.35,.65],0.9,1.8,3.0,a=X0,b=X1)
 s.win(((X1+1.3,Y1-4.2),(X1+1.3,Y1-1.2)),0.5,1.4,0.45,2.8,'door')

def details(s):
 s.band(X0,X1,Y0+3.0,Y1-3.0,0.3,0.85,mat='trim',off=0.08)
 for (u,v) in [(CX-2.5,Y0+6.5),(CX+2.8,Y1-5.5),(CX,Y1-1.2)]: s.chimney(u,v,6.2,8.0,w=0.65,mat='roof')
 s.steps(((CX-3.6,Y0-1.5),(CX+3.6,Y0-1.5)),0.5,w=2.2,top=0.45,n=3)
 s.brackets(((CX-3.6,Y0),(CX+3.6,Y0)),4.05,n=6)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
