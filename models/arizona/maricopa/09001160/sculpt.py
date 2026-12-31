#!/usr/bin/env python3
"""Buckeye Union High School School A-Wing (09001160), 902 E. Eason Ave., Buckeye.
Evidence: 1928/1930 Spanish Colonial Revival A-Wing 17500sqft, four connected units (admin, E/W wings, auditorium) forming U/L around interior courtyards, one story + basement sections, light beige-peach plaster masonry, gabled Spanish clay tile roofs all sections, cross-gables at south elevation ends, arched entry with art-stone transom, recessed arched niches with keystones/blue-green oval stones at south ends, 108 windows (22+4 south), chimney above boiler room in west courtyard with B emblem (blank). Text read; photos in text.
MATCH: REJECT nearest 209.1m2 fragment and 1851m2 newer school NE; chosen candidate2 area1677.6m2 dist72.4m south, name District Administrative Office, area matches documented 17500sqft=1626m2. identity_held reassignment, NRHP point offset north. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09001160"; NAME='Buckeye Union High School School A-Wing'; GERS="a5663b84-a516-4f0b-8204-326a7249f5d2"
ANG=0; EAVE=4.8; TOTAL=8.2
WALL=[0.87, 0.78, 0.66, 1]; ROOF=[0.6, 0.32, 0.24, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.57820690,33.37453220)
FOOTPRINTS=[{'gersId': 'a5663b84-a516-4f0b-8204-326a7249f5d2', 'version': 1, 'outline': [[-112.5783974, 33.3747147], [-112.5784767, 33.3746689], [-112.5783344, 33.3745229], [-112.5783771, 33.3744635], [-112.5783812, 33.3743871], [-112.5783426, 33.3743107], [-112.5782674, 33.3742751], [-112.5781738, 33.3742734], [-112.5780864, 33.374309], [-112.5780397, 33.3743786], [-112.5780377, 33.3744482], [-112.5780844, 33.3745195], [-112.5780458, 33.3745416], [-112.5779218, 33.3746468], [-112.577997, 33.3747046], [-112.5780925, 33.3747334], [-112.578184, 33.3747538], [-112.5782938, 33.3747453], [-112.5783974, 33.3747147]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000da45877604255cc04ceabaa6f6af4040dfff22c305255cc0062a8826f5af4040b789496e03255cc0328dcb5df0af40405750622104255cc0d905836beeaf4040c2a7943204255cc0ab459feaebaf40408d38ae9003255cc07d85bb69e9af4040f3d5445502255cc0831a193fe8af4040dc99aecc00255cc0a161d630e8af4040cb90195eff245cc09acc785be9af40408ad2399afe245cc040a951a3ebaf4040b956d691fe245cc0e6852aebedaf4040fa14b655ff245cc06d1b4641f0af4040c5a5cfb3fe245cc0ea7ea9faf0af40404fa9b7abfc245cc089c6246df4af4040e90b21e7fd245cc094540152f6af40400664af77ff245cc004dc9843f7af404082c476f700255cc09f86b9eef7af4040b19effc302255cc034ea6ba7f7af4040da45877604255cc04ceabaa6f6af4040",-112.57820690,33.37453220)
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
    pw(s,-16,16,-24,-14,0,4.8); gable(s,-16,16,-24,-14,4.8,7.2,axis='u')
    pw(s,-22,-14,-14,14,0,4.8); gable(s,-22,-14,-14,14,4.8,7.0,axis='v')
    pw(s,14,22,-14,14,0,4.8); gable(s,14,22,-14,14,4.8,7.0,axis='v')
    pw(s,-9,9,-6,20,0,6.2); gable(s,-9,9,-6,20,6.2,8.2,axis='v')
    pw(s,-14,-9,-14,-6,0,4.2); flat(s,-14,-9,-14,-6,4.2,0.4)
    pw(s,9,14,-14,-6,0,4.2); flat(s,9,14,-14,-6,4.2,0.4)
    pw(s,-22,-14,-24,-14,0,4.8); gable(s,-22,-14,-24,-14,4.8,7.0,axis='v')
    pw(s,14,22,-24,-14,0,4.8); gable(s,14,22,-24,-14,4.8,7.0,axis='v')
    # Stage 2: openings/features on modelled wall planes
    wa(s,0,-24,'x',2.4,0.15,3.4,'arch')
    # stage-5: documented south rhythm -- 22 windows (11 each side of entry)
    # plus 4 small upper windows, all flat panels on the v=-24 wall plane
    for i in range(11):
     wa(s,-19.8+1.7*i,-24,'x',1.05,1.2,3.4); wa(s,2.8+1.7*i,-24,'x',1.05,1.2,3.4)
    for x in (-18,-6,6,18): wa(s,x,-24,'x',0.9,3.7,4.35)
    for y in range(-10,14,4):
     wa(s,-22,y,'y',1.2,1.2,3.4); wa(s,22,y,'y',1.2,1.2,3.4)
    for y in range(-2,19,5):
     wa(s,-9,y,'y',1.4,1.4,4.6); wa(s,9,y,'y',1.4,1.4,4.6)
    # stage-5: recessed arched niches on the external south facade ends (v=-24),
    # with trim keystone and blank oval-stone disc (blue-green stone not modelled)
    for x in (-21.2,21.2):
        wa(s,x,-24,'x',0.9,0.8,3.6,'arch')
        s.box(x-0.22,x+0.22,-24.2,-23.95,3.55,3.95,mat='trim')
        s.win(((x-6,-24),(x+6,-24)),0.5,0.5,2.7,3.2,'disc',mat='trim')
    # Stage 3: materials/refinement (candidate judged)
    s.chimney(-11.5,2,4.5,8.0,0.9)
    s.box(-2.2,2.2,-24.4,-23.9,3.6,4.3,mat='trim')
    s.steps(((-2,-24),(2,-24)),0.5,w=3.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.8m/total 8.2m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
