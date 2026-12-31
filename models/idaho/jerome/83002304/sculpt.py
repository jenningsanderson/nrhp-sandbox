#!/usr/bin/env python3
"""Stevens, Arnold, House (83002304), W of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photos viewed (south front; southwest). 1918 1.5-story bungalow approx 34x44ft, gable roof decorative shingles wide eaves, shallow shed dormer centred front with three pairs of square windows, clapboard gables/dormer, brackets, 10ft full inset front porch with stone piers/concrete coping and square columns with tab capitals, concrete stoop, left-wall bay with pent roof, long stone lintels/sills, 10-pane centred door flanked by 6/6 windows, frame rear addition under roof extension, white-painted wood, beaded white mortar lines.
MATCH: Outline 12.8x18.9m at 4.9m vs documented 10.4x13.4m plus rear addition; historic inset south in outline, north remainder low plinth/rear addition zone, never filled at full height. Candidate 84216854-5948-4764-8227-49a5505e9220 v4 score 35.1 dist 4.9m area 234.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.587685, 42.7254968], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002304"; NAME='Stevens, Arnold, House'; GERS="84216854-5948-4764-8227-49a5505e9220"
ANG=0; EAVE=3.5; TOTAL=6.8
WALL=[0.44, 0.38, 0.32, 1]; ROOF=[0.42, 0.39, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.587685,42.7254968)
FOOTPRINTS=[{'gersId': '84216854-5948-4764-8227-49a5505e9220', 'version': 4, 'outline': [[-114.5877599, 42.7255823], [-114.587763, 42.7254128], [-114.5876102, 42.7254113], [-114.587607, 42.7255807], [-114.5877599, 42.7255823]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000009d19b3db9da55cc03a877ce1df5c454020b3b3e89da55cc0c60c9e53da5c4540f2f2cf679ba55cc00dd30847da5c4540a5f9635a9ba55cc0ed8d10d4df5c45409d19b3db9da55cc03a877ce1df5c4540",-114.587685,42.7254968)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+1.2; X1=X0+10.4; Y0=V0+0.3; Y1=Y0+13.4; CX=(X0+X1)/2; CY=(Y0+Y1)/2

def win_u(s,v,fs,w,h0,h1,a=None,b=None):
    a=U0 if a is None else a; b=U1 if b is None else b
    for f in fs: s.win(((a,v),(b,v)),f,w,h0,h1)
def win_v(s,u,fs,w,h0,h1,a=None,b=None):
    a=V0 if a is None else a; b=V1 if b is None else b
    for f in fs: s.win(((u,a),(u,b)),f,w,h0,h1)

def proud(s,axis,c,face,sgn,w,h0,h1):
    # stage-6: pale trim frame + plain dark accent panels (<=1.0m each)
    # standing proud of wall plane `face`, outward direction sgn.
    # axis 'u': wall runs along u at v=face; axis 'v': along v at u=face.
    n=max(1,math.ceil(w/1.0)); pw=w/n
    def bx(a0,a1,d0,d1,hh0,hh1,mat):
        f0,f1=face+sgn*d0,face+sgn*d1
        if axis=='u': s.box(a0,a1,f0,f1,hh0,hh1,mat=mat)
        else: s.box(f0,f1,a0,a1,hh0,hh1,mat=mat)
    for i in range(n):
        a0=c-w/2+i*pw; a1=a0+pw
        bx(a0-0.08,a1+0.08,0.0,0.16,h1,h1+0.14,'trim')
        bx(a0-0.08,a1+0.08,0.0,0.16,h0-0.10,h0,'trim')
        bx(a0+0.03,a1-0.03,0.10,0.24,h0,h1,'accent')
    bx(c-w/2-0.14,c-w/2,0.0,0.16,h0-0.10,h1+0.14,'trim')
    bx(c+w/2,c+w/2+0.14,0.0,0.16,h0-0.10,h1+0.14,'trim')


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
 s.walls(X0,X1,Y0+3.0,Y1,0.3,EAVE)
 s.roof_gable(X0,X1,Y0+3.0,Y1,EAVE,TOTAL,axis='u',over=0.65,gable='trim')
 s.walls(X0,X1,Y0,Y0+3.0,0.3,2.9,sides='EW')  # stage-6: open inset porch, returns only
 s.roof_shed_v(X0,X1,Y0,Y0+3.0,2.9,3.65,over=0.55)
 s.walls(X0-1.15,X0,CY-1.15,CY+1.15,0.3,2.8)
 s.roof_shed_u(X0-1.15,X0,CY-1.15,CY+1.15,2.8,3.35,over=0.25)
 win_v(s,X0-1.15,[.5],1.5,1.0,2.6,a=CY-1.15,b=CY+1.15)
 s.walls(X0+0.7,X1-0.7,Y1,V1-0.3,0.3,3.0,mat='trim')
 s.roof_shed_v(X0+0.7,X1-0.7,Y1,V1-0.3,3.6,3.0,over=0.3)

def openings(s):
 s.B.c=s.T(CX,CY)
 s.win(((X0,Y0+3.0),(X1,Y0+3.0)),0.5,1.15,0.4,2.7,'door')
 win_u(s,Y0+3.0,[.2,.8],1.9,0.9,2.8,a=X0,b=X1)
 win_v(s,X0,[.3,.7],1.0,1.1,2.9,a=Y0+3.0,b=Y1)
 win_v(s,X1,[.3,.7],1.0,1.1,2.9,a=Y0+3.0,b=Y1)
 win_u(s,Y1,[.35,.65],1.0,1.1,2.9,a=X0,b=X1)
 win_u(s,Y0+3.0,[.5],0.8,4.4,5.2,a=X0,b=X1)

def details(s):
 shed_dormer(s,CX,Y0+3.4,'S',5.2,4.15,5.55,depth=2.0)
 for u in (X0+0.55,X1-0.55):  # stage-6: corner piers only, per photo
  s.box(u-0.36,u+0.36,Y0+0.08,Y0+0.8,0.3,1.2,mat='wall')
  s.box(u-0.42,u+0.42,Y0+0.02,Y0+0.86,1.2,1.36,mat='trim')
  s.box(u-0.22,u+0.22,Y0+0.22,Y0+0.66,1.36,2.95,mat='trim')
 s.steps(((X0,Y0),(X1,Y0)),0.5,w=2.0,top=0.4,n=3)
 proud(s,'u',CX,Y0+3.0,-1,1.15,0.4,2.7)  # stage-6 centred door reads
 for f in (.2,.8): proud(s,'u',X0+(X1-X0)*f,Y0+3.0,-1,1.9,0.9,2.8)  # flanking windows
 s.chimney(X1-1.8,Y1-2.0,4.2,7.5,w=0.7,mat='wall')
 s.cone(CX-2.6,CY+1.0,0.28,6.55,7.55,mat='trim',seg=8)
 s.brackets(((X0,Y0+3.0),(X1,Y0+3.0)),3.45,n=8)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
