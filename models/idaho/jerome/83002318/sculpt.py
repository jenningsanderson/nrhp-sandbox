#!/usr/bin/env python3
"""Bethune-Ayres House (83002318), E of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photo viewed from east. 1920 house approx 26x32ft, shallow aluminum gable roof across narrower dimension, wide overhang forming roof for concrete patio front on four small metal pipes, centred door flanked by 1/1 windows front, flush concrete lintels, lug sills, shingles in gables above one-story rubble walls, dark brownish-black stones, white-beaded mortar, rear wide overhang over approx 6x8ft bay offset right, shed frame addition rear corner.
MATCH: Outline 12.4x12.6m at 15.5m vs documented 7.9x9.8m; historic inset in outline, remainder low plinth. Rejected smaller candidate 41m away by distance. Candidate bf566a24-639c-4463-8e15-8839679e83e3 v4 score 24.5 dist 15.5m area 149.5m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.3644686, 42.6831212], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002318"; NAME='Bethune-Ayres House'; GERS="bf566a24-639c-4463-8e15-8839679e83e3"
ANG=0; EAVE=3.1; TOTAL=5.2
WALL=[0.2, 0.17, 0.15, 1]; ROOF=[0.62, 0.64, 0.62, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.3644686,42.6831212)
FOOTPRINTS=[{'gersId': 'bf566a24-639c-4463-8e15-8839679e83e3', 'version': 4, 'outline': [[-114.3645411, 42.6831781], [-114.3645447, 42.6830669], [-114.3643962, 42.6830643], [-114.3643926, 42.6831755], [-114.3645411, 42.6831781]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000010a331a454975cc0f56b466172574540871b4bb354975cc0743d76bc6e5745405972704452975cc056c8a6a66e574540e2f9563552975cc0d7f6764b7257454010a331a454975cc0f56b466172574540",-114.3644686,42.6831212)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+1.2; X1=X0+9.8; Y0=V0+2.3; Y1=Y0+7.9; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='u',over=0.85,gable='trim')
 s.box(X1,X1+2.2,Y0,Y1,0.15,0.35,mat='trim')
 s.walls(X0-1.85,X0,Y1-3.4,Y1-0.6,0.25,2.7)
 s.roof_shed_u(X0-2.7,X0,Y1-3.9,Y1-0.1,2.75,3.3,over=0.15)
 win_v(s,X0-1.85,[.5],1.5,1.0,2.5,a=Y1-3.4,b=Y1-0.6)
 for v in (Y1-3.7,Y1-0.3): s.column(X0-2.45,v,0.25,2.8,r=0.09,mat='trim')

def openings(s):
 s.B.c=s.T(CX,CY)
 s.win(((X1,Y0),(X1,Y1)),0.5,1.1,0.35,2.55,'door')
 win_v(s,X1,[.18,.82],1.05,1.05,2.7,a=Y0,b=Y1)
 win_u(s,Y0,[.35,.7],1.0,1.05,2.7,a=X0,b=X1)
 win_u(s,Y1,[.35,.7],1.0,1.05,2.7,a=X0,b=X1)
 win_v(s,X0,[.35,.7],1.0,1.05,2.7,a=Y0,b=Y1)

def details(s):
 for f in [.06,.38,.62,.94]:
  v=Y0+(Y1-Y0)*f; s.column(X1+1.95,v,0.35,2.95,r=0.1,mat='trim')
 s.box(X1,X1+2.25,Y0-0.25,Y1+0.25,2.95,3.12,mat='roof')
 s.steps(((X1,Y0),(X1,Y1)),0.5,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
