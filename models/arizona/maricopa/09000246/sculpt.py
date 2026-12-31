#!/usr/bin/env python3
"""Dowdy, George O., Rental Cottage (09000246), 6818 N. 60th Ave., Glendale.
Evidence: 1932 cobblestone rental cottage, National Folk gable-front-and-wing, L-shaped ~24ft wide x 28ft deep plus 14ft rear addition, low-pitched gable metal roof, river cobble walls in rough coursing with larger shiner stones, front porch and rear room additions. Text read; Photos PDF not digitized.
MATCH: REJECT point-in 442.4m2 merged row; chosen candidate1 area98.9m2 dist10.7m north toward documented north property line, size fits 24x42ft L cottage. identity_held reassignment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000246"; NAME='Dowdy, George O., Rental Cottage'; GERS="a474d311-394b-47d6-ac8d-04ac0884e5eb"
ANG=0; EAVE=2.9; TOTAL=4.8
WALL=[0.55, 0.52, 0.48, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-112.18957600,33.53756911)
FOOTPRINTS=[{'gersId': 'a474d311-394b-47d6-ac8d-04ac0884e5eb', 'version': 1, 'outline': [[-112.189555, 33.537561], [-112.189496, 33.53756], [-112.189494, 33.537614], [-112.189655, 33.537616], [-112.189657, 33.537563], [-112.189608, 33.537562], [-112.189609, 33.537543], [-112.189555, 33.537542], [-112.189555, 33.537561]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000c5724bab210c5cc0724d81cccec4404043aed4b3200c5cc0a2d11dc4cec44040723271ab200c5cc095ef1989d0c4404077a1b94e230c5cc036e7e099d0c44040471d1d57230c5cc0134548ddcec44040d7c39789220c5cc043c9e4d4cec44040bf81c98d220c5cc0cc988235cec44040c5724bab210c5cc0fc1c1f2dcec44040c5724bab210c5cc0724d81cccec44040",-112.18957600,33.53756911)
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
    pw(s,-2,7,-3,5,0,2.9); gable(s,-2,7,-3,5,2.9,4.8,axis='u')
    pw(s,-7,-2,0,5,0,2.6); gable(s,-7,-2,0,5,2.6,4.1,axis='u')
    # Stage 2: openings/features on modelled wall planes
    wa(s,7,1,'y',1.05,0.15,2.4,'door'); wa(s,7,3.6,'y',1.0,1.0,2.4)
    for x in (0,3,5.5): wa(s,x,-3,'x',0.95,1.0,2.4); wa(s,x,5,'x',0.95,1.0,2.4)
    wa(s,-7,2.5,'y',0.9,1.0,2.3); wa(s,-4.5,0,'x',0.9,1.0,2.3)
    # Stage 3: materials/refinement (candidate judged)
    s.box(7,8.6,-1,4.5,0,0.22,mat='trim'); s.roof_shed_u(7,8.6,-1,4.5,2.75,2.45)
    for y in (-0.7,1.7,4.2): col(s,8.35,y,0.22,2.45,0.09)
    s.band(-2,7,-3,5,0,0.4,mat='trim',off=0.05)
    # stage-5: legible cobble coursing -- regular stone-tone course bands on both
    # ranges, corner piers, and staggered shiner-stone panels on front/south faces
    for h in (0.75,1.45,2.15):
        s.band(-2,7,-3,5,h,h+0.13,mat='trim',off=0.045)
        s.band(-7,-2,0,5,h,h+0.13,mat='trim',off=0.045)
    for (x,y) in ((7,-3),(7,5),(-2,-3),(-7,0),(-7,5)):
        s.box(x-0.28,x+0.28,y-0.28,y+0.28,0,2.9 if x>-7 else 2.6,mat='wall')
    for row,h in enumerate((0.45,1.15,1.85,2.45)):
        for y in (-2.2,-0.6,1.0,2.6,4.2):
            yy=y+(0.4 if row%2 else 0)
            if yy<4.7: s.box(6.96,7.14,yy-0.55,yy+0.55,h,h+0.42,mat='trim')
        for x in (-1.0,1.2,3.4,5.6):
            xx=x+(0.5 if row%2 else 0)
            if xx<6.4: s.box(xx-0.7,xx+0.7,-3.14,-2.96,h,h+0.42,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 2.9m/total 4.8m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
