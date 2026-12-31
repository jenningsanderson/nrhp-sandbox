#!/usr/bin/env python3
"""Van Wagener, Jacob B., Caretaker's House (83002311), SE of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photos viewed (southeast front addition; northwest stone wall). 1912 1.5-story caretaker house approx 28x30ft excluding lower frame additions on each gable end, shingled gable plain bargeboard, approx 8ft frame extension across original gable front with shallow hipped roof below centred horizontal gable window, entrance through side of addition, approx 12ft rear frame addition with back entrance, shingle siding additions, water table, basement horizontal casements with flat stone arches, dressed broken-coursed stone, orange-painted beading/trim (muted), concrete lintels/sills, 1/1 windows, centred brick chimney, exterior cinder-block chimney east wall.
MATCH: Outline 9.6x12.6m at 12.2m; stone house plus reduced end additions fit outline, barn 200m south is separate ref 83002310. Candidate ec4fbfe4-2a8b-44f6-9cd6-d2e674863ca2 v4 score 27.8 dist 12.2m area 117.3m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.4441663, 42.6837691], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002311"; NAME="Van Wagener, Jacob B., Caretaker's House"; GERS="ec4fbfe4-2a8b-44f6-9cd6-d2e674863ca2"
ANG=0; EAVE=3.3; TOTAL=6.7
WALL=[0.32, 0.25, 0.2, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.4441663,42.6837691)
FOOTPRINTS=[{'gersId': 'ec4fbfe4-2a8b-44f6-9cd6-d2e674863ca2', 'version': 4, 'outline': [[-114.4441098, 42.6838259], [-114.4442251, 42.6838246], [-114.4442229, 42.6837123], [-114.4441075, 42.6837135], [-114.4441098, 42.6838259]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000052b5824b6c9c5cc032546a9b87574540fd231d2f6e9c5cc0a39982908757454098e8e2256e9c5cc0bd2f78e283574540221add416c9c5cc0b72a89ec8357454052b5824b6c9c5cc032546a9b87574540",-114.4441663,42.6837691)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+0.6; X1=X0+8.5; Y0=V0+1.15; Y1=Y0+9.1; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='v',over=0.4,gable='wall')
 s.walls(X0+0.4,X1-0.4,Y0-2.45,Y0+0.1,0.3,2.9,mat='roof')
 s.roof_hip(X0+0.4,X1-0.4,Y0-2.45,Y0+0.1,2.9,4.0,1.6,over=0.3)
 s.walls(X0+0.6,X1-0.6,Y1-0.1,Y1+3.65,0.3,2.8,mat='roof')
 s.roof_hip(X0+0.6,X1-0.6,Y1-0.1,Y1+3.65,2.8,3.8,1.4,over=0.3)

def openings(s):
 s.B.c=s.T(CX,CY)
 win_u(s,Y0,[.5],1.5,4.7,5.4,a=X0,b=X1)
 win_v(s,X1,[.3,.65],1.0,1.15,2.9,a=Y0,b=Y1)
 win_v(s,X0,[.3,.65],1.0,1.15,2.9,a=Y0,b=Y1)
 s.win(((X1-0.4,Y0-2.45),(X1-0.4,Y0)),0.5,1.05,0.4,2.55,'door')
 win_u(s,Y0-2.45,[.3,.7],0.95,1.1,2.7,a=X0+0.4,b=X1-0.4)
 win_u(s,Y1+3.65,[.5],1.0,0.4,2.5,a=X0+0.6,b=X1-0.6)

def details(s):
 s.band(X0,X1,Y0,Y1,0.82,1.02,mat='roof',off=0.16)
 for u in (X1,X0):
  for f in (.3,.65):
   v=Y0+(Y1-Y0)*f; win_v(s,u,[f],0.95,0.32,0.78,a=Y0,b=Y1)
   s.box(u-0.09,u+0.09,v-0.62,v+0.62,0.78,0.94,mat='trim')
 s.chimney(CX,CY,5.8,7.6,w=0.7,mat='roof')
 s.box(X1,X1+0.65,CY+1.8,CY+2.6,0.3,5.6,mat='trim')
 s.steps(((X1-0.4,Y0-2.45),(X1-0.4,Y0)),0.5,w=1.6,top=0.4,n=3)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.7m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
