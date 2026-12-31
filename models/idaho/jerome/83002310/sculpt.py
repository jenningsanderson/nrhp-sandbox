#!/usr/bin/env python3
"""Van Wagener, Jacob B., Barn (83002310), SE of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photos viewed (northeast with silo; southwest/south gable). 1912 barn 40x110ft long way north-south, gambrel roof decorative asbestos shingles, MOUNTAIN VIEW RANCH painted on facade roof (lettering not modelled), unpainted shiplap south gable above tall two-story stone wall, north gable stone to peak, 1912 concrete panel south wall, north hay door concealed by silo, two sash windows south gable, two louvered cupolas with gable roofs on ridge, centred sliding X-braced doors opposite on long walls with banked driveways, large east second-story door opening, bank-barn basement stalls/driveway, cement sills/caps.
MATCH: Point-in-footprint score 90; outline 13.2x33.6m vs documented 12.2x33.5m, identity verified. Candidate 6608682c-01ed-4a7e-8dab-d2ef02efcf4d v2 score 90.0 dist 0.0m area 436.0m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.4448184, 42.6814579], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002310"; NAME='Van Wagener, Jacob B., Barn'; GERS="6608682c-01ed-4a7e-8dab-d2ef02efcf4d"
ANG=0; EAVE=6.4; TOTAL=10.6
WALL=[0.26, 0.21, 0.18, 1]; ROOF=[0.55, 0.5, 0.44, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.4448184,42.6814579)
FOOTPRINTS=[{'gersId': '6608682c-01ed-4a7e-8dab-d2ef02efcf4d', 'version': 2, 'outline': [[-114.4447375, 42.681609], [-114.4448965, 42.6816098], [-114.4448994, 42.6813068], [-114.4447403, 42.6813059], [-114.4447375, 42.681609]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000082734694769c5cc063d4b5f63e574540b6662b2f799c5cc009d16bfd3e574540a440553b799c5cc06e45ac0f35574540a6ed04a0769c5cc032891f083557454082734694769c5cc063d4b5f63e574540",-114.4448184,42.6814579)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+0.5; X1=X0+12.2; Y0=V0+0.1; Y1=Y0+33.5; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 plinth(s,0.35)
 s.walls(X0,X1,Y0,Y1,0.2,EAVE)
 profile_roof(s,X0,X1,Y0,Y1,EAVE,TOTAL,axis='v',kind='gambrel')
 s.cyl(X1-1.6,Y1+1.4,2.6,0,9.2,mat='trim',seg=16)
 s.cone(X1-1.6,Y1+1.4,2.85,9.2,10.4,mat='roof',seg=16)

def openings(s):
 s.B.c=s.T(CX,CY)
 win_u(s,Y0,[.25,.5,.75],0.95,3.4,5.1,a=X0,b=X1)
 s.win(((X0,Y0),(X1,Y0)),0.5,2.6,0.25,2.7,'door')
 win_u(s,Y0,[.42,.58],0.95,7.3,8.7,a=X0,b=X1)
 win_u(s,Y1,[.3,.55],0.95,3.4,5.1,a=X0,b=X1)
 for u in (X0,X1):
  s.win(((u,Y0),(u,Y1)),0.5,3.4,2.2,5.6,'door')
  win_v(s,u,[.18,.32,.68,.82],0.9,1.0,2.4,a=Y0,b=Y1)
  win_v(s,u,[.25,.75],0.9,4.2,5.7,a=Y0,b=Y1)

def details(s):
 for f in [.3,.7]:
  v=Y0+(Y1-Y0)*f
  s.box(CX-0.85,CX+0.85,v-0.65,v+0.65,TOTAL-0.25,TOTAL+0.75,mat='trim')
  s.roof_gable(CX-0.95,CX+0.95,v-0.75,v+0.75,TOTAL+0.75,TOTAL+1.45,axis='v',over=0.12,gable='trim')
 s.box(CX-1.1,CX+1.1,Y0-0.16,Y0+0.02,5.85,6.25,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
