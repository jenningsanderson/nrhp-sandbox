#!/usr/bin/env python3
"""Weigle, William, House and Water Tank (83002315), NW of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photo viewed from south (house). 1919 1.5-story bungaloid house approx 44x33ft, shallow shingled gable across narrow dimension, full basement, high centred stone chimney corbelled top, wide eaves exposed rafters, plain bargeboard/six angular brackets, wide centred shed clapboard dormers front and rear, two pairs of windows in each gable, full inset porch approx 8ft with low stone walls/outset piers/concrete coping, wide centred stoop with stone side walls, square wooden pillars, double-hung windows singly/pairs, basement horizontal windows, light-brown rubble, stone gable walls. Round water tank approx 10ft tall x 8ft diameter several hundred feet behind house.
MATCH: Outline 15.7x11.4m at 0.1m vs documented 13.4x10.1m; house inset in outline, remainder low plinth. Water tank is separate structure not in footprint, flagged one-of-several in gaps; footprint_problem too-big for outline. Candidate 0122f91b-a81e-45d3-83e4-a4baf1e2b483 v4 score 39.9 dist 0.1m area 177.4m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5968276, 42.7600736], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002315"; NAME='Weigle, William, House and Water Tank'; GERS="0122f91b-a81e-45d3-83e4-a4baf1e2b483"
ANG=0; EAVE=3.4; TOTAL=6.9
WALL=[0.32, 0.25, 0.2, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5968276,42.7600736)
FOOTPRINTS=[{'gersId': '0122f91b-a81e-45d3-83e4-a4baf1e2b483', 'version': 4, 'outline': [[-114.5967313, 42.7601243], [-114.596923, 42.7601252], [-114.5969239, 42.7600228], [-114.5967322, 42.7600219], [-114.5967313, 42.7601243]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f97f7ad830a65cc08cb2c8c04b614540bcce86fc33a65cc0c76e55c84b614540d92c4d0034a65cc0701b576d4861454017de40dc30a65cc0345fca6548614540f97f7ad830a65cc08cb2c8c04b614540",-114.5968276,42.7600736)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+1.1; X1=X0+13.4; Y0=V0+0.6; Y1=Y0+10.1; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 s.walls(X0+2.4,X1,Y0,Y1,0.3,EAVE)
 s.roof_gable(X0+2.4,X1,Y0,Y1,EAVE,TOTAL,axis='v',over=0.6,gable='wall')
 s.walls(X0,X0+2.4,Y0,Y1,0.3,2.9,sides='NS')  # stage-6: open inset porch, returns only
 s.roof_shed_u(X0,X0+2.4,Y0,Y1,2.9,3.6,over=0.5)

def openings(s):
 s.B.c=s.T(CX,CY)
 win_u(s,Y0,[.28,.52,.78],1.25,1.05,2.85,a=X0+2.4,b=X1)
 win_u(s,Y0,[.42,.58],0.9,4.35,5.85,a=X0+2.4,b=X1)
 win_u(s,Y1,[.32,.68],1.15,1.05,2.85,a=X0+2.4,b=X1)
 win_u(s,Y1,[.42,.58],0.9,4.35,5.85,a=X0+2.4,b=X1)
 win_v(s,X1,[.3,.7],1.1,1.05,2.85,a=Y0,b=Y1)
 s.win(((X0+2.4,Y0),(X0+2.4,Y1)),0.5,1.15,0.4,2.65,'door')
 win_v(s,X0+2.4,[.18,.82],1.1,1.05,2.85,a=Y0,b=Y1)

def details(s):
 shed_dormer(s,X1-0.7,CY,'E',4.6,4.1,5.7,depth=2.0)  # stage-6: cheeks tucked into slope
 shed_dormer(s,X0+3.1,CY,'W',4.6,4.1,5.7,depth=2.0)
 s.box(X0-0.08,X0+0.32,Y0,Y0+3.6,0.3,1.15,mat='wall')
 s.box(X0-0.08,X0+0.32,Y1-3.6,Y1,0.3,1.15,mat='wall')
 s.box(X0-0.14,X0+0.38,Y0-0.05,Y0+3.65,1.15,1.3,mat='trim')
 s.box(X0-0.14,X0+0.38,Y1-3.65,Y1+0.05,1.15,1.3,mat='trim')
 s.box(X0-1.15,X0+0.1,CY-1.25,CY-0.95,0.25,1.0,mat='wall')
 s.box(X0-1.15,X0+0.1,CY+0.95,CY+1.25,0.25,1.0,mat='wall')
 s.steps(((X0,Y0),(X0,Y1)),0.5,w=1.8,top=0.45,n=3)
 for v in (Y0+0.6,CY-1.5,CY+1.5,Y1-0.6):  # stage-6: pillars flank stoop, none blocking door
  s.box(X0+0.02,X0+0.78,v-0.38,v+0.38,0.3,1.32,mat='wall')
  s.box(X0+0.24,X0+0.56,v-0.16,v+0.16,1.32,2.92,mat='trim')
 proud(s,'v',CY,X0+2.4,-1,1.15,0.4,2.65)  # stage-6 porch door reads
 for f in (.18,.82): proud(s,'v',Y0+(Y1-Y0)*f,X0+2.4,-1,1.1,1.05,2.85)  # porch windows
 s.chimney(CX+1.2,CY,5.9,7.7,w=0.85,mat='wall')
 s.brackets(((X0+2.4,Y0),(X1,Y0)),3.35,n=6)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
