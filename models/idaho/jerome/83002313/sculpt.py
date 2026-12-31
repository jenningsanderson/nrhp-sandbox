#!/usr/bin/env python3
"""Vineyard, Charles C., House (83002313), SW of Eden, Eden, Idaho.
Evidence read/viewed: Section 7 + photos viewed (northeast porch; south gable front). 1920 L-shaped one-story house, rear approx 30ft wide, right wall approx 44ft extended by outset porch approx 10ft wide extending 24ft along right front, front wall approx 38ft, L section approx 20ft wide outset 8ft, shingled gable with cross gable over L, double-gable facade effect, five gables with brackets/bargeboards, tall outset battered stone chimney with pointed top centred left gable, small rear interior chimney, shingles in porch/gables above stone walls, square porch columns, concrete stoop, decorative horizontal casement right of front door, double-hung windows some paired, white-painted wood, small almost-black round-faced rubble.
MATCH: L/notched outline 12.5x18.5m at 5.9m; documented house inset in south portion, north remainder low plinth, never filled. Candidate d17714ba-c57e-4e4d-9e85-f36e4400ab25 v4 score 34.1 dist 5.9m area 210.3m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.3274601, 42.5912604], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002313"; NAME='Vineyard, Charles C., House'; GERS="d17714ba-c57e-4e4d-9e85-f36e4400ab25"
ANG=0; EAVE=3.2; TOTAL=6.1
WALL=[0.2, 0.17, 0.15, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.3274601,42.5912604)
FOOTPRINTS=[{'gersId': 'd17714ba-c57e-4e4d-9e85-f36e4400ab25', 'version': 4, 'outline': [[-114.3274004, 42.591293], [-114.3274352, 42.5912924], [-114.3274363, 42.5913279], [-114.3275489, 42.591326], [-114.3275437, 42.5911602], [-114.3273962, 42.5911628], [-114.3274004, 42.591293]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000a1acce20f4945cc047ad307daf4b4540cae3c4b2f4945cc0ca2f2878af4b45407d0162b7f4945cc02fdbf3a1b04b4540cf55a98ff6945cc023a30392b04b4540b2e0d979f6945cc031d92e23ab4b45406bf5300ff4945cc04f4efe38ab4b4540a1acce20f4945cc047ad307daf4b4540",-114.3274601,42.5912604)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+0.4; X1=X0+11.6; Y0=V0+0.3; Y1=Y0+13.4; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 s.walls(X0,X1-3.0,Y0,Y1,0.3,EAVE)
 s.roof_gable(X0,X1-3.0,Y0,Y1,EAVE,TOTAL,axis='v',over=0.55,gable='trim')
 s.walls(X0,X0+6.1,Y0,Y0+7.3,0.3,EAVE)
 s.roof_gable(X0,X0+6.1,Y0,Y0+7.3,EAVE,5.7,axis='u',over=0.5,gable='trim')
 s.walls(X1-3.0,X1,Y0+2.0,Y0+9.3,0.3,2.85)
 s.roof_gable(X1-3.0,X1,Y0+2.0,Y0+9.3,2.85,4.6,axis='u',over=0.45,gable='trim')
 s.box(X1-0.35,X1,Y0+2.0,Y0+9.3,0.3,1.0,mat='wall')

def openings(s):
 s.B.c=s.T(CX,CY)
 s.win(((X0,Y0),(X0+6.1,Y0)),0.62,1.1,0.4,2.6,'door')
 win_u(s,Y0,[.25],1.7,1.1,2.7,a=X0,b=X0+6.1)
 win_u(s,Y0,[.88],1.9,1.55,2.35,a=X0,b=X0+6.1)
 win_v(s,X0,[.35,.7],1.05,1.1,2.8,a=Y0,b=Y1)
 win_v(s,X1-3.0,[.25,.75],1.05,1.1,2.8,a=Y0,b=Y1)
 win_u(s,Y1,[.35,.65],1.05,1.1,2.8,a=X0,b=X1-3.0)
 win_u(s,Y0,[.5],0.7,3.9,4.7,a=X0,b=X0+6.1)

def details(s):
 s.box(X0-0.55,X0+0.35,CY-1.2,CY-0.1,0.3,6.9,mat='wall')
 s.pyramid(X0-0.1,CY-0.65,0.62,0.72,6.9,7.7,mat='wall')
 s.chimney(X1-4.2,Y1-2.0,4.6,6.8,w=0.6,mat='wall')
 s.walls(X1-3.0,X1,Y0+4.3,Y0+7.0,2.8,3.35,mat='trim')
 s.roof_gable(X1-3.0,X1,Y0+4.3,Y0+7.0,3.35,4.85,axis='u',over=0.4,gable='trim')
 s.walls(X0+1.2,X0+5.4,Y1-3.4,Y1,3.15,3.6,mat='trim')
 s.roof_gable(X0+1.2,X0+5.4,Y1-3.4,Y1,3.6,5.15,axis='v',over=0.4,gable='trim')
 for v in (Y0+2.4,Y0+5.6,Y0+8.9): s.box(X1-0.62,X1-0.28,v-0.17,v+0.17,1.0,2.9,mat='trim')
 s.brackets(((X1,Y0+2.0),(X1,Y0+9.3)),2.8,n=7)
 s.brackets(((X0,Y1),(X0+6.1,Y1)),3.15,n=5)
 s.steps(((X0,Y0),(X0+6.1,Y0)),0.62,w=1.9,top=0.4,n=3)
 s.brackets(((X0,Y0),(X0+6.1,Y0)),3.15,n=5)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 6.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
