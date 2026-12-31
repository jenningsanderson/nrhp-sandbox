#!/usr/bin/env python3
"""Van Hook, Jay, Potato Cellar (83002309), S of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photo viewed from northeast. c.1922 long low earth-covered potato cellar approx 122ft long, stone end walls approx 58ft wide sloping from ground to about 12ft at centre, centred double wooden door about 8ft high in each end (drive-through), concrete lintel/jambs faced with planks, small personnel door cut in front door, small square four-pane vent near ground at extreme left/right of both end walls, random rubble with wide mortar joints, pole/wire/straw/dirt roof structure.
MATCH: Outline 19.4x39.8m at 16.7m vs documented 17.7x37.2m; dims/orientation converge, earth mound inset in outline. Candidate 29e0b7bc-ae8d-40ff-99d2-08c9c4ae1181 v4 score 23.3 dist 16.7m area 745.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5190973, 42.6969379], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002309"; NAME='Van Hook, Jay, Potato Cellar'; GERS="29e0b7bc-ae8d-40ff-99d2-08c9c4ae1181"
ANG=0; EAVE=3.7; TOTAL=4.1
WALL=[0.48, 0.4, 0.32, 1]; ROOF=[0.46, 0.43, 0.32, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"  # stage-6: WALL lightened so dark doors read
ANCHOR=(-114.5190973,42.6969379)
FOOTPRINTS=[{'gersId': '29e0b7bc-ae8d-40ff-99d2-08c9c4ae1181', 'version': 4, 'outline': [[-114.5192093, 42.696758], [-114.5189787, 42.6967603], [-114.5189853, 42.6971178], [-114.519216, 42.6971155], [-114.5192093, 42.696758]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000dcd1a4b93aa15cc0fa9cbb5d2f59454085f46ff236a15cc059d306712f594540b4a61e0e37a15cc0d03af4273b594540d6e3bed53aa15cc07104a9143b594540dcd1a4b93aa15cc0fa9cbb5d2f594540",-114.5190973,42.6969379)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
CX=(U0+U1)/2; CY=(V0+V1)/2; X0=CX-8.85; X1=CX+8.85; Y0=CY-18.6; Y1=CY+18.6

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

def mound(s,x0,x1,y0,y1,base,top):
    # earth-covered mound: profile across u, stone end walls at v ends
    xm=(x0+x1)/2; hx=(x1-x0)/2; prof=[]
    for i in range(13):
        t=-1+2*i/12; prof.append((t,base+(top-base)*(max(0.0,1-t*t)**0.55)))
    for (t0,h0),(t1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad('roof',(s.T(xm+t0*hx,y0),h0),(s.T(xm+t1*hx,y0),h1),(s.T(xm+t1*hx,y1),h1),(s.T(xm+t0*hx,y1),h0))
    for y in (y0,y1):
        for (t0,h0),(t1,h1) in zip(prof,prof[1:]):
            s.B.g.triangle('wall',P(s.T(xm+t0*hx,y),h0),P(s.T(xm+t1*hx,y),h1),P(s.T(xm,y),base))

def massing(s):
 plinth(s,0.25)
 mound(s,X0,X1,Y0+0.8,Y1-0.8,0.15,TOTAL)
 for v in (Y0,Y1):
  s.box(X0+0.4,X1-0.4,v-0.22,v+0.22,0.1,1.35,mat='wall')
  s.box(CX-4.6,CX+4.6,v-0.2,v+0.2,1.35,2.5,mat='wall')
  s.box(CX-2.6,CX+2.6,v-0.18,v+0.18,2.5,3.45,mat='wall')

def openings(s):
 s.B.c=s.T(CX,CY)
 for v in (Y0,Y1):
  s.win(((X0,v),(X1,v)),0.5,3.1,0.15,2.6,'door')
  win_u(s,v,[.07,.93],0.95,0.4,1.25,a=X0,b=X1)

def details(s):
 for v,sgn in ((Y0,-1),(Y1,1)):
  face=v+sgn*0.22  # outer face of stepped stone end wall
  proud(s,'u',CX,face,sgn,3.1,0.1,2.5)  # stage-6 centred double doors, pale frame
  s.box(CX-0.05,CX+0.05,face,face+sgn*0.28,0.1,2.5,mat='trim')  # centre stile
  s.box(CX-1.95,CX+1.95,v-0.34,v+0.34,2.5,2.85,mat='trim')  # concrete lintel
  for u in (X0+1.24,X1-1.24):
   proud(s,'u',u,face,sgn,0.95,0.4,1.25)  # corner vents
   s.box(u-0.72,u+0.72,v-0.32,v+0.32,1.25,1.5,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 4.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
