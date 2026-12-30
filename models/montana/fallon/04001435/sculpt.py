#!/usr/bin/env python3
"""MANUAL bespoke: Baker Hotel (04001435), 4 South Main St, Baker, 1915.
Read Section 7 + Photos pp.1,3,5,7,9,11,13,15 (captions even; interiors
17,19,21 not modeled).
Evidence: two-story common-bond brown brick, slightly raised stone
foundation, string course at bottom, basically rectangular but built at a
slightly convex angle wider at front (west) than back (east); recessed
entrances + large panel glass w/ transoms street level, symmetrical 1/1
double-hung above/rear, glass-block basement windows; west front
polychromatic red/gold butt-brick band in X (diamond) pattern + corbelled
butt-brick bands at top, two historic entrances (hotel/cafe), vertical
HOTEL/CAFE blade sign at south corner; north elevation 24 windows (12 upper
1/1, ground 4 fixed west + 8 like upper), exterior basement entrance w/
concrete steps; east rear 4 upper 1/1 + fire-escape door, rear doorway;
south fenestration similar, one-story kitchen addition extends south on
first floor, historic painted signage upper, stepped parapet toward front,
diamond band toward rear. Photos: front 4 upper windows, ground window/
recessed door+steps/window/recessed door in white surround, small white
shed at south front; north diamond band full length; south metal kitchen
addition + white shed east, 2 chimneys; east boarded windows.
Footprint trapezoid 24.3 long, front 14.6 / rear 12.0 wide fits convex
plan well. Kitchen addition + sheds extend south/west beyond footprint
(south edge is straight in Overture) - flagged. Height: parapet 8.35 by
photo proportion vs 14.6m front; ML height 3.57m is plainly wrong for
2 stories and is rejected, flagged.
Local: u east (plan -4deg), v north (86deg). Front u=-12, rear u=+12."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'49f3a4df-77fc-4ba1-9727-e65ea9d706a3','version':2,
  'outline':[[-104.2749038,46.3687981],[-104.275218,46.3688257],[-104.2752149,46.3686939],[-104.2749068,46.3686896],[-104.2749038,46.3687981]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder
ROOT = _REPO
REF, GERS = "04001435", "49f3a4df-77fc-4ba1-9727-e65ea9d706a3"
EAVE, TOP = 8.0, 8.35
A = math.radians(-4); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])
# trapezoid corners: front wider than rear
NW, SW, SE, NE = (-12,7.3), (-12,-7.3), (12,-6.0), (12,6.0)

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def seg(p,q): return T(*p), T(*q)
    def box(u0,u1,v0,v1,h0,h1,mat="wall"):
        c=T((u0+u1)/2,(v0+v1)/2)
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[abs(u1-u0),h1-h0,abs(v1-v0)],yaw=YAW)
    ref = T(0,0)
    faces = {"west":(SW,NW),"north":(NW,NE),"east":(NE,SE),"south":(SE,SW)}
    for name,(p,q) in faces.items():
        a,b = seg(p,q)
        B.wall(a,b,0.55,"trim",0,0.03,ref)              # raised stone foundation
        B.wall(a,b,TOP,"wall",0.55,0,ref)
        B.strip(a,b,0.55,0.78,"trim",0.10,ref)          # string course
        B.strip(a,b,7.95,TOP,"wall",0.16,ref)           # corbelled butt-brick top band
        B.strip(a,b,TOP-0.06,TOP+0.08,"trim",0.08,ref)  # cap
        # polychromatic diamond (X) band 7.15-7.95: alternating accent/trim diamonds
        B.strip(a,b,7.12,7.95,"wall",0.07,ref)
        L = math.hypot(q[0]-p[0],q[1]-p[1]); n = max(3,int(L/1.05))
        for i in range(n):
            t=(i+0.5)/n; mat = "trim" if i%2==0 else "accent"
            B.poly_on_face(a,b,t,0.78,[(0,7.88),(0.5,7.53),(0,7.18),(-0.5,7.53)],mat,0.12,ref)
            B.poly_on_face(a,b,t,0.34,[(0,7.70),(0.5,7.53),(0,7.36),(-0.5,7.53)],
                           "accent" if i%2==0 else "trim",0.14,ref)
    B.roof_slab([T(*SW),T(*SE),T(*NE),T(*NW)],TOP-0.3)
    # stepped parapet toward front on south (raised west section, photo p.15)
    a,b = seg((-12,-7.3),(-4,-6.87))
    B.strip(a,b,TOP,TOP+0.45,"wall",0.05,ref)
    B.strip(a,b,TOP+0.38,TOP+0.52,"trim",0.10,ref)
    # ---- WEST front: 4 upper, panel glass + 2 recessed entrances
    w = seg(SW,NW)
    def tw(v): return (v+7.3)/14.6
    for v in (-5.2,-1.75,1.75,5.2):
        B.window(w[0],w[1],tw(v),1.25,4.85,6.85,ref=ref)
    for v in (-5.3,0.6):                                 # large panel glass + transom
        B.window(w[0],w[1],tw(v),2.3,1.05,3.55,ref=ref,mullions=1)
        B.rect(w[0],w[1],tw(v),2.3,3.62,4.02,"accent",0.09,ref)
    for v,white in [(-2.6,False),(4.3,True)]:            # recessed entrances
        B.rect(w[0],w[1],tw(v),1.9,0.55,4.05,"accent",0.05,ref)   # recess shadow
        if white: B.rect(w[0],w[1],tw(v),1.55,0.55,3.75,"trim",0.08,ref)
        B.door(w[0],w[1],tw(v),w=1.15,h0=0.72,h1=3.15,ref=ref,transom_h=0.45)
        for i in range(3):                               # concrete steps
            box(-12.95+i*0.3,-12.65+i*0.3,v-0.95,v+0.95,0,0.2+i*0.18,"trim")
    for v in (-5.3,-0.6,2.2,6.1):                       # glass-block basement windows
        B.rect(w[0],w[1],tw(v),0.95,0.12,0.48,"trim",0.09,ref)
    # vertical blade sign at south corner (no lettering modeled)
    box(-12.85,-12.55,-6.55,-6.25,3.4,7.6,"accent")
    box(-12.9,-12.5,-6.6,-6.2,7.55,7.72,"trim")
    # small white shed/entry enclosure south front (photo pp.1,3)
    box(-12.95,-12.05,-7.35,-6.15,0,2.35,"trim"); box(-13.05,-11.95,-7.45,-6.05,2.3,2.46,"roof")
    a,b=seg((-12.95,-7.35),(-12.95,-6.15)); B.door(a,b,0.5,w=0.85,h0=0.12,h1=2.05,ref=T(-16,-6.7))
    # ---- NORTH: 12 upper, 12 ground (4 fixed west), basement entrance
    nface = seg(NW,NE)
    def tn(u): return (u+12)/24.0
    for i in range(12):
        u=-10.6+i*1.93
        B.window(nface[0],nface[1],tn(u),1.02,4.85,6.85,ref=ref)
        if i<4:
            B.window(nface[0],nface[1],tn(u),1.25,1.15,3.55,ref=ref,mullions=1)  # fixed sash
        else:
            B.window(nface[0],nface[1],tn(u),1.02,1.25,3.45,ref=ref)
    # exterior basement entrance mid-north with steps down (modeled as door+steps out)
    B.door(nface[0],nface[1],tn(3.2),w=1.0,h0=0.1,h1=2.3,ref=ref)
    for i in range(3):
        box(2.45,3.95,7.15-i*0.05,7.75-i*0.05,0,0.18+i*0.16,"trim")
    # ---- SOUTH: similar fenestration, painted sign panel, kitchen addition
    sface = seg(SE,SW)
    def ts(u): return (12-u)/24.0
    for i in range(10):
        u=-9.8+i*2.15
        B.window(sface[0],sface[1],ts(u),1.02,4.85,6.85,ref=ref)
        if u>0.5:                                        # ground windows east of addition
            B.window(sface[0],sface[1],ts(u),1.02,1.25,3.45,ref=ref)
    B.rect(sface[0],sface[1],ts(-8.6),3.4,5.9,7.0,"trim",0.06,ref)  # painted sign panel upper west
    B.door(sface[0],sface[1],ts(10.6),w=1.0,h0=0.3,h1=2.6,ref=ref)
    # one-story kitchen addition extending south, west half (metal-clad, photo p.7)
    box(-10.5,-0.5,-10.3,-6.75,0,3.15,"trim")
    e=[T(-10.7,-10.55),T(-0.3,-10.55),T(-0.3,-6.6),T(-10.7,-6.6)]
    g.quad("roof",P(e[0],3.12),P(e[1],3.12),P(e[2],3.62),P(e[3],3.62),u=5,v=2)
    a,b=seg((-10.5,-10.3),(-0.5,-10.3))
    for t in (0.18,0.42,0.66):
        B.window(a,b,t,1.35,1.15,2.65,ref=T(-5.5,-13),mullions=1)
    B.door(a,b,0.88,w=0.95,h0=0.15,h1=2.45,ref=T(-5.5,-13))
    for i in range(16):                                  # vertical metal siding ribs
        u=-10.3+i*0.63; box(u,u+0.06,-10.36,-10.3,0,3.12,"wall")
    # white shed east south (photo p.9)
    box(5.2,8.6,-8.7,-6.35,0,2.55,"trim"); box(5.05,8.75,-8.85,-6.2,2.5,2.68,"roof")
    a,b=seg((5.2,-8.7),(8.6,-8.7)); B.window(a,b,0.5,0.9,1.35,2.15,ref=T(6.9,-11))
    # ---- EAST rear: upper windows + fire-escape door, rear doorway
    eface = seg(NE,SE)
    def te(v): return (6.0-v)/12.0
    for v in (-4.2,-1.4,1.4,4.2):
        B.window(eface[0],eface[1],te(v),1.05,4.85,6.85,ref=ref)
    B.door(eface[0],eface[1],te(0.0),w=0.95,h0=4.15,h1=6.45,ref=ref)   # fire-escape door
    box(12.0,12.85,-0.75,0.75,4.02,4.16,"accent")                      # fire-escape landing
    for i in range(7):
        box(12.78,12.84,-0.72+i*0.24,-0.66+i*0.24,4.16,5.05,"accent")
    B.door(eface[0],eface[1],te(-2.6),w=1.05,h0=0.3,h1=2.65,ref=ref)
    for v in (2.6,4.6):
        B.window(eface[0],eface[1],te(v),1.05,1.25,3.35,ref=ref)
    # chimneys (photo p.7)
    for u,v in [(-6.5,1.5),(7.5,-1.0)]:
        box(u-0.42,u+0.42,v-0.42,v+0.42,7.9,9.45,"wall")
        box(u-0.55,u+0.55,v-0.55,v+0.55,9.32,9.5,"trim")
    return B

def main():
    B=build(); bm.facade_texture=plain_texture("brick"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Baker Hotel","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.42,0.29,0.24,1],"roofColor":[0.32,0.30,0.28,1],"accentColor":[0.16,0.20,0.25,1],
      "eaveHeightM":EAVE,"totalHeightM":TOP,
      "heightNote":"Manual bespoke S7+Photos pp.1,3,5,7,9,11,13,15 viewed. Brown brick trapezoid wider front, diamond X butt-brick band all elevations, recessed entrances, 12-bay north, kitchen addition south, blade sign. Parapet8.35 photo proportion; ML3.57 rejected. Footprint trapezoid fits; kitchen/sheds extend beyond south/west edges. No generator/photo textures/sign text."}
    print(bm.write_gltf(model,B.g,b""))
if __name__=="__main__": main()
