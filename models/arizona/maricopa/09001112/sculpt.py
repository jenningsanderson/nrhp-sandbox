#!/usr/bin/env python3
"""Palm Lane Gardens (09001112), 101-115 E. Palm La., Phoenix.
Evidence: Modern garden apartments: eight two-story red-brick buildings + garages around courtyard/pool; modelled matched N-S apartment building (107/109 type, largest). Low-pitched hipped asphalt roof, brick firewall bisecting roof, deep eaves, vertical brick facade wall flush with eave concealing side-facing entry doors with geometric brick relief (concave on N-S buildings), front/rear balconies-terraces with steel frames/concrete decks/open railings, sliding glass doors, aluminum sliding windows. Text read; photos in text.
MATCH: score90 point-in area343.6m2 rect14x24.5 one apartment building; complex principal building only, other 10 buildings/garages not modelled. identity flag complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09001112"; NAME='Palm Lane Gardens'; GERS="a4dc64ea-14ae-442b-a4d8-ca258d5a506b"
ANG=0; EAVE=6.0; TOTAL=7.6
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-112.07052200,33.46823212)
FOOTPRINTS=[{'gersId': 'a4dc64ea-14ae-442b-a4d8-ca258d5a506b', 'version': 1, 'outline': [[-112.0704616, 33.4683208], [-112.0706126, 33.4683208], [-112.0706126, 33.4680991], [-112.0704616, 33.4680991], [-112.0704616, 33.4683208]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ede75e7182045cc0ae049ceff1bb4040e0ebb5ea84045cc0ae049ceff1bb4040e0ebb5ea84045cc0bee4daabeabb4040ede75e7182045cc0bee4daabeabb4040ede75e7182045cc0ae049ceff1bb4040",-112.07052200,33.46823212)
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
    s.B.c=T(-1,-2)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-8,6,-15,10,0,6.0); hip(s,-8,6,-15,10,6.0,7.6,3.0,over=0.65)  # stage-5: deep eaves
    s.box(-1.6,-0.4,-15,10,6.0,7.0,mat='wall')
    # Stage 2: openings/features on modelled wall planes
    for y in (-11,-6,2,7):
     wa(s,6,y,'y',2.6,0.3,2.6); wa(s,6,y,'y',2.6,3.3,5.6)
     wa(s,-8,y,'y',2.6,0.3,2.6); wa(s,-8,y,'y',2.6,3.3,5.6)
    for x in (-5,1):
     wa(s,x,-15,'x',1.6,1.0,2.6); wa(s,x,-15,'x',1.6,4.0,5.6)
     wa(s,x,10,'x',1.6,1.0,2.6); wa(s,x,10,'x',1.6,4.0,5.6)
    # Stage 3: materials/refinement (candidate judged)
    s.box(6,7.6,-3.2,0.8,0,6.4,mat='wall'); s.box(-9.6,-8,-3.2,0.8,0,6.4,mat='wall')
    # stage-5: geometric brick relief grid on both entry-concealing walls,
    # side-facing entry doors in the entry-wall side faces
    for yy in (-2.6,-1.2,0.2):
        s.box(7.55,7.78,yy-0.18,yy+0.18,0.6,5.8,mat='trim')
        s.box(-9.78,-9.55,yy-0.18,yy+0.18,0.6,5.8,mat='trim')
    for h in (1.4,2.8,4.2,5.6):
        s.box(7.55,7.78,-3.0,0.6,h,h+0.22,mat='trim')
        s.box(-9.78,-9.55,-3.0,0.6,h,h+0.22,mat='trim')
    wa(s,6.8,-3.2,'x',1.0,0.15,2.4,'door'); wa(s,-8.8,0.8,'x',1.0,0.15,2.4,'door')
    # stage-5: brick piers between bays; balconies as segmented terraces per bay
    for y in (-13.8,-8.5,4.5,9.3):
        s.box(6,6.28,y-0.35,y+0.35,0,6.0,mat='wall'); s.box(-8.28,-8,y-0.35,y+0.35,0,6.0,mat='wall')
    for h in (0.25,3.25):
     for y in (-11,-6,2,7):
        s.box(6,7.7,y-1.9,y+1.9,h,h+0.22,mat='trim'); s.box(-9.7,-8,y-1.9,y+1.9,h,h+0.22,mat='trim')
        s.rail(((7.65,y-1.85),(7.65,y+1.85)),h+0.22,h+1.15,n=7)
        s.rail(((-9.65,y-1.85),(-9.65,y+1.85)),h+0.22,h+1.15,n=7)
        s.box(6,7.7,y+1.9,y+2.05,h,h+1.15,mat='trim'); s.box(-9.7,-8,y+1.9,y+2.05,h,h+1.15,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 6.0m/total 7.6m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
