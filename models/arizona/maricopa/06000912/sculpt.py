#!/usr/bin/env python3
"""Wickenburg--Boetto House (06000912), 225 S. Washington St., Wickenburg.
Evidence: One-story adobe vernacular, L-shaped front-gable-and-wing, original ~31x32ft, steep intersecting gables, shed-roof enclosed NE porch, rear (S) kitchen and NW bathroom/screened-porch additions pre-1931, lime-stucco adobe on stone cobble foundation, molded concrete block porch base, 4/4 wood casements with wide trim, louvered gable vents, chimney at W wall by NW porch. Photos PDF viewed (front gable, porch left, screened addition right).
MATCH: score 40.5, dist 15.8m, area 127.2m2, name 'The Henry Wickenburg House' convergence; margin 20.1 over 16.5m2 shed. Diagonal footprint fits rotated lot/railroad alignment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 44deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000912"; NAME='Wickenburg--Boetto House'; GERS="28a2af5f-6713-4faf-b5e8-72b412846c21"
ANG=44; EAVE=3.2; TOTAL=5.8
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.72921148,33.96617488)
FOOTPRINTS=[{'gersId': '28a2af5f-6713-4faf-b5e8-72b412846c21', 'version': 3, 'outline': [[-112.7292808, 33.9661802], [-112.7291911, 33.9661014], [-112.7291075, 33.9661669], [-112.7291972, 33.9662457], [-112.7292808, 33.9661802]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000072666089ac2e5cc07885f4caabfb404031c22511ab2e5cc056cfee35a9fb40402cf180b2a92e5cc025fd625babfb40406d95bb2aab2e5cc048b368f0adfb404072666089ac2e5cc07885f4caabfb4040",-112.72921148,33.96617488)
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
    s.B.c=T(0,0)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-5,5,-4,1,0,3.2); gable(s,-5,5,-4,1,3.2,5.6,axis='u')
    pw(s,-1.5,2,1,5,0,3.2); gable(s,-1.5,2,1,5,3.2,5.4,axis='v')
    pw(s,2,5,1,4.5,0,2.7); s.roof_shed_v(2,5,1,4.5,3.1,2.7)
    pw(s,-5,-1.5,1,4,0,2.6); s.roof_shed_v(-5,-1.5,1,4,3.0,2.6)
    pw(s,-3,2,-6,-4,0,2.6); s.roof_shed_v(-3,2,-6,-4,2.6,3.0)
    # Stage 2: openings/features on modelled wall planes
    wa(s,0.25,5,'x',1.1,1.0,2.6); wa(s,0.25,5,'x',0.55,3.9,4.5)
    for u in (2.7,3.6,4.5): wa(s,u,4.5,'x',0.75,0.9,2.3)
    wa(s,3.5,1,'x',0.95,0.15,2.3,'door')
    for u in (-4.2,-3.2,-2.2): wa(s,u,4,'x',0.8,1.2,2.2)
    wa(s,-5,0,'y',1.0,1.0,2.5); wa(s,5,-1.5,'y',1.0,1.0,2.5)
    wa(s,-1,-6,'x',0.8,1.1,2.2); wa(s,0.8,-6,'x',0.8,1.1,2.2)
    wa(s,-5,-1.5,'y',0.55,3.8,4.4); wa(s,5,-1.5,'y',0.55,3.8,4.4)
    # Stage 3: materials/refinement (candidate judged)
    s.chimney(-2.2,0.6,3.4,5.8,0.65)
    s.band(-5,5,-4,1,0,0.55,mat='trim',off=0.05)
    s.steps(((-0.8,5),(1.3,5)),0.5,w=1.6,top=0.45,n=2)
    for u in (-4.6,-1.8,1.8,4.6): s.box(u-0.09,u+0.09,4.45,4.62,2.35,2.62,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.2m/total 5.8m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
