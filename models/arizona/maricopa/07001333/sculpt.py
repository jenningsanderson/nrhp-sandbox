#!/usr/bin/env python3
"""Frankenberg House (07001333), 2222 S Price Rd., Tempe.
Evidence: 1915 one-story buff-brick bungalow, T-shaped plan, cross-hipped red clay tile roof, three hipped dormers (facade + side wings) with lapped siding/latticed vents, full-length enclosed front porch with brick pillars, double-hung wood windows, stepped-shoulder chimney on north elevation, concrete foundation. Photos PDF viewed (enclosed porch, tile hip, central dormer).
MATCH: REJECT point-in candidate 541.9m2 church complex west/rear; chosen candidate1 score35.4 dist4.6m area156.4m2 east toward Price Rd fits bungalow size/frontage. identity_held reassignment; footprint L (south rear wing merged/absent) vs documented T. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07001333"; NAME='Frankenberg House'; GERS="e49dd04f-9d60-4ec4-9118-365cc24fc0b1"
ANG=0; EAVE=3.4; TOTAL=5.8
WALL=[0.76, 0.62, 0.45, 1]; ROOF=[0.55, 0.28, 0.2, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-111.89273894,33.40366371)
FOOTPRINTS=[{'gersId': 'e49dd04f-9d60-4ec4-9118-365cc24fc0b1', 'version': 4, 'outline': [[-111.8927013, 33.4036057], [-111.8926585, 33.4036045], [-111.8926536, 33.4037311], [-111.8928787, 33.4037371], [-111.8928807, 33.4036834], [-111.8926985, 33.4036785], [-111.8927013, 33.4036057]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000003026a20422f95bc056fd005aa9b34040c5ff1d5121f95bc05c02f04fa9b3404007aa903c21f95bc06670ef75adb34040e1f2b3ec24f95bc0485744a8adb34040b26e17f524f95bc01378cce5abb340400cace3f821f95bc096ccb1bcabb340403026a20422f95bc056fd005aa9b34040",-111.89273894,33.40366371)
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
    pw(s,2,8,-7,8,0,3.4); hip(s,2,8,-7,8,3.4,5.6,2.2)
    pw(s,-13,2,2,8,0,3.4); hip(s,-13,2,2,8,3.4,5.4,2.4)
    pw(s,6,8.6,-5,6,0,3.0); s.roof_shed_u(5.8,8.9,-5.3,6.3,3.5,3.05)  # stage-5: enclosed porch roofed (tile shed)
    # stage-5: documented T plan -- wider south (sleeping-porch) wing + central rear stem
    pw(s,-10,2,-7.5,-0.5,0,3.4); hip(s,-10,2,-7.5,-0.5,3.4,5.4,2.4)
    pw(s,-13,-9,-0.5,2,0,3.2); hip(s,-13,-9,-0.5,2,3.2,4.8,1.2)
    # Stage 2: openings/features on modelled wall planes
    wa(s,8.6,0.5,'y',1.1,0.15,2.5,'door')
    for y in (-4,-2,3,5): wa(s,8.6,y,'y',1.1,1.0,2.6)
    for x in (-10,-6,-2,4): wa(s,x,8,'x',1.0,1.0,2.6)
    for x in (-10,-6,-2): wa(s,x,2,'x',1.0,1.0,2.6)
    wa(s,5,-7,'x',1.0,1.0,2.6); wa(s,-13,5,'y',1.0,1.0,2.6)
    for x in (-8,-5,-2): wa(s,x,-7.5,'x',1.0,1.0,2.6)
    wa(s,-10,-4,'y',1.0,1.0,2.6); wa(s,-13,0.75,'y',1.0,0.15,2.5,'door')
    # stage-5: facade dormer seated into main hip + porch shed roof, not floating;
    # side dormers centred above each side wing as documented
    dorm(s,8.2,0.5,'E',3.3); dorm(s,-5,8,'N',3.5); dorm(s,-4,-7.5,'S',3.5)
    # Stage 3: materials/refinement (candidate judged)
    for y in (-5,-2.5,3.5,6): s.box(8.35,8.85,y-0.28,y+0.28,0,3.0,mat='wall')
    s.chimney(-2,8.3,2.5,5.8,0.8); s.chimney(-11,0.75,3.8,6.0,0.6)  # documented second rear chimney
    s.band(2,8,-7,8,0,0.45,mat='trim',off=0.05)
    s.steps(((8.6,-1),(8.6,2)),0.5,w=1.8,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.4m/total 5.8m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
