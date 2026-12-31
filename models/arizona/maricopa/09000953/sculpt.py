#!/usr/bin/env python3
"""Hubbard, L. Ron, House (09000953), 5501 N. 44th St., Phoenix.
Evidence: 1950 Transitional Ranch one-story L-plan, painted concrete-brick walls, low-pitched side-gable asphalt shingle roof with wide overhangs/exposed rafters, west-facing front porch as roof extension on wood columns, picture window to street, steel casements, off-centre wood front door, secondary south-wing door, utility ell NE extended 1969. Photos in text viewed (low ranch, chimney, picture window, carport).
MATCH: nearest score29.0 dist11.0m area111.7m2 L footprint; assumptive <=25m identity_held. Larger 263m2 north candidate rejected as merged guest/pool-side mass. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000953"; NAME='Hubbard, L. Ron, House'; GERS="9cbfbc37-0109-4c8e-b940-a76876fcb616"
ANG=0; EAVE=2.9; TOTAL=5.2
WALL=[0.8, 0.74, 0.66, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-111.98603183,33.51694759)
FOOTPRINTS=[{'gersId': '9cbfbc37-0109-4c8e-b940-a76876fcb616', 'version': 2, 'outline': [[-111.9860528, 33.516945], [-111.9860542, 33.516909], [-111.9859441, 33.5169061], [-111.9859409, 33.5169891], [-111.9860881, 33.5169929], [-111.9860899, 33.516946], [-111.9860528, 33.516945]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000004508347d1bff5bc0556af6402bc24040574513831bff5bc00801f9122ac24040c94b48b519ff5bc02c4da5fa29c240407c52dca719ff5bc0ba71e6b22cc24040631e43111cff5bc0d1e1c6d22cc240409edacf181cff5bc025e659492bc240404508347d1bff5bc0556af6402bc24040",-111.98603183,33.51694759)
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
    s.B.c=T(1,0)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-5,8,0,5,0,2.9); gable(s,-5,8,0,5,2.9,4.6,axis='u',over=0.7)  # stage-5: wide overhangs
    pw(s,-2,8,-5,0,0,2.9); gable(s,-2,8,-5,0,2.9,4.6,axis='u',over=0.7)
    # Stage 2: openings/features on modelled wall planes
    wa(s,-5,3.4,'y',2.2,0.9,2.5); wa(s,-5,1.2,'y',1.05,0.15,2.4,'door')
    for x in (-2,1,4,6.5): wa(s,x,5,'x',1.5,1.0,2.4)
    for x in (0,3,6): wa(s,x,-5,'x',1.5,1.0,2.4)
    wa(s,8,2.5,'y',1.2,1.0,2.4); wa(s,8,-2.5,'y',1.2,1.0,2.4)
    wa(s,-2,-2.5,'y',1.0,0.15,2.4,'door')
    # Stage 3: materials/refinement (candidate judged)
    s.box(-7.2,-5,-0.2,5.2,0,0.2,mat='trim'); s.roof_shed_u(-7.2,-5,-0.2,5.2,2.55,2.95)
    for y in (0.2,2.5,4.8): col(s,-6.9,y,0.2,2.55,0.09)
    s.chimney(2,2.5,3.6,5.2,0.7)
    # stage-5: exposed rafter tails under wide eaves, north and south
    for x in range(-4,9,1):
        s.box(x-0.07,x+0.07,4.9,5.65,2.62,2.82,mat='trim')
        if x>=-1: s.box(x-0.07,x+0.07,-5.65,-4.9,2.62,2.82,mat='trim')
    # stage-5: documented open carport, freestanding shed off southeast side --
    # posts + shed roof only, no walls
    s.roof_shed_u(8.3,13.3,-4.8,-0.2,2.95,2.5)
    s.box(8.3,13.3,-4.95,-4.65,2.35,2.6,mat='trim'); s.box(8.3,13.3,-0.35,-0.05,2.35,2.6,mat='trim')
    s.box(13.0,13.3,-4.8,-0.2,2.2,2.45,mat='trim')
    for (x,y) in ((8.6,-4.5),(8.6,-0.5),(13.0,-4.5),(13.0,-0.5),(10.8,-4.5),(10.8,-0.5)):
        col(s,x,y,0,2.5,0.09)
    s.band(-5,8,0,5,0,0.35,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 2.9m/total 5.2m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
