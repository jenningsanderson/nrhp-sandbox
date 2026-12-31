#!/usr/bin/env python3
"""Bennitt Mansion (09000609), 126 E. County Club Dr., Phoenix.
Evidence: 1928 Spanish Colonial Revival two-story adobe mansion 5084sqft, low-pitched hip clay tile roof, dark shallow overhangs/heavy rafters, plastered adobe with art-stone trim, arched front doorway with stone jambs/voussoirs, paired French doors above entry, narrow arched stained-glass windows by door, paired casements, solarium east with arched windows, wrought-iron balconet, sketch plan in text viewed (garage/guest west separate, not modelled). Photos in text.
MATCH: Chosen candidate1 score22.8 dist17.2m area341.5m2 U/L shape matches sketch-plan mansion around terrace; nearer candidate0 362.9m2 long L west rejected as neighbour/garage-side mass by plan convergence. identity_held (score<34, nearest<=25 assumptive). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000609"; NAME='Bennitt Mansion'; GERS="f2a54675-aa64-45c2-bf30-0aecbffe1400"
ANG=0; EAVE=6.2; TOTAL=8.4
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.6, 0.34, 0.24, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.05871627,33.48061473)
FOOTPRINTS=[{'gersId': 'f2a54675-aa64-45c2-bf30-0aecbffe1400', 'version': 2, 'outline': [[-112.058873, 33.480707], [-112.058871, 33.480533], [-112.058788, 33.480533], [-112.058789, 33.480623], [-112.05866, 33.480624], [-112.058659, 33.480568], [-112.058571, 33.480568], [-112.058571, 33.480595], [-112.058611, 33.480595], [-112.058613, 33.480709], [-112.058873, 33.480707]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000084674293c4035cc0a9fa95ce87bd4040b3ebde8ac4035cc00bd3f71a82bd40406d59be2ec3035cc00bd3f71a82bd40405517f032c3035cc04b5af10d85bd40405665df15c1035cc01bd6541685bd40406ea7ad11c1035cc087c0914083bd40409e5f94a0bf035cc087c0914083bd40409e5f94a0bf035cc081cf0f2384bd4040e50b5a48c0035cc081cf0f2384bd4040b587bd50c0035cc049f25cdf87bd404084674293c4035cc0a9fa95ce87bd4040",-112.05871627,33.48061473)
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
    s.B.c=T(0,2)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-15,10,1,10,0,6.2); hip(s,-15,10,1,10,6.2,8.4,3.2)
    pw(s,-15,-7,-9,1,0,5.6); hip(s,-15,-7,-9,1,5.6,7.4,2.6)
    pw(s,5,13,-5,1,0,3.4); hip(s,5,13,-5,1,3.4,4.6,2.0)  # stage-5: one-story solarium
    # Stage 2: openings/features on modelled wall planes
    wa(s,0,1,'x',1.7,0.15,3.1,'arch'); wa(s,0,1,'x',1.7,3.7,5.5,'door')
    for x in (-11,-7,-3.5,3.5,7): wa(s,x,1,'x',1.3,1.2,3.0); wa(s,x,1,'x',1.3,4.0,5.8)
    for x in (-11,-6,0,6): wa(s,x,10,'x',1.3,1.2,3.0); wa(s,x,10,'x',1.3,4.0,5.8)
    for y in (-3.5,-1): wa(s,13,y,'y',1.4,0.7,2.9,'arch')
    for x in (7,10): wa(s,x,-5,'x',1.4,0.7,2.9,'arch')
    # stage-5: narrow arched stained-glass windows flanking the arched entry
    wa(s,-1.7,1,'x',0.55,0.9,3.0,'arch'); wa(s,1.7,1,'x',0.55,0.9,3.0,'arch'); wa(s,2.5,1,'x',0.55,0.9,3.0,'arch')
    for y in (-6,-3): wa(s,-15,y,'y',1.2,1.2,3.0)
    # Stage 3: materials/refinement (candidate judged)
    for (x,y) in ((-15,1),(10,1),(-15,10),(10,10)):
     s.box(x-0.35,x+0.35,y-0.35,y+0.35,0,6.2,mat='trim')
    s.box(-1.3,1.3,0.55,1.0,3.35,3.65,mat='trim')  # entry lintel only; balconet moved
    # stage-5: wrought-iron balconet over SE bedroom front window (x=7, v=1, upper)
    s.box(6.2,7.8,0.45,1.0,3.65,3.9,mat='trim')
    s.rail(((6.3,0.5),(7.7,0.5)),3.9,4.7,n=7)
    s.rail(((6.3,0.5),(6.3,1.0)),3.9,4.7,n=3); s.rail(((7.7,0.5),(7.7,1.0)),3.9,4.7,n=3)
    s.chimney(-3,8.5,5.0,9.0,0.9)  # stage-5: chimney over north living-room fireplace
    # stage-5: heavy rafter tails under shallow overhangs, front and north eaves
    for x in range(-14,11,2):
        s.box(x-0.09,x+0.09,0.45,1.1,5.9,6.15,mat='trim')
        s.box(x-0.09,x+0.09,9.9,10.55,5.9,6.15,mat='trim')
    s.band(-15,10,1,10,5.85,6.2,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 6.2m/total 8.4m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
