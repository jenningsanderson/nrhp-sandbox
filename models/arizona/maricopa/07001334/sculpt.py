#!/usr/bin/env python3
"""Phoenix Towers (07001334), 2201 N Central Ave., Phoenix.
Evidence: 1957 Modern high-rise, elongated X plan oriented N-S, 14 floors (12 residential) + roof terrace, four wings angling E/W from central block, projecting concrete balcony ledges/awnings with metal railings, unclad concrete columns, light-pink concrete block walls, aluminum double-hung/fixed windows, curved west lobby with cantilevered slab, flat elastomeric roof. Photos PDF viewed.
MATCH: score55 dist10m area1192m2 name-sim 1.00 'Phoenix Towers'; X footprint 38x56m fits documented plan. Overture height 21.4 rejected vs 14 floors. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07001334"; NAME='Phoenix Towers'; GERS="380f5975-1445-4a62-8de4-3d41aec49320"
ANG=0; EAVE=42.0; TOTAL=44.1
WALL=[0.84, 0.72, 0.66, 1]; ROOF=[0.75, 0.72, 0.68, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="ashlar"
ANCHOR=(-112.07319415,33.47167529)
FOOTPRINTS=[{'gersId': '380f5975-1445-4a62-8de4-3d41aec49320', 'version': 2, 'outline': [[-112.0734212, 33.4717903], [-112.0734051, 33.4717828], [-112.0732858, 33.4717291], [-112.0732516, 33.4717137], [-112.0732519, 33.4716889], [-112.0732525, 33.471645], [-112.0732529, 33.4716198], [-112.0732747, 33.4716093], [-112.0734191, 33.4715401], [-112.0733307, 33.4714116], [-112.0731643, 33.4714912], [-112.0731154, 33.4714201], [-112.0730511, 33.4714509], [-112.0730374, 33.4714575], [-112.0730632, 33.471495], [-112.0730167, 33.4715172], [-112.073088, 33.4716209], [-112.073148, 33.4715921], [-112.0731594, 33.4716087], [-112.07316, 33.4716858], [-112.0731613, 33.4717208], [-112.0731504, 33.4717409], [-112.0730887, 33.4717027], [-112.0730118, 33.471814], [-112.073059, 33.4718367], [-112.0730315, 33.4718766], [-112.0731167, 33.4719176], [-112.0731718, 33.4718379], [-112.0733206, 33.4719095], [-112.0733367, 33.471917], [-112.0734212, 33.4717903]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001f0000005135d5eeb2045cc0f788e29f63bc404004f74dabb2045cc05c68f86063bc4040b790ecb6b0045cc02789809e61bc40404d987a27b0045cc09f49511d61bc4040acb7bc28b0045cc06fb1474d60bc40406af6402bb0045cc0352905dd5ebc40409475ee2cb0045cc0b292a0095ebc4040f3075e88b0045cc0a6fe8bb15dbc4040b65906e6b2045cc054200e6d5bbc4040bd923f73b1045cc03f7a1e3757bc404006ef50b9ae045cc0082ddad259bc404060f536ecad045cc0aa166c7e57bc4040f55b85deac045cc0bb95ca8058bc4040a2180fa5ac045cc01afa27b858bc4040a2a24511ad045cc01f9dbaf259bc4040f5a33c4eac045cc031c0f4ac5abc4040b96e4a79ad045cc017ceda125ebc404024f1f274ae045cc0a74643215dbc40404799c3a4ae045cc0298183ac5dbc404006d847a7ae045cc06a7e463360bc40404db5bbacae045cc0e66be05861bc40401eec037fae045cc0c2d77c0162bc4040420d3a7cad045cc0abf70ac160bc4040374eaf39ac045cc0c1e5b16664bc40406ceba7ffac045cc0bac61d2565bc4040fb04508cac045cc0b45fd27366bc4040a7d2aaf1ad045cc01234c1cb67bc404053ffc5d8ae045cc0b4c12e2f65bc4040e1c7e248b1045cc0fb95ce8767bc40402e066a8cb1045cc095b6b8c667bc40405135d5eeb2045cc0f788e29f63bc4040",-112.07319415,33.47167529)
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
    px,py=-dy,dx; w=width/2
    n=max(1,round(length/1.7)) if mat=='wall' else 1
    for i in range(n):
        ax,ay=cx+dx*length*i/n,cy+dy*length*i/n
        ex,ey=cx+dx*length*(i+1)/n,cy+dy*length*(i+1)/n
        pts=[(ax-px*w,ay-py*w),(ex-px*w,ey-py*w),(ex+px*w,ey+py*w),(ax+px*w,ay+py*w)]
        prismp(s,pts,h0,h1,mat,cap='trim' if mat=='wall' else None)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(0,0)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-5,5,-8,8,0,43.5); flat(s,-5,5,-8,8,43.5,0.6)
    wing(s,-4,6,-0.62,0.78,19,9,42); wing(s,-4,-6,-0.62,-0.78,19,9,42)
    wing(s,4,6,0.62,0.78,19,9,42); wing(s,4,-6,0.62,-0.78,19,9,42)
    s.cyl(-8,0,4.2,0,3.8,mat='wall')
    # Stage 2: openings/features on modelled wall planes
    for f in range(1,14):
     h0=1.0+f*3.0
     for (cx,cy,dx,dy) in ((-4,6,-0.62,0.78),(-4,-6,-0.62,-0.78),(4,6,0.62,0.78),(4,-6,0.62,-0.78)):
      ex,ey=cx+dx*19,cy+dy*19; px,py=-dy,dx
      seg=((ex-px*4.5,ey-py*4.5),(ex+px*4.5,ey+py*4.5))
      for t in (0.25,0.5,0.75): s.win(seg,t,1.5,h0,h0+1.7)
      mx,my=cx+dx*11,cy+dy*11
      seg2=((mx-px*4.6-dx*5,my-py*4.6-dy*5),(mx-px*4.6+dx*5,my-py*4.6+dy*5))
      s.win(seg2,0.5,2.2,h0,h0+1.7)
    wa(s,-11.8,0,'y',2.4,0.2,3.2,'door')
    # Stage 3: materials/refinement (candidate judged)
    for f in range(1,14):
     h=f*3.0
     for (cx,cy,dx,dy) in ((-4,6,-0.62,0.78),(-4,-6,-0.62,-0.78),(4,6,0.62,0.78),(4,-6,0.62,-0.78)):
      wing(s,cx+dx*8,cy+dy*8,dx,dy,12,10.2,h,h+0.28,mat='trim')
    s.box(-12.5,-5,-5,5,3.8,4.15,mat='trim')
    s.band(-5,5,-8,8,42.6,43.5,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 42.0m/total 44.1m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
