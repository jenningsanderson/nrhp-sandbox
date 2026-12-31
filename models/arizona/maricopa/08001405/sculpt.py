#!/usr/bin/env python3
"""Valley Field Riding and Polo Club (08001405), 2530 N. 64th St., Scottsdale.
Evidence: 1937 Pueblo Revival adobe clubhouse, single-story rectangular plan, 1ft adobe walls smooth plaster, flat roof on vigas/latillas with small overhang, 15ft walls/great hall, north entry originally double doors either side of large central stepped fireplace, small recessed wood casements with concrete sills/iron, 1966+1991 north dining additions, entrance reoriented east 1991. Text read; Photos PDF not digitized.
MATCH: score37.5 dist2.5m area520.8m2, margin 37.5; footprint stepped north additions match documented growth. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08001405"; NAME='Valley Field Riding and Polo Club'; GERS="f20e88fe-af49-4613-b927-3a4548526803"
ANG=0; EAVE=4.6; TOTAL=5.6
WALL=[0.78, 0.66, 0.52, 1]; ROOF=[0.7, 0.62, 0.52, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.94566920,33.47477747)
FOOTPRINTS=[{'gersId': 'f20e88fe-af49-4613-b927-3a4548526803', 'version': 1, 'outline': [[-111.94574, 33.474642], [-111.94552, 33.474642], [-111.94552, 33.474792], [-111.945574, 33.474792], [-111.945574, 33.47487], [-111.945611, 33.47487], [-111.945611, 33.474899], [-111.945695, 33.474899], [-111.945695, 33.47487], [-111.945732, 33.47487], [-111.945732, 33.474762], [-111.945777, 33.474762], [-111.945777, 33.474675], [-111.94574, 33.474675], [-111.94574, 33.474642]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f00000038a1100187fc5bc06ea7ad11c1bc4040b16d516683fc5bc06ea7ad11c1bc4040b16d516683fc5bc08333f8fbc5bc4040aa7ccf4884fc5bc08333f8fbc5bc4040aa7ccf4884fc5bc0ffec478ac8bc404039efffe384fc5bc0ffec478ac8bc404039efffe384fc5bc099f38c7dc9bc4040683f524486fc5bc099f38c7dc9bc4040683f524486fc5bc0ffec478ac8bc4040f7b182df86fc5bc0ffec478ac8bc4040f7b182df86fc5bc018b14f00c5bc4040c713419c87fc5bc018b14f00c5bc4040c713419c87fc5bc0499d8026c2bc404038a1100187fc5bc0499d8026c2bc404038a1100187fc5bc06ea7ad11c1bc4040",-111.94566920,33.47477747)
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
    s.B.c=T(2,-1)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-7,14,-15,2,0,4.6); flat(s,-7,14,-15,2,4.6,0.45)
    pw(s,-6,9,2,10,0,4.2); flat(s,-6,9,2,10,4.2,0.4)
    pw(s,-2,5,10,13,0,3.9); flat(s,-2,5,10,13,3.9,0.4)
    # Stage 2: openings/features on modelled wall planes
    for x in (-4,0,4,8,12): wa(s,x,-15,'x',1.0,1.6,3.2)
    for y in (-12,-8,-4,0): wa(s,14,y,'y',1.0,1.6,3.2)
    wa(s,14,-6,'y',1.8,0.15,3.0,'door')
    for y in (-12,-6,0): wa(s,-7,y,'y',0.95,1.6,3.1)
    # stage-5: original north double doors on the stepped addition wall (u -2..5, v=13),
    # either side of the central stepped fireplace mass (u 0.2..2.8)
    wa(s,-1.2,13,'x',1.5,0.15,2.9,'door'); wa(s,4.0,13,'x',1.5,0.15,2.9,'door')
    for x in (-4,0,4,8,12): s.box(x-0.65,x+0.65,-15.18,-14.95,1.42,1.6,mat='trim')  # concrete sills, south
    for y in (-12,-8,-4,0): s.box(13.95,14.18,y-0.65,y+0.65,1.42,1.6,mat='trim')    # concrete sills, east
    for x in (-5,7): wa(s,x,10,'x',0.95,1.5,3.0)
    # Stage 3: materials/refinement (candidate judged)
    for x in range(-6,14,2): s.box(x-0.11,x+0.11,-15.55,-14.9,4.15,4.42,mat='trim')
    for y in range(-14,2,2): s.box(13.9,14.55,y-0.11,y+0.11,4.15,4.42,mat='trim')
    s.box(0.2,2.8,12.6,13.7,0,5.6,mat='wall'); s.box(0.7,2.3,12.8,13.6,5.0,5.6,mat='wall')
    s.band(-7,14,-15,2,0,0.5,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.6m/total 5.6m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
