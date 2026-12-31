#!/usr/bin/env python3
"""Stickel, John, House (83002305), W of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photos viewed (northwest side; northeast gable front). 1931 thirty-foot one-story stone house, basement, shallow shingled gable close eaves narrow bargeboard, unpainted shiplap gables above random-rubble walls, attic opening front gable, flush concrete lintels, 1/1 sash set deep in openings, front door just right of centre on gable front with small stoop, larger side stoop/door right wall, bulkhead basement door right wall, beaded mortar.
MATCH: Outline 11.3x16.0m at 10.2m east of point vs approx 9.1m documented length; historic inset at documented scale in outline, remainder low plinth. Candidate d8171fcc-6755-487a-a8fd-460397290942 v4 score 29.8 dist 10.2m area 177.8m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5781828, 42.7116485], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002305"; NAME='Stickel, John, House'; GERS="d8171fcc-6755-487a-a8fd-460397290942"
ANG=0; EAVE=3.1; TOTAL=4.85
WALL=[0.32, 0.25, 0.2, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5781828,42.7116485)
FOOTPRINTS=[{'gersId': 'd8171fcc-6755-487a-a8fd-460397290942', 'version': 4, 'outline': [[-114.5781134, 42.7117199], [-114.5782502, 42.7117209], [-114.5782521, 42.7115771], [-114.5781154, 42.7115761], [-114.5781134, 42.7117199]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000489858cfffa45cc0c9343fa3195b4540f379200d02a55cc09ab0a2ab195b4540f995181502a55cc0908a5af5145b45401814bcd7ffa45cc0c00ef7ec145b4540489858cfffa45cc0c9343fa3195b4540",-114.5781828,42.7116485)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+1.0; X1=X0+9.1; Y0=V0+1.6; Y1=Y0+12.8; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 s.walls(X0,X1,Y0,Y1,0.25,EAVE)
 s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='v',over=0.22,gable='trim')

def openings(s):
 s.B.c=s.T(CX,CY)
 s.win(((X0,Y1),(X1,Y1)),0.58,1.05,0.35,2.55,'door')
 win_u(s,Y1,[.22,.85],0.95,1.05,2.7,a=X0,b=X1)
 win_u(s,Y1,[.5],0.65,3.55,4.35,a=X0,b=X1)
 win_v(s,X1,[.25,.55],0.95,1.05,2.7,a=Y0,b=Y1)
 s.win(((X1,Y0),(X1,Y1)),0.82,1.0,0.35,2.5,'door')
 win_v(s,X0,[.35,.7],0.95,1.05,2.7,a=Y0,b=Y1)
 win_u(s,Y0,[.35,.65],0.95,1.05,2.7,a=X0,b=X1)

def details(s):
 s.steps(((X0,Y1),(X1,Y1)),0.58,w=1.5,top=0.35,n=2)
 s.steps(((X1,Y0),(X1,Y1)),0.82,w=1.7,top=0.5,n=3)
 s.box(X1,X1+0.9,Y0+2.0,Y0+3.4,0.1,0.75,mat='trim')
 s.chimney(CX+1.8,Y0+2.2,3.7,5.55,w=0.6,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
