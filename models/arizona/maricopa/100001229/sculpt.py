#!/usr/bin/env python3
"""Hilgeman, Franklin, House (100001229), 333 W. Loma Ln., Phoenix.
Evidence: 1921-25 vernacular malapai rock house with quartz highlighting windows, west wing living/kitchen over basement, east wing bedrooms, center room originally open with three large arched south openings + north truss (later enclosed windows/French doors), quartz chimney west wall, cedar shake/shingle roofs, porte cochere trusses, 2200sqft. Text+figures read; shed not modelled.
MATCH: score90 point-in area277.1m2 bbox28.8x16.7 fits house+porte cochere; margin 77.6. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001229"; NAME='Hilgeman, Franklin, House'; GERS="6314e650-27c2-4e21-86e7-d0fc24627c94"
ANG=0; EAVE=3.4; TOTAL=6.0
WALL=[0.42, 0.36, 0.32, 1]; ROOF=[0.48, 0.38, 0.28, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-112.08008059,33.55350194)
FOOTPRINTS=[{'gersId': '6314e650-27c2-4e21-86e7-d0fc24627c94', 'version': 1, 'outline': [[-112.079932, 33.553444], [-112.079929, 33.553594], [-112.080015, 33.553595], [-112.080016, 33.553521], [-112.080097, 33.553522], [-112.080096, 33.553553], [-112.080166, 33.553554], [-112.080166, 33.553526], [-112.080239, 33.553527], [-112.080239, 33.553488], [-112.080162, 33.553487], [-112.080162, 33.553444], [-112.080095, 33.553444], [-112.080095, 33.553473], [-112.080014, 33.553472], [-112.080015, 33.553445], [-112.079932, 33.553444]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000d9791b9b1d055cc06e15c440d7c640402140868e1d055cc083a10e2bdcc64040200c3cf71e055cc0541d7233dcc6404008ca6dfb1e055cc01a53b0c6d9c640407ee02a4f20055cc0eace13cfd9c640409622f94a20055cc025cd1fd3dac640401310937021055cc0f54883dbdac640401310937021055cc02bbea1f0d9c640404837c2a222055cc0fc3905f9d9c640404837c2a222055cc03e5dddb1d8c640407218cc5f21055cc06de179a9d8c640407218cc5f21055cc06e15c440d7c64040ae64c74620055cc06e15c440d7c64040ae64c74620055cc0081c0934d8c64040384e0af31e055cc038a0a52bd8c64040200c3cf71e055cc03f912749d7c64040d9791b9b1d055cc06e15c440d7c64040",-112.08008059,33.55350194)
T,_th=uv_transform(ANG)

def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized (~1.7m) walls on this modelled range only
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),
                  (a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def capflat(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def flat(s,u0,u1,v0,v1,h,par=0.45):
    pw(s,u0,u1,v0,v1,h,h+par); capflat(s,u0+0.3,u1-0.3,v0+0.3,v1-0.3,h+0.1)
    s.band(u0,u1,v0,v1,h+par-0.12,h+par,mat='trim',off=0.05)
def gable(s,u0,u1,v0,v1,eave,ridge,axis='u',over=0.35):
    # panelized gable slopes (~1.7m along ridge), wall gable ends
    if axis=='u':
        vm=(v0+v1)/2; n=max(1,round((u1-u0)/1.7))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
            s.B.roof_quad('roof',(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
        for u in (u0,u1):
            s.B.g.triangle('wall',P(s.T(u,v0),eave),P(s.T(u,v1),eave),P(s.T(u,vm),ridge))
    else:
        um=(u0+u1)/2; n=max(1,round((v1-v0)/1.7))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
            s.B.roof_quad('roof',(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
        for v in (v0,v1):
            s.B.g.triangle('wall',P(s.T(u0,v),eave),P(s.T(u1,v),eave),P(s.T(um,v),ridge))
def hip(s,u0,u1,v0,v1,eave,ridge,inset,over=0.35):
    s.roof_hip(u0,u1,v0,v1,eave,ridge,inset,over=over)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    seg=((u-6,v),(u+6,v)) if axis=='x' else ((u,v-6),(u,v+6))
    s.win(seg,0.5,w,h0,h1,kind)
def col(s,u,v,h0,h1,r=0.12): s.column(u,v,h0,h1,r,mat='trim')
def dorm(s,u,v,face,h_base): s.dormer(u,v,face,h_base,w=1.3,h=1.25,depth=1.5)
def prismp(s,pts,h0,h1,mat='wall',cap=None):
    for i in range(len(pts)):
        a=pts[i]; b=pts[(i+1)%len(pts)]
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for k in range(n):
            s.seg((a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n),
                  (a[0]+(b[0]-a[0])*(k+1)/n,a[1]+(b[1]-a[1])*(k+1)/n),h0,h1,mat)
    if cap:
        cu=sum(p[0] for p in pts)/len(pts); cv=sum(p[1] for p in pts)/len(pts)
        for i in range(len(pts)):
            a=pts[i]; b=pts[(i+1)%len(pts)]
            n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
            for k in range(n):
                p=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n)
                q=(a[0]+(b[0]-a[0])*(k+1)/n,a[1]+(b[1]-a[1])*(k+1)/n)
                s.B.g.triangle(cap,P(s.T(cu,cv),h1),P(s.T(*p),h1),P(s.T(*q),h1))
def wing(s,cx,cy,dx,dy,length,width,h0,h1=None,mat='wall'):
    if h1 is None: h1=h0; h0=0
    px,py=-dy,dx; ex,ey=cx+dx*length,cy+dy*length; w=width/2
    pts=[(cx-px*w,cy-py*w),(ex-px*w,ey-py*w),(ex+px*w,ey+py*w),(cx+px*w,cy+py*w)]
    prismp(s,pts,h0,h1,mat,cap='trim' if mat=='wall' else None)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(0,1)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-15,-2,-6,6,0,3.4); gable(s,-15,-2,-6,6,3.4,5.8,axis='u')
    pw(s,-2,6,-3,6,0,3.6); gable(s,-2,6,-3,6,3.6,6.0,axis='v')
    pw(s,6,14,-6,10,0,3.4); gable(s,6,14,-6,10,3.4,5.8,axis='v')
    # Stage 2: openings/features on modelled wall planes
    for x in (-0.5,2,4.5): wa(s,x,-3,'x',1.7,0.4,3.1,'arch')
    for x in (-11,-7): wa(s,x,-6,'x',1.2,1.0,2.7)
    for x in (8.5,11.5): wa(s,x,-6,'x',1.2,1.0,2.7)
    for y in (-2,2): wa(s,-15,y,'y',1.2,1.0,2.7)
    for y in (-2,2,6): wa(s,14,y,'y',1.2,1.0,2.7)
    for x in (-11,-7,9,12): wa(s,x,6 if x<0 else 10,'x',1.2,1.0,2.7)
    wa(s,2,6,'x',2.4,0.4,3.1,'door')
    # Stage 3: materials/refinement (candidate judged)
    s.chimney(-15.4,0,2.0,6.0,1.0,mat='trim')
    s.box(-1,5,-7.5,-3,0,0.2,mat='trim'); gable(s,-1,5,-7.5,-3,2.9,4.0,axis='v',over=0.25)
    for (x,y) in ((-0.6,-7.1),(4.6,-7.1)): col(s,x,y,0.2,2.9,0.14)
    s.band(-15,-2,-6,6,0,0.45,mat='trim',off=0.05); s.band(6,14,-6,10,0,0.45,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.4m/total 6.0m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
