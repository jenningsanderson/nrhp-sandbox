#!/usr/bin/env python3
"""Webster, Archie, House (83002316), West Ave. and W. Ave. B, Jerome, Idaho.
Evidence read/viewed: Section 7 + photo viewed from northeast. c.1924 1.5-story bungalow lava residence approx 31ft wide x 50ft long, full high basement, shingled gable wide eaves oriented north-south, east roof overhangs full inset porch, large centred shed dormer from ridge front and rear with three double-hung windows, figure-four brackets dormers/gables, one-story rubble walls continuous with basement, larger rectangular quoins, dark raked mortar, wooden molding below shingled charcoal gables/dormer, exterior stone chimney offset left north wall, square outset stone porch piers/white square columns, centred stoop, concrete coping, flush concrete lintels, white window frames, small west concrete-block addition 8x6ft. Address West Ave/W Ave B, west side Avenue A at Avenue B.
MATCH: Chosen strip outline 9.9x36.7m: width matches documented 9.4m, length merged southward; historic 15.2m inset at north end by NRHP point, south remainder low plinth, never filled. Rejected 16.9m-wide western neighbour by dims/orientation. Candidate 33c4fba6-6f79-416c-af1f-8c11a0990967 v4 score 31.2 dist 8.8m area 348.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5313876, 42.7216], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002316"; NAME='Webster, Archie, House'; GERS="33c4fba6-6f79-416c-af1f-8c11a0990967"
ANG=0; EAVE=3.5; TOTAL=7.1
WALL=[0.2, 0.17, 0.15, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5313876,42.7216)
FOOTPRINTS=[{'gersId': '33c4fba6-6f79-416c-af1f-8c11a0990967', 'version': 4, 'outline': [[-114.5314436, 42.7214341], [-114.5313272, 42.7214349], [-114.5313316, 42.7217659], [-114.5314479, 42.7217651], [-114.5314436, 42.7214341]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c96a042c03a25cc00fdcdcf3575c45406bdecc4301a25cc0b5d892fa575c45403555415601a25cc01bef33d3625c4540c9810d3e03a25cc074f27dcc625c4540c96a042c03a25cc00fdcdcf3575c4540",-114.5313876,42.7216)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+0.25; X1=X0+9.4; Y1=V1-0.1; Y0=Y1-15.2; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 s.walls(X0,X1-2.4,Y0,Y1,0.3,EAVE)
 s.roof_gable(X0,X1-2.4,Y0,Y1,EAVE,TOTAL,axis='v',over=0.6,gable='roof')
 s.walls(X1-2.4,X1,Y0,Y1,0.3,2.9)
 s.roof_shed_u(X1-2.4,X1,Y0,Y1,3.65,2.9,over=0.5)
 s.box(X1-0.35,X1,Y0,Y1,0.3,1.1,mat='wall')
 s.walls(X0-1.8,X0,Y0+1.2,Y0+3.6,0.3,2.6,mat='trim')
 s.roof_shed_u(X0-1.8,X0,Y0+1.2,Y0+3.6,2.6,3.0,over=0.2)

def openings(s):
 s.B.c=s.T(CX,CY)
 s.win(((X1-2.4,Y0),(X1-2.4,Y1)),0.5,1.15,0.4,2.7,'door')
 win_v(s,X1-2.4,[.2,.8],1.25,1.05,2.9,a=Y0,b=Y1)
 win_u(s,Y1,[.35,.68],1.0,1.05,2.9,a=X0,b=X1-2.4)
 win_u(s,Y1,[.5],0.85,4.5,5.9,a=X0,b=X1-2.4)
 win_u(s,Y0,[.35,.65],1.0,1.05,2.9,a=X0,b=X1-2.4)
 win_v(s,X0,[.3,.65,.88],1.0,1.05,2.9,a=Y0,b=Y1)

def details(s):
 shed_dormer(s,X1-2.5,CY,'E',4.8,4.3,6.0,depth=2.2)
 shed_dormer(s,X0+0.1,CY,'W',4.8,4.3,6.0,depth=2.2)
 for f in [.05,.5,.95]:
  v=Y0+(Y1-Y0)*f
  s.box(X1-0.75,X1-0.05,v-0.35,v+0.35,0.3,1.35,mat='wall')
  s.column(X1-0.4,v,1.35,2.9,r=0.13)
 s.box(CX-2.6,CX-1.7,Y1,Y1+0.7,0.3,6.4,mat='wall')
 s.steps(((X1,Y0),(X1,Y1)),0.5,w=2.0,top=0.4,n=3)
 for u,v in ((X0,Y0),(X0,Y1),(X1-2.4,Y0),(X1-2.4,Y1)):
  for i in range(5): s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.45+i*0.62,0.85+i*0.62,mat='trim')
 s.brackets(((X1-2.4,Y0),(X1-2.4,Y1)),3.45,n=9)
 s.brackets(((X0,Y0),(X0,Y1)),3.45,n=9)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 7.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
