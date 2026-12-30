#!/usr/bin/env python3
"""MANUAL bespoke: Buck, Fred, House (91000729), Stevensville, ca.1886/1889.
Read S7 + Photos p.1 (caption p.2 illegible OCR).
Evidence: 1.5-story gable-roofed Gothic Revival portion (built first) +
2-story hipped-roof Italianate portion; small porch between blocks, access
to both, Gothic door closed; 6-panel single-light front door w/ spoon
carving; stone foundation (not visible); brick chimneys at centre of each
section; asphalt shingles; clapboard except south weatherboard; water table,
frieze, cornerboards; lug sills + entablatures; 2/2 double-hung singly/in
pairs; square bay w/ 4 double-hung units on Gothic facade; paired cut-out
brackets beneath bay roof and Italianate eave; wooden finial at gable apex;
1-story rear frame addition (kitchen); contributing shed NE (not modeled -
separate building, outside footprint).
Photo p.1 front: Italianate left (2 tall upper windows dark trim, brackets,
porch across front w/ triple window + door at junction), Gothic right
(steep front gable, tall upper window, square bay w/ hood roof + brackets,
finial). Dark window trim/entablatures on white siding.
Footprint rotated -7.8deg: local u east, v north. uv extent u[-7.85,6.84]
v[-4.96,5.95]; main rectangle v[-4.96,3.23], rear addition u[-1.41,6.84]
v[3.23,5.95]. Front south v=-4.96 = porch front (Italianate wall v=-3.15)
and bay front (Gothic wall v=-4.25). Italianate u[-7.85,-0.6], Gothic
u[-0.6,6.84]. Heights by photo proportion: Italianate eave 6.0 hip 7.55,
Gothic eave 4.65 peak 8.0, finial/chimneys to 8.35. Overture height 4.51m
(~Gothic eave only) overridden - flagged.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'48906af7-2806-4faf-adc3-8aadc5ed3e79','version':2,
  'outline':[[-114.0950319,46.5104929],[-114.0950369,46.5104683],[-114.0951198,46.5104762],[-114.0951346,46.510403],[-114.0949451,46.5103849],[-114.0949254,46.5104827],[-114.0950319,46.5104929]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000729", "48906af7-2806-4faf-adc3-8aadc5ed3e79"
TH=math.radians(-7.8); EU=(math.cos(TH),math.sin(TH)); EV=(-math.sin(TH),math.cos(TH))
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def SEG(u0,v0,u1,v1): return (T(u0,v0),T(u1,v1))
YAW=math.atan2(-EU[1],EU[0])
def box_uv(B,mat,u0,u1,v0,v1,h0,h1):
    c=T((u0+u1)/2,(v0+v1)/2)
    B.g.box(mat,[c[0],(h0+h1)/2,-c[1]],[u1-u0,h1-h0,v1-v0],yaw=YAW)

def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    # --- Italianate block u[-7.85,-0.6] v[-3.15,3.23], eave 6.0
    it=[SEG(-7.85,-3.15,-0.6,-3.15),SEG(-7.85,3.23,-7.85,-3.15),SEG(-0.6,3.23,-7.85,3.23)]
    for a,bb in it:
        B.wall(a,bb,6.0,"wall"); B.strip(a,bb,0,0.5,"trim",0.06)
        B.strip(a,bb,5.55,5.95,"trim",0.09)      # frieze
    # hip roof over Italianate (manual quads in uv, ridge along u)
    eave,top,ov=6.0,7.55,0.42; u0,u1,v0,v1=-7.85-ov,-0.6+ov,-3.15-ov,3.23+ov
    rv=(v0+v1)/2; ru0,ru1=u0+2.6,u1-2.6
    def Q(p,q,r,s): g.quad("roof",P(T(*p),p[2] if len(p)>2 else eave),P(T(*q),q[2] if len(q)>2 else eave),
                            P(T(*r),r[2] if len(r)>2 else top),P(T(*s),s[2] if len(s)>2 else top),u=4,v=2)
    Q((u0,v0),(u1,v0),(ru1,rv),(ru0,rv)); Q((u1,v1),(u0,v1),(ru0,rv),(ru1,rv))
    g.triangle("roof",P(T(u1,v0),eave),P(T(u1,v1),eave),P(T(ru1,rv),top))
    g.triangle("roof",P(T(u0,v1),eave),P(T(u0,v0),eave),P(T(ru0,rv),top))
    # paired eave brackets front+west
    for seg,coords in [(it[0],[-7.2,-5.9,-4.6,-3.3,-2.0,-0.9]),(it[1],[2.6,1.3,0.0,-1.3,-2.6])]:
        a,bb=seg; L=math.hypot(bb[0]-a[0],bb[1]-a[1])
        for at in coords:
            d=abs(at-(-7.85)) if seg is it[0] else abs(at-3.23)
            for off in (-0.14,0.14):
                B.rect(a,bb,(d+off)/L,0.14,5.02,5.62,mat="roof",trim=False,mullions=0)
    # --- Gothic block u[-0.6,6.84] v[-4.25,3.23], eave 4.65, gable front (ridge along v)
    go=[SEG(-0.6,-4.25,6.84,-4.25),SEG(6.84,-4.25,6.84,3.23),SEG(6.84,3.23,-0.6,3.23)]
    for a,bb in go:
        B.wall(a,bb,4.65,"wall"); B.strip(a,bb,0,0.5,"trim",0.06)
    # gable triangles front/back + roof slopes
    cu=3.12
    for v in (-4.25,3.23):
        g.triangle("wall",P(T(-0.6,v),4.65),P(T(6.84,v),4.65),P(T(cu,v),8.0))
    ov=0.4
    Q2=lambda p,q,r,s: g.quad("roof",P(T(p[0],p[1]),p[2]),P(T(q[0],q[1]),q[2]),P(T(r[0],r[1]),r[2]),P(T(s[0],s[1]),s[2]),u=4,v=2)
    Q2((-0.6-ov,-4.25-ov,4.65),(-0.6-ov,3.23+ov,4.65),(cu,3.23+ov,8.0),(cu,-4.25-ov,8.0))
    Q2((6.84+ov,3.23+ov,4.65),(6.84+ov,-4.25-ov,4.65),(cu,-4.25-ov,8.0),(cu,3.23+ov,8.0))
    # finial at front gable apex
    c=T(cu,-4.35); g.cylinder("roof",[c[0],7.95,-c[1]],0.07,0.55,segments=8)
    g.sphere("roof",[c[0],8.28,-c[1]],0.13)
    # --- rear 1-story addition u[-1.41,6.84] v[3.23,5.95]
    ra=[SEG(-1.41,5.95,6.84,5.95),SEG(6.84,5.95,6.84,3.23),SEG(-1.41,3.23,-1.41,5.95)]
    for a,bb in ra: B.wall(a,bb,3.1,"wall")
    Q2((-1.6,3.1,3.55),(7.0,3.1,3.55),(7.0,6.1,3.05),(-1.6,6.1,3.05))  # shed roof
    def W(u0,v0,u1,v1,at,w,h0,h1,dark=True,**kw):
        a,bb=SEG(u0,v0,u1,v1); L=math.hypot(u1-u0,v1-v0)
        d=abs(at-u0) if abs(u1-u0)>abs(v1-v0) else abs(at-v0); t=d/L
        if dark:  # dark entablature surround (photo)
            B.poly(a,bb,t,w+0.34,[(-.5,h0-0.08),(.5,h0-0.08),(.5,h1+0.22),(-.5,h1+0.22)],"roof",0.055)
        B.rect(a,bb,t,w,h0,h1,trim=not dark,**kw)
    # Italianate front upper 2 tall; ground triple + door at junction
    for u in (-5.9,-3.4): W(-7.85,-3.15,-0.6,-3.15,u,1.15,3.6,5.35,mullions=1)
    W(-7.85,-3.15,-0.6,-3.15,-4.9,2.2,1.05,2.85,mullions=2)
    a,bb=SEG(-7.85,-3.15,-0.6,-3.15)
    B.door(a,bb,(-1.55+7.85)/7.25,w=1.05,h0=0.55,h1=2.8,transom=False)
    # Italianate west + north windows
    for v in (1.6,-1.2):
        W(-7.85,3.23,-7.85,-3.15,v,1.05,3.6,5.3,mullions=0)
        W(-7.85,3.23,-7.85,-3.15,v,1.05,1.05,2.8,mullions=0)
    for u in (-6.2,-3.6):
        W(-0.6,3.23,-7.85,3.23,u,1.05,3.6,5.3,mullions=0)
        W(-0.6,3.23,-7.85,3.23,u,1.05,1.05,2.8,mullions=0)
    # Gothic front upper tall window; ground window west of bay
    W(-0.6,-4.25,6.84,-4.25,cu,1.2,5.15,7.05,mullions=1)
    W(-0.6,-4.25,6.84,-4.25,0.35,1.0,1.05,2.85,mullions=0)
    # Gothic east side windows
    for v in (1.8,-1.6):
        W(6.84,-4.25,6.84,3.23,v,1.05,1.05,2.85,mullions=0)
    W(6.84,-4.25,6.84,3.23,0.1,1.0,3.3,4.45,mullions=0)
    # rear addition windows/door
    for u in (0.5,3.2,5.6): W(-1.41,5.95,6.84,5.95,u,0.95,1.05,2.5,mullions=0)
    # --- square bay on Gothic front u[1.55,4.7] v[-4.96,-4.25], hood roof+brackets
    box_uv(B,"wall",1.55,4.7,-4.96,-4.2,0.35,3.3)
    box_uv(B,"trim",1.5,4.75,-5.0,-4.2,0,0.35)
    # bay hood: shallow hip slab
    Q2((1.3,-5.22,3.3),(4.95,-5.22,3.3),(4.5,-4.12,3.88),(1.75,-4.12,3.88))
    for u in (2.35,3.9): W(1.55,-4.96,4.7,-4.96,u,1.05,1.05,2.95,mullions=1)
    saved=B.c; B.c=T(cu,-4.6)
    W(1.55,-4.96,1.55,-4.25,-4.6,0.55,1.0,2.85,mullions=0)
    W(4.7,-4.25,4.7,-4.96,-4.6,0.55,1.0,2.85,mullions=0)
    B.c=saved
    for u in (1.75,2.35,3.9,4.5):  # paired brackets under bay roof
        a,bb=SEG(1.55,-4.96,4.7,-4.96)
        B.rect(a,bb,(u-1.55)/3.15,0.09,2.82,3.18,mat="roof",trim=False,mullions=0)
    # --- porch across Italianate front / between blocks: deck, posts, shed-hip roof
    box_uv(B,"trim",-7.9,-0.55,-4.96,-3.1,0,0.55)
    for u in (-7.65,-5.6,-3.55,-1.5,-0.75):
        c=T(u,-4.78); B.column(c[0],c[1],0.55,2.95,r=0.085)
    Q2((-8.15,-5.2,2.95),(-0.3,-5.2,2.95),(-0.45,-3.0,3.5),(-8.0,-3.0,3.5))
    box_uv(B,"trim",-8.1,-0.35,-5.22,-5.05,2.78,2.95)
    a,bb=SEG(-7.9,-4.96,-0.55,-4.96); B.steps(a,bb,(-1.55+7.9)/7.35,w=1.6,top=0.55,n=3)
    # chimneys centre of each section
    for u,v,h0,h1 in [(-4.2,0.0,6.6,8.2),(cu,0.6,7.2,8.35)]:
        c=T(u,v); g.box("roof",[c[0],(h0+h1)/2,-c[1]],[0.72,h1-h0,0.72],yaw=YAW)
        g.box("trim",[c[0],h1-0.06,-c[1]],[0.88,0.12,0.88],yaw=YAW)
    return B

if __name__=="__main__":
    B=build()
    write_model(REF,"Buck, Fred, House",GERS,B,[0.94,0.91,0.85,1],[0.34,0.32,0.30,1],
      [0.16,0.20,0.24,1],6.0,8.35,
      "Manual bespoke from S7 + Photos p.1 viewed. Two-block house: 2-story Italianate hip block "
      "eave 6.0m w/ paired brackets + front porch, 1.5-story Gothic front-gable eave 4.65m peak 8.0m "
      "w/ finial, square bay w/ hood+brackets, dark entablature window trim, clapboard, brick chimney "
      "each section, rear 1-story addition. Heights photo-proportioned; Overture 4.51m overridden "
      "(flagged). No generator, no photo textures.",texture="clapboard")
