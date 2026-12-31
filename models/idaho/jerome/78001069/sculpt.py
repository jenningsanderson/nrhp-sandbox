#!/usr/bin/env python3
"""Jerome National Bank (78001069), 100 E. Main St., Jerome, Idaho.
Evidence read/viewed: Section 7 + photo viewed (front and side from southwest). 1920-21 Neoclassical Revival bank, 50x125ft, white terra-cotta veneer, front on Main St (south) two stories, rear three stories on sloping Lincoln Ave, engaged fluted columns demarcate three front and eight side bays, denticulated entablature/wreathed frieze between stories, simple cornice and parapet, large glass windows dominate, side round-arch entry with keystone and ornate lintel (plain flat sash modelled), front entrance remodelled 1950s.
MATCH: Chosen outline 18.6x37.5m at 11.6m; documented 15.2x38.1m inset west-aligned in outline, east remainder low plinth, never filled. Rejected 4038m2 merged block south across Main and western neighbour by address/dims. Candidate 31dda6a1-7c06-4ced-aaa4-4aebba78b095 v2 score 28.4 dist 11.6m area 684.0m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5182389, 42.7244253], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="78001069"; NAME='Jerome National Bank'; GERS="31dda6a1-7c06-4ced-aaa4-4aebba78b095"
ANG=0; EAVE=8.6; TOTAL=9.4
WALL=[0.84, 0.81, 0.74, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-114.5182389,42.7244253)
FOOTPRINTS=[{'gersId': '31dda6a1-7c06-4ced-aaa4-4aebba78b095', 'version': 2, 'outline': [[-114.5181251, 42.7245935], [-114.5183491, 42.7245948], [-114.5183527, 42.724257], [-114.5181287, 42.7242558], [-114.5181251, 42.7245935]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000027ef2df628a15cc074b2d47abf5c45404e1ab4a12ca15cc0036dbc85bf5c4540c592cdb02ca15cc015731074b45c45409e67470529a15cc01b78ff69b45c454027ef2df628a15cc074b2d47abf5c4540",-114.5182389,42.7244253)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0; X1=X0+15.2; Y0=V0; Y1=Y0+37.5; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 s.walls(X0,X1,Y0,Y1,0.2,EAVE)
 s.box(X0-0.25,X1+0.25,Y0-0.25,Y1+0.25,EAVE,TOTAL,mat='wall')
 s.box(X0+0.7,X1-0.7,Y0+0.7,Y1-0.7,TOTAL-0.45,TOTAL-0.22,mat='roof')

def openings(s):
 s.B.c=s.T(CX,CY)
 win_u(s,Y0,[.18,.5,.82],3.4,0.5,4.6,a=X0,b=X1)
 win_u(s,Y0,[.18,.5,.82],2.2,5.6,7.9,a=X0,b=X1)
 s.win(((X0,Y0),(X1,Y0)),0.5,1.9,0.35,3.2,'door')
 for f in [.08,.20,.32,.44,.56,.68,.80,.92]:
  win_v(s,X0,[f],2.6,0.6,4.6,a=Y0,b=Y1)
  win_v(s,X0,[f],1.5,5.6,7.9,a=Y0,b=Y1)
 win_v(s,X1,[.2,.45,.7,.9],1.6,1.0,4.2,a=Y0,b=Y1)
 win_u(s,Y1,[.3,.7],1.6,1.0,4.2,a=X0,b=X1)
 s.win(((X0,Y0+4.5),(X0,Y0+9.5)),0.5,1.6,0.35,3.4,'door')

def details(s):
 s.band(X0,X1,Y0,Y1,4.8,5.45,mat='trim',off=0.38)
 s.band(X0,X1,Y0,Y1,7.95,8.65,mat='trim',off=0.45)
 s.band(X0,X1,Y0,Y1,8.65,9.05,mat='trim',off=0.3)
 for i in range(25):  # dentil row, front + west
  u=X0+0.4+i*(X1-X0-0.8)/24; s.box(u-0.11,u+0.11,Y0-0.52,Y0-0.3,7.62,7.95,mat='trim')
 for i in range(49):
  v=Y0+0.4+i*(Y1-Y0-0.8)/48; s.box(X0-0.52,X0-0.3,v-0.11,v+0.11,7.62,7.95,mat='trim')
 for f in [0,.34,.66,1.0]:
  u=X0+(X1-X0)*f
  s.box(u-0.48,u+0.48,Y0-0.55,Y0+0.02,0.2,EAVE,mat='trim')
  s.box(u-0.62,u+0.62,Y0-0.68,Y0+0.02,7.55,8.05,mat='trim')
  s.box(u-0.62,u+0.62,Y0-0.68,Y0+0.02,0.2,0.85,mat='trim')
  for g in (-0.24,0.0,0.24): s.box(u+g-0.035,u+g+0.035,Y0-0.6,Y0-0.52,0.9,7.5,mat='roof')
 for i in range(9):
  v=Y0+(Y1-Y0)*i/8
  s.box(X0-0.55,X0+0.02,v-0.48,v+0.48,0.2,EAVE,mat='trim')
  s.box(X0-0.68,X0+0.02,v-0.62,v+0.62,7.55,8.05,mat='trim')
  s.box(X0-0.68,X0+0.02,v-0.62,v+0.62,0.2,0.85,mat='trim')
  for g in (-0.24,0.0,0.24): s.box(X0-0.6,X0-0.52,v+g-0.035,v+g+0.035,0.9,7.5,mat='roof')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
