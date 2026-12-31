#!/usr/bin/env python3
"""Bragg's Pies Building (08001313), 1301 Grand Ave., Phoenix.
Evidence: 1946 International/Streamline Moderne concrete bakery on triangular flat-iron lot at Grand/McKinley (45deg), 15ft Grand facade in six bays with 16ft pilasters and 11x5ft glass-block clerestories, curved corner display retail with floor-to-ceiling glass under cast-concrete eyebrow wrapping 30ft each facade, chamfered entry, McKinley office/loading facade stepping 15 to 12ft with 20ft loading door, 1952 30x140ft masonry addition NW lengthening facades, freestanding sign letters originally on eyebrow (blank band modelled, no lettering). Text read; Photos PDF not digitized.
MATCH: REJECT nearest 117.4m2 fragment across Grand; chosen candidate4 area1072m2 dist27.4m L-shaped wedge+addition fits documented original+1952 addition, apex toward NRHP point at Grand/McKinley corner. identity_held reassignment/merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08001313"; NAME="Bragg's Pies Building"; GERS="f68edab1-74aa-4816-b0ac-a6374486ac4e"
ANG=0; EAVE=4.6; TOTAL=5.4
WALL=[0.8, 0.78, 0.72, 1]; ROOF=[0.72, 0.7, 0.66, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.09103162,33.45897399)
FOOTPRINTS=[{'gersId': 'f68edab1-74aa-4816-b0ac-a6374486ac4e', 'version': 1, 'outline': [[-112.0910148, 33.4591431], [-112.0911711, 33.459143], [-112.0911718, 33.4587641], [-112.0911601, 33.4587617], [-112.0908528, 33.4587617], [-112.0908528, 33.4590376], [-112.0910148, 33.4590376], [-112.0910148, 33.4591431]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000008000000ed5cbd2fd3055cc08f577b33c5ba4040c8354fbfd5055cc0fa97a432c5ba404051d43ec2d5055cc0190a33c8b8ba4040ce0c2c91d5055cc0241411b4b8ba404000304388d0055cc0241411b4b8ba404000304388d0055cc032d17bbec1ba4040ed5cbd2fd3055cc032d17bbec1ba4040ed5cbd2fd3055cc08f577b33c5ba4040",-112.09103162,33.45897399)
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
    s.B.c=T(2,-2)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    # stage-5: triangular flat-iron wedge -- 45-degree Grand Ave diagonal facade
    # to chamfered apex at Grand/McKinley, McKinley facade east; pale flat roof cap
    prismp(s,[(18,-26),(22,-22),(22,9),(3,9),(3,-11.9)],0,4.6,'wall','trim')
    prismp(s,[(-17,7),(3,-11.9),(3,23),(-17,23)],0,4.6,'wall','trim')
    for a,b in (((18,-26),(22,-22)),((22,-22),(22,9)),((22,9),(3,9)),((3,9),(3,23)),
                ((3,23),(-17,23)),((-17,23),(-17,7)),((-17,7),(18,-26))):
        s.seg(a,b,4.6,4.95,'wall')  # parapet on exterior wedge edges only
    # Stage 2: openings/features on modelled wall planes
    # six Grand Ave bays on the diagonal plane: glass-block clerestory over lower glazing
    for t in (0.10,0.26,0.42,0.58,0.74,0.88):
     s.win(((-17,7),(18,-26)),t,3.2,2.5,4.1); s.win(((-17,7),(18,-26)),t,3.0,0.4,2.2)
    for y in range(-16,6,6):
     wa(s,22,y,'y',3.2,2.5,4.1); wa(s,22,y,'y',3.0,0.4,2.2)
    wa(s,22,7,'y',3.6,0.2,3.6,'door')  # McKinley loading door, north end
    for x in (-13,-8,-3): wa(s,x,23,'x',0.9,2.6,3.5)
    wa(s,-10,23,'x',4.5,0.2,3.6,'door')
    wa(s,3,16,'y',1.2,0.2,2.8,'door'); wa(s,12,9,'x',1.4,1.2,3.2)
    # Stage 3: materials/refinement (candidate judged)
    # stage-5: curved corner display glass (dark glass panels + trim mullions,
    # low wall below), chamfered entry, eyebrow wrapping both facades, blank pale sign
    arc=[(18+4*math.sin(math.radians(a)),-22-4*math.cos(math.radians(a))) for a in range(0,91,15)]
    for p,q in zip(arc,arc[1:]):
        s.seg(p,q,0,0.4,'wall'); s.seg(p,q,0.4,3.9,'accent')
        wing(s,p[0],p[1],(q[0]-p[0])/math.hypot(q[0]-p[0],q[1]-p[1]),
             (q[1]-p[1])/math.hypot(q[0]-p[0],q[1]-p[1]),
             math.hypot(q[0]-p[0],q[1]-p[1]),1.1,3.9,4.25,mat='trim')
    for p in arc: col(s,p[0],p[1],0.4,3.9,0.07)
    s.win(((18,-26),(22,-22)),0.5,1.2,0.15,2.9,'door')
    wing(s,15.7,-25.6,-0.73,0.69,9.2,1.3,3.9,4.25,mat='trim')   # eyebrow, Grand diagonal (~30 ft)
    s.box(21.6,23.0,-22,-12.8,3.9,4.25,mat='trim')              # eyebrow, McKinley (~30 ft)
    wing(s,15.4,-25.3,-0.73,0.69,8.4,0.28,4.25,5.0,mat='trim') # blank pale sign, diagonal
    s.box(22.35,22.65,-21.5,-13.5,4.25,5.0,mat='trim')          # blank pale sign, McKinley
    for t in (0.02,0.18,0.34,0.50,0.66,0.82,0.96):
        x,y=-17+35*t-0.15,7-33*t-0.15; s.box(x-0.3,x+0.3,y-0.3,y+0.3,0,4.9,mat='wall')
    for y in range(-19,10,6): s.box(21.95,22.45,y-0.3,y+0.3,0,4.9,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.6m/total 5.4m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
