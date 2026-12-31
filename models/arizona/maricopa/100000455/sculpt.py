#!/usr/bin/env python3
"""Executive Towers (100000455), 207 W. Clarendon, Phoenix.
Evidence: 1963 22-story Modernist/Miesian residential tower, narrow rectangular form, cantilevered balconies projecting from four elevations each story (south deeper), structural piers/solid vertical panels, glass balcony doors, north primary facade with porte-cochere, reflecting pool, podium, circular mosaic-tile projection, south recessed open staircase/fire escape, concrete/ceramic/glass. Text+figures read.
MATCH: score90 point-in area1214m2 bbox58.6x22.6 tower+podium; Overture height35.5 rejected vs documented 22 stories (~66m). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100000455"; NAME='Executive Towers'; GERS="89f86b97-953d-4550-91b0-b8c12a05337c"
ANG=0; EAVE=66.0; TOTAL=66.8
WALL=[0.84, 0.82, 0.78, 1]; ROOF=[0.74, 0.72, 0.68, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.07691846,33.49113978)
FOOTPRINTS=[{'gersId': '89f86b97-953d-4550-91b0-b8c12a05337c', 'version': 2, 'outline': [[-112.0766264, 33.4910857], [-112.0766249, 33.4912173], [-112.0766905, 33.4912178], [-112.0766903, 33.4912362], [-112.0768598, 33.4912375], [-112.07686, 33.4912227], [-112.0769142, 33.4912232], [-112.076979, 33.4912237], [-112.0770327, 33.4912241], [-112.0770326, 33.4912387], [-112.0772035, 33.49124], [-112.0772037, 33.4912257], [-112.0772541, 33.4912262], [-112.0772561, 33.4910531], [-112.0772038, 33.4910527], [-112.077204, 33.4910388], [-112.0770317, 33.4910374], [-112.0770315, 33.4910508], [-112.0768614, 33.4910494], [-112.0768615, 33.4910372], [-112.0766841, 33.4910358], [-112.076684, 33.4910478], [-112.0766268, 33.4910473], [-112.0766264, 33.4910857]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000018000000a7806a72e7045cc042846ee5dbbe4040cbe31f6ce7045cc05e5d5f35e0be40407d5a457fe8045cc0461b9139e0be4040e89a6e7ee8045cc040ceead3e0be404022d85d45eb045cc0ce88d2dee0be4040b7973446eb045cc0c3c6ab62e0be404046668929ec045cc0ab84dd66e0be4040a4de5339ed045cc093420f6be0be40403fce8f1aee045cc0e6406a6ee0be4040746e241aee045cc0c883e3e8e0be4040c0e8f2e6f0045cc0573ecbf3e0be404055a8c9e7f0045cc0343ad67be0be4040d83e2ebbf1045cc01cf80780e0be4040a8ba91c3f1045cc0ba8cf6d3dabe4040200835e8f0045cc0668e9bd0dabe4040b4c70be9f0045cc09688015cdabe404057105e16ee045cc0730e4350dabe4040c2508715ee045cc05a56abc0dabe4040c9d4134ceb045cc037dcecb4dabe404094347f4ceb045cc0498f954edabe4040e2676d64e8045cc02515d742dabe404018080264e8045cc0e9e280a7dabe4040d1ff1774e7045cc001254fa3dabe4040a7806a72e7045cc042846ee5dbbe4040",-112.07691846,33.49113978)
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
    pw(s,-28,25,-9,9,0,66.0); flat(s,-28,25,-9,9,66.0,0.8)
    pw(s,-31,28,-11,11,0,3.6)
    # Stage 2: openings/features on modelled wall planes
    for f in range(22):
     h=4.2+f*2.85
     for x in range(-24,25,8):
      wa(s,x,9,'x',3.4,h,h+2.0); wa(s,x,-9,'x',3.4,h,h+2.0)
     wa(s,-28,0,'y',3.4,h,h+2.0); wa(s,25,0,'y',3.4,h,h+2.0)
    wa(s,0,11,'x',3.0,0.2,3.2,'door')
    # Stage 3: materials/refinement (candidate judged)
    for f in range(22):
     h=3.9+f*2.85
     s.box(-28,25,9,10.3,h,h+0.24,mat='trim'); s.box(-28,25,-10.6,-9,h,h+0.24,mat='trim')
     s.box(-29.3,-28,-9,9,h,h+0.24,mat='trim'); s.box(25,26.3,-9,9,h,h+0.24,mat='trim')
    for x in range(-28,26,8):
     s.box(x-0.35,x+0.35,8.9,9.35,3.6,66,mat='trim'); s.box(x-0.35,x+0.35,-9.35,-8.9,3.6,66,mat='trim')
    s.box(-7,7,11,16,3.4,3.75,mat='trim')
    for x in (-6,6): col(s,x,15.4,0,3.4,0.22)
    s.cyl(14,11,3.2,0,3.6,mat='wall'); s.cyl(14,11,3.35,2.6,3.1,mat='trim')
    s.box(-2,2,-9.7,-9.1,3.6,66,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 66.0m/total 66.8m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
