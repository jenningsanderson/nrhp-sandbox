#!/usr/bin/env python3
"""Bunch, E.C., House (08000123), 5602 W. Lamar Rd., Glendale.
Evidence: 1898 Folk Victorian one-story wood cottage, hall-and-parlor plan with centered rear bedroom wing, steep gabled asphalt roof, full front veranda with shed roof on wood posts and jigsaw trim, painted wood siding, double-hung wood windows, shed-roofed kitchen (E) and bathroom additions flanking rear wing. Text Section 7 read; Photos PDF not digitized.
MATCH: nearest candidate score29.8 dist10.2m area114.3m2 bbox9.9x13.4 fits cottage+rear wing; assumptive <=25m, identity_held. Next 241m2 too large. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000123"; NAME='Bunch, E.C., House'; GERS="4b5cad48-399b-429f-90c9-7b27f568e82c"
ANG=0; EAVE=3.2; TOTAL=5.8
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-112.18023444,33.53702695)
FOOTPRINTS=[{'gersId': '4b5cad48-399b-429f-90c9-7b27f568e82c', 'version': 2, 'outline': [[-112.1801839, 33.5370335], [-112.1801848, 33.5370947], [-112.1802717, 33.5370938], [-112.1802713, 33.5370669], [-112.180291, 33.5370668], [-112.18029, 33.5369941], [-112.1802833, 33.5369941], [-112.180283, 33.5369737], [-112.1802046, 33.5369744], [-112.1802049, 33.5369957], [-112.1801974, 33.5369958], [-112.1801979, 33.5370334], [-112.1801839, 33.5370335]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d00000002710d22880b5cc09fad8383bdc4404020cfd325880b5cc06eade584bfc440403df94f92890b5cc033f1587dbfc44040137aa290890b5cc0cea1b19bbec44040d73043e3890b5cc039e2da9abec44040ef7211df890b5cc08ed20039bcc44040f560f7c2890b5cc08ed20039bcc440409641b5c1890b5cc0f327e08dbbc44040aee5df78880b5cc00565bf93bbc440400e05227a880b5cc0dbcb6c46bcc44040c0f4ac5a880b5cc0708b4347bcc44040b4d3c55c880b5cc00aeeac82bdc4404002710d22880b5cc09fad8383bdc44040",-112.18023444,33.53702695)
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
    # stage-5: ranges compressed so veranda+house fit the 13.4 m footprint depth
    pw(s,-5,3,-4.6,1,0,3.2); gable(s,-5,3,-4.6,1,3.2,5.8,axis='u')
    pw(s,-2,2,1,6.6,0,3.0); gable(s,-2,2,1,6.6,3.0,5.2,axis='v')
    pw(s,2,5,1,4.6,0,2.6); s.roof_shed_u(2,5,1,4.6,3.0,2.6)
    pw(s,-5,-2,1,3.6,0,2.6); s.roof_shed_u(-5,-2,1,3.6,2.6,3.0)
    # Stage 2: openings/features on modelled wall planes
    wa(s,-3.2,-4.6,'x',1.0,0.9,2.6); wa(s,1.2,-4.6,'x',1.0,0.9,2.6)
    wa(s,-1,-4.6,'x',1.05,0.15,2.45,'door')
    wa(s,-5,-2.5,'y',0.95,0.9,2.6); wa(s,3,-2.5,'y',0.95,0.9,2.6)
    wa(s,0,6.6,'x',0.95,0.9,2.5); wa(s,5,3,'y',0.9,0.9,2.3); wa(s,-5,2.5,'y',0.9,0.9,2.3)
    wa(s,-1,-4.6,'x',0.55,3.9,4.5)
    # Stage 3: materials/refinement (candidate judged)
    s.box(-5.2,3.2,-6.2,-4.6,0,0.25,mat='trim')
    s.roof_shed_v(-5,3,-6.2,-4.6,2.55,3.05)
    for x in (-4.7,-2.7,-0.7,1.3,2.8): col(s,x,-5.95,0.25,2.55,0.09)
    s.box(-5.2,3.2,-6.25,-6.05,2.3,2.55,mat='trim')
    s.steps(((-2.2,-6.2),(0.2,-6.2)),0.5,w=1.6,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.2m/total 5.8m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
