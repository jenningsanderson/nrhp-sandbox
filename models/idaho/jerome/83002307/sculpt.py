#!/usr/bin/env python3
"""Thomason Rice Barn (83002307), E of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photo viewed from southeast. 1930 barn approx 40ft square, shingled roof with break/flared close eaves (rainbow/gambrel profile in photo), exposed rafters, clapboard gables above one-story stone walls, centred hay door with vertical siding below pointed hay hood, hay-mow door lower centre gable front, two small square windows lower frame front, centred full-height sliding door front and rear, single door offset left of facade with small square window, no windows right wall, three square six-pane casements left wall, deep-set windows, white-beaded mortar.
MATCH: Nearest outline 8.1x9.6m at 6.1m is too small vs documented 12.2x12.2m (ML partial roof); modelled at documented size centred on outline, footprint_problem too-small. Rejected 31.8m candidate as farther/smaller-area neighbour. Candidate e92c5bbd-c151-4d49-a869-62015ec4266b v4 score 33.9 dist 6.1m area 72.0m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.3842348, 42.6944443], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002307"; NAME='Thomason Rice Barn'; GERS="e92c5bbd-c151-4d49-a869-62015ec4266b"
ANG=0; EAVE=3.2; TOTAL=8.2
WALL=[0.26, 0.21, 0.18, 1]; ROOF=[0.48, 0.42, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.3842348,42.6944443)
FOOTPRINTS=[{'gersId': 'e92c5bbd-c151-4d49-a869-62015ec4266b', 'version': 4, 'outline': [[-114.3841895, 42.6944875], [-114.3842846, 42.6944848], [-114.38428, 42.6944011], [-114.384185, 42.6944039], [-114.3841895, 42.6944875]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000dd7d8e8f96985cc08bfd65f7e4584540d0566f1e98985cc0d8c8bfe0e45845407120240b98985cc039679f22e258454048a7ae7c96985cc0805b1c3ae2584540dd7d8e8f96985cc08bfd65f7e4584540",-114.3842348,42.6944443)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
CX=(U0+U1)/2; CY=(V0+V1)/2; X0=CX-6.1; X1=CX+6.1; Y0=CY-6.1; Y1=CY+6.1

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

def profile_roof(s,x0,x1,y0,y1,eave,ridge,axis='u',kind='gambrel'):
    # smooth gambrel/rainbow profile, ridge along axis; gable ends in trim
    if kind=='rainbow':
        prof=[]
        for i in range(13):
            t=-1+2*i/12; prof.append((t,eave+(ridge-eave)*(max(0.0,1-t*t)**0.42)))
    else:
        prof=[(-1,eave),(-0.92,eave+1.15),(-0.78,eave+2.35),(-0.58,ridge-1.15),(-0.34,ridge-0.42),(0,ridge),(0.34,ridge-0.42),(0.58,ridge-1.15),(0.78,eave+2.35),(0.92,eave+1.15),(1,eave)]
    if axis=='u':
        ym=(y0+y1)/2; hy=(y1-y0)/2
        for (t0,h0),(t1,h1) in zip(prof,prof[1:]):
            s.B.roof_quad('roof',(s.T(x0-0.3,ym+t0*(hy+0.3)),h0),(s.T(x1+0.3,ym+t0*(hy+0.3)),h0),(s.T(x1+0.3,ym+t1*(hy+0.3)),h1),(s.T(x0-0.3,ym+t1*(hy+0.3)),h1))
        for x in (x0,x1):
            for (t0,h0),(t1,h1) in zip(prof,prof[1:]):
                s.B.g.triangle('trim',P(s.T(x,ym+t0*hy),h0),P(s.T(x,ym+t1*hy),h1),P(s.T(x,ym),eave))
    else:
        xm=(x0+x1)/2; hx=(x1-x0)/2
        for (t0,h0),(t1,h1) in zip(prof,prof[1:]):
            s.B.roof_quad('roof',(s.T(xm+t0*(hx+0.3),y0-0.3),h0),(s.T(xm+t1*(hx+0.3),y0-0.3),h1),(s.T(xm+t1*(hx+0.3),y1+0.3),h1),(s.T(xm+t0*(hx+0.3),y1+0.3),h0))
        for y in (y0,y1):
            for (t0,h0),(t1,h1) in zip(prof,prof[1:]):
                s.B.g.triangle('trim',P(s.T(xm+t0*hx,y),h0),P(s.T(xm+t1*hx,y),h1),P(s.T(xm,y),eave))

def massing(s):
 plinth(s,0.3)
 s.walls(X0,X1,Y0,Y1,0.2,EAVE)
 profile_roof(s,X0,X1,Y0,Y1,EAVE,TOTAL,axis='u',kind='rainbow')

def openings(s):
 s.B.c=s.T(CX,CY)
 s.win(((X1,Y0),(X1,Y1)),0.5,3.0,0.25,3.1,'door')
 s.win(((X1,Y0),(X1,Y1)),0.5,2.2,4.6,7.0,'door')
 s.win(((X1,Y0),(X1,Y1)),0.18,1.0,0.25,2.4,'door')
 win_v(s,X1,[.32],0.7,1.5,2.2,a=Y0,b=Y1)
 win_v(s,X1,[.16,.84],0.7,3.7,4.4,a=Y0,b=Y1)
 s.win(((X0,Y1),(X0,Y0)),0.5,3.0,0.25,3.1,'door')
 win_u(s,Y1,[.25,.5,.75],0.85,1.4,2.3,a=X0,b=X1)

def details(s):
 s.box(X1-0.05,X1+0.85,CY-1.25,CY+1.25,6.95,7.25,mat='trim')
 s.pyramid(X1+0.42,CY,0.85,1.45,7.25,8.05,mat='roof')
 s.box(X1,X1+0.18,CY-1.62,CY-1.38,0.25,3.25,mat='trim')
 s.box(X1,X1+0.18,CY+1.38,CY+1.62,0.25,3.25,mat='trim')
 s.box(X1,X1+0.18,CY-1.62,CY+1.62,3.1,3.35,mat='trim')
 s.box(X1,X1+0.16,CY-1.22,CY-1.02,4.5,7.05,mat='trim')
 s.box(X1,X1+0.16,CY+1.02,CY+1.22,4.5,7.05,mat='trim')
 s.band(X0,X1,Y0,Y1,3.0,3.3,mat='trim',off=0.14)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 8.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
