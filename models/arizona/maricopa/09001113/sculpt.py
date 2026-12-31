#!/usr/bin/env python3
"""Villa del Coronado (09001113), 100-190 E. Coronado Rd., Phoenix.
Evidence: Modern garden apartments, 14 apartment buildings + garages around two courtyards/pools; salmon-pink concrete block with mauve trim, red/buff brick inset rectangles/quoins, very low-pitched hipped light-gray asphalt roofs with deep projecting eaves and small louvered cupolas, long balconies/terraces with open metal railings, sliding glass doors wrapping corners, steel casements, brick entry enclosures with convex steel hoods, three-story U-shaped buildings 140/150 facing Coronado. Text read; photos in text.
MATCH: score38.7 dist1.3m area2078.5m2 U-shaped merged complex mass around courtyard (not single 483m2/floor building); modelled as south 3-story bar + 2-story legs within footprint. identity_held merged complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09001113"; NAME='Villa del Coronado'; GERS="a4c4e336-b652-40f2-929e-765f4a0d0a05"
ANG=0; EAVE=9.0; TOTAL=11.6
WALL=[0.88, 0.72, 0.68, 1]; ROOF=[0.72, 0.72, 0.7, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="ashlar"
ANCHOR=(-112.07032064,33.46897118)
FOOTPRINTS=[{'gersId': 'a4c4e336-b652-40f2-929e-765f4a0d0a05', 'version': 1, 'outline': [[-112.0704212, 33.4691437], [-112.0705441, 33.4691442], [-112.0705469, 33.4685743], [-112.0700964, 33.4685728], [-112.0700937, 33.4691427], [-112.0702127, 33.4691431], [-112.0702128, 33.4691204], [-112.0702318, 33.4691205], [-112.0702322, 33.4690236], [-112.0702525, 33.4690236], [-112.0702525, 33.4690103], [-112.0702668, 33.4690103], [-112.0702673, 33.4688958], [-112.0702502, 33.4688957], [-112.0702503, 33.4688826], [-112.0702277, 33.4688826], [-112.0702282, 33.4687791], [-112.0704008, 33.4687797], [-112.0704003, 33.4688856], [-112.0703796, 33.4688856], [-112.0703795, 33.4688962], [-112.0703676, 33.4688962], [-112.0703671, 33.4690107], [-112.070383, 33.4690107], [-112.070383, 33.4690241], [-112.0704041, 33.4690241], [-112.0704037, 33.4691211], [-112.0704213, 33.4691211], [-112.0704212, 33.4691437]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001d0000007cbcebc781045cc0ed4f98e60cbc4040409b66cb83045cc0d60dcaea0cbc4040631525d783045cc0801f1f3efabb40404f649c757c045cc0c7e58931fabb4040f649496a7c045cc01dd434de0cbc4040e390685d7e045cc070d28fe10cbc4040adf0d35d7e045cc077f123230cbc4040e90885ad7e045cc00cb1fa230cbc4040138832af7e045cc0ae861ff708bc4040957d57047f045cc0ae861ff708bc4040957d57047f045cc05bfe8d8708bc4040a7ff51407f045cc05bfe8d8708bc40409bde6a427f045cc0aa1d0fc704bc404066e2b1fa7e045cc0155e38c604bc404030421dfb7e045cc0ec54545804bc40407eb1529c7e045cc0ec54545804bc404072906b9e7e045cc02fc61bf400bc40402f675b7281045cc0ac4324f900bc40403b88427081045cc05dc87e7104bc40408e13701981045cc05dc87e7104bc4040c4b3041981045cc0fe1b6aca04bc4040ac2c1be780045cc0fe1b6aca04bc4040b84d02e580045cc0aefce88a08bc404071ccb22781045cc0aefce88a08bc404071ccb22781045cc0964451fb08bc404047c0328081045cc0964451fb08bc40401d41857e81045cc0892e03290cbc4040471c57c881045cc0892e03290cbc40407cbcebc781045cc0ed4f98e60cbc4040",-112.07032064,33.46897118)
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
    s.B.c=T(0,-12)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-21,21,-44,-21,0,9.0); hip(s,-21,21,-44,-21,9.0,10.6,6,over=0.7)  # stage-5: deep eaves
    pw(s,-21,-7,-21,19,0,6.2); hip(s,-21,-7,-21,19,6.2,7.8,4,over=0.7)
    pw(s,9,21,-21,19,0,6.2); hip(s,9,21,-21,19,6.2,7.8,4,over=0.7)
    # Stage 2: openings/features on modelled wall planes
    for x in range(-18,20,6):
     for h in (0.4,3.4,6.4): wa(s,x,-44,'x',3.4,h,h+2.2)
    for y in range(-16,18,6):
     for h in (0.4,3.4):
      wa(s,-21,y,'y',3.2,h,h+2.2); wa(s,21,y,'y',3.2,h,h+2.2)
    s.B.c=T(-14,0)
    for y in range(-16,18,6):
     for h in (0.4,3.4): wa(s,-7,y,'y',3.2,h,h+2.2)
    s.B.c=T(15,0)
    for y in range(-16,18,6):
     for h in (0.4,3.4): wa(s,9,y,'y',3.2,h,h+2.2)
    s.B.c=T(0,-32)
    for x in range(-18,20,6):
     for h in (0.4,3.4,6.4): wa(s,x,-21,'x',3.4,h,h+2.2)
    s.B.c=T(0,-12)
    # Stage 3: materials/refinement (candidate judged)
    for h in (0.25,3.25,6.25):
     s.box(-20,20,-45.6,-44,h,h+0.22,mat='trim')
     s.rail(((-20,-45.55),(20,-45.55)),h+0.22,h+1.1,n=24)
    for h in (0.25,3.25):
     s.box(-22.6,-21,-20,18,h,h+0.22,mat='trim'); s.box(21,22.6,-20,18,h,h+0.22,mat='trim')
     s.rail(((-22.55,-20),(-22.55,18)),h+0.22,h+1.1,n=20)
     s.rail(((22.55,-20),(22.55,18)),h+0.22,h+1.1,n=20)
    for (x,y,h) in ((0,-32,10.6),(-14,0,7.8),(15,0,7.8)):
     s.box(x-0.7,x+0.7,y-0.7,y+0.7,h-0.5,h+0.3,mat='trim'); s.pyramid(x,y,0.9,0.9,h+0.3,h+1.0,mat='roof')
    wa(s,0,-44,'x',2.0,0.15,2.7,'door')
    # stage-5: brick inset rectangles on south piers (per floor) + quoins at corners
    for x in (-15,-9,-3,3,9,15):
        for h in (0.9,3.9,6.9): s.box(x-0.75,x+0.75,-44.2,-44.02,h,h+1.5,mat='trim')
    for (x,y,top) in ((-21,-44,9),(21,-44,9),(-21,19,6.2),(21,19,6.2),(-7,19,6.2),(9,19,6.2)):
        h=0.3
        while h<top-0.4:
            s.box(x-0.42,x+0.42,y-0.42,y+0.42,h,h+0.55,mat='trim'); h+=1.1
    # stage-5: brick entry enclosures with stepped convex hoods (south + leg outer faces)
    for sx in (-1,1):
        s.box(sx*1.45-0.14,sx*1.45+0.14,-45.1,-44,0,2.85,mat='wall')
    s.box(-1.7,1.7,-45.25,-44,2.85,3.02,mat='trim'); s.box(-1.7,1.7,-44.85,-44,3.02,3.22,mat='trim')
    s.box(-1.7,1.7,-44.45,-44,3.22,3.38,mat='trim')
    for (x,sgn) in ((-21,-1),(21,1)):
        wa(s,x,0,'y',1.6,0.15,2.7,'door')
        s.box(min(x,x+sgn*1.1),max(x,x+sgn*1.1),-1.35,-1.1,0,2.85,mat='wall')
        s.box(min(x,x+sgn*1.1),max(x,x+sgn*1.1),1.1,1.35,0,2.85,mat='wall')
        s.box(min(x,x+sgn*1.25),max(x,x+sgn*1.25),-1.6,1.6,2.85,3.02,mat='trim')
        s.box(min(x,x+sgn*0.85),max(x,x+sgn*0.85),-1.6,1.6,3.02,3.22,mat='trim')
    # stage-5: inner-courtyard balconies + corner-wrapping sliding doors, south corners
    for h in (0.25,3.25):
        s.box(-7,-5.5,-20,18,h,h+0.22,mat='trim'); s.box(7.5,9,-20,18,h,h+0.22,mat='trim')
        s.rail(((-5.55,-20),(-5.55,18)),h+0.22,h+1.1,n=20)
        s.rail(((7.55,-20),(7.55,18)),h+0.22,h+1.1,n=20)
    for h in (0.4,3.4,6.4):
        wa(s,19.6,-44,'x',2.2,h,h+2.2); wa(s,-19.6,-44,'x',2.2,h,h+2.2)
    for h in (0.4,3.4):
        wa(s,21,-19,'y',2.2,h,h+2.2); wa(s,-21,-19,'y',2.2,h,h+2.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 9.0m/total 11.6m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
