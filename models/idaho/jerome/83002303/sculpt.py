#!/usr/bin/env python3
"""Spencer, Edward S., House and Garage and the Fred Nelson Barn (83002303), N of Jerome, Jerome, Idaho.
Evidence read/viewed: Section 7 + photos viewed (house from east; barn from southwest). House 1918 1.5-story approx 31x40ft lateral shingled gable, exposed rafters, 10ft shed porch across facade making near-square plan, centred gable dormer with pair of windows, clapboard gables above one-story stone walls, single gable-peak window, four battered porch piers, two porch entrances flanking centred pier section, symmetrical facade pair of windows flanked by doors, two large windows and a door on other walls, dressed broken-ashlar facade/porch, coursed rubble other walls, small rear frame addition. Garage and Fred Nelson rainbow-roof barn are separate contributing buildings.
MATCH: Nearest west candidate 21.1x13.9m rejected for house: dims converge on barn+leantos. East candidate 12.0x12.8m chosen: documented house+porch approx 12.5x12.2m, facade east per photo. South candidate left unmodelled. One-of-several: house only, garage/barn flagged not modelled. Candidate 281c966a-5351-4990-bd99-24fc3621f3f8 v4 score 21.7 dist 18.3m area 153.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-114.5032305, 42.824012], never NRHP point. Frame u=east, v=north.
Wall texture carries colour; wall baseColorFactor set WHITE in main. Plain flat sash, dark glazing.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF="83002303"; NAME='Spencer, Edward S., House and Garage and the Fred Nelson Barn'; GERS="281c966a-5351-4990-bd99-24fc3621f3f8"
ANG=0; EAVE=3.3; TOTAL=6.6
WALL=[0.26, 0.21, 0.18, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5032305,42.824012)
FOOTPRINTS=[{'gersId': '281c966a-5351-4990-bd99-24fc3621f3f8', 'version': 4, 'outline': [[-114.503304, 42.823954], [-114.503157, 42.823954], [-114.503157, 42.82407], [-114.503304, 42.82407], [-114.503304, 42.823954]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000008bfcfa2136a05cc046b41d537769454039f06ab933a05cc046b41d537769454039f06ab933a05cc0afce31207b6945408bfcfa2136a05cc0afce31207b6945408bfcfa2136a05cc046b41d5377694540",-114.5032305,42.824012)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in _uv); U1=max(q[0] for q in _uv); V0=min(q[1] for q in _uv); V1=max(q[1] for q in _uv)
X0=U0+0.2; X1=X0+11.6; Y0=V0+0.3; Y1=Y0+12.2; CX=(X0+X1)/2; CY=(Y0+Y1)/2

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
 s.walls(X0,X1-3.0,Y0,Y1,0.3,EAVE)
 s.roof_gable(X0,X1-3.0,Y0,Y1,EAVE,TOTAL,axis='v',over=0.45,gable='trim')
 s.walls(X1-3.0,X1,Y0,Y1,0.3,2.85,sides='NS')  # stage-6: open porch, returns only
 s.roof_shed_u(X1-3.0,X1,Y0,Y1,3.55,2.85,over=0.3)
 s.walls(X0-1.6,X0,CY-2.0,CY+1.6,0.3,2.7,mat='trim')
 s.roof_shed_u(X0-1.6,X0,CY-2.0,CY+1.6,2.7,3.1,over=0.2)

def openings(s):
 s.B.c=s.T(CX,CY)
 win_v(s,X1-3.0,[.44,.56],1.05,1.1,2.9,a=Y0,b=Y1)
 for f in (.22,.78): s.win(((X1-3.0,Y0),(X1-3.0,Y1)),f,1.1,0.4,2.6,'door')
 for f in (.08,.92): win_v(s,X1-3.0,[f],0.95,1.1,2.9,a=Y0,b=Y1)
 win_u(s,Y0,[.35,.65],1.1,1.1,2.9,a=X0,b=X1-3.0)
 win_u(s,Y1,[.35,.65],1.1,1.1,2.9,a=X0,b=X1-3.0)
 win_v(s,X0,[.3,.7],1.1,1.1,2.9,a=Y0,b=Y1)
 s.win(((X0+4.3,Y0),(X0+4.3,Y1)),0.5,0.8,4.6,5.7)

def details(s):
 s.dormer(X1-3.2,CY,'E',h_base=4.3,w=1.9,h=1.6,depth=1.4)
 for f in [.04,.36,.64,.96]:
  v=Y0+(Y1-Y0)*f
  s.box(X1-0.75,X1+0.22,v-0.58,v+0.58,0.3,1.15,mat='wall')
  s.box(X1-0.62,X1+0.16,v-0.46,v+0.46,1.15,2.9,mat='wall')
  s.box(X1-0.72,X1+0.26,v-0.56,v+0.56,2.9,3.05,mat='trim')
 s.box(X1-0.4,X1+0.12,Y0+4.9,Y0+7.3,0.3,1.2,mat='wall')
 s.box(X1-0.46,X1+0.18,Y0+4.84,Y0+7.36,1.2,1.36,mat='trim')
 s.box(X1-0.35,X1+0.08,Y0+0.6,Y0+2.2,0.3,1.05,mat='wall')
 s.box(X1-0.35,X1+0.08,Y1-2.2,Y1-0.6,0.3,1.05,mat='wall')
 for f in (.22,.78): proud(s,'v',Y0+(Y1-Y0)*f,X1-3.0,1,1.1,0.4,2.6)  # stage-6 twin entrances
 for f in (.08,.44,.56,.92): proud(s,'v',Y0+(Y1-Y0)*f,X1-3.0,1,1.05,1.1,2.9)  # facade windows
 for dv in (-0.45,0.45): proud(s,'v',CY+dv,X1-3.2,1,0.62,4.55,5.75)  # dormer window pair
 s.chimney(X0+1.6,Y1-2.2,3.8,7.2,w=0.65,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
