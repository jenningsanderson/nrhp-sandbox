#!/usr/bin/env python3
"""MANUAL bespoke: Brice Apartments (94000875), 1935-36, Kalispell.
Read S7 + Photos pp.1,3,5,7,9,11 (captions even pp., OCR illegible).
Evidence: 2-story orange/red brick, starved classicism, 1/1 wood double-hung
w/ brick sills, concrete basement, flat roof metal coping, 2-course header
string below 1st-floor sills, soldier row above basement, corbelled brick
rows on front (east) elevation, slightly projecting central entrance, double
French glass doors w/ multi-paned transom, awning obscuring entrance, two
recessed openings on north+south sides (light courts), 2-story masonite-sided
rear (west) addition.
Photos: p.9 east front ground 3+door+3, upper 2+small horizontal stair
window+3, arched awning w/ address; p.11 south side: west block 3x2,
recessed centre paired/single/paired, east block 2x2, tall chimney at east
return of recess; p.5 SE corner; pp.3,7 west rear light-sided addition
protruding between brick wings, door w/ small canopy.
Footprint rotated 13.3deg: local u east along building, v north. In uv:
main u[-13.15,14.92] v[-7.8,7.85], N recess u[-5.6,4.95] v=6.15, S recess
u[-5.31,5.75] v=-6.1, rear addition u[-16.24,-13.15] v[-4.15,2.85].
Height Overture 6.42m parapet kept; chimney 7.7m per p.11.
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
 {'gersId':'4f31b1eb-0c63-413a-a2d6-348a32ddbf26','version':3,
  'outline':[[-114.3100489,48.1966604],[-114.3100959,48.1967948],[-114.3102269,48.1967745],[-114.3102218,48.1967598],[-114.3103603,48.1967383],[-114.3103653,48.1967527],[-114.3104645,48.1967373],[-114.3104491,48.1966932],[-114.3104893,48.1966869],[-114.3104678,48.1966253],[-114.310438,48.1966299],[-114.310427,48.1965982],[-114.3103133,48.1966159],[-114.3103186,48.1966312],[-114.3101733,48.1966537],[-114.3101691,48.1966417],[-114.3100489,48.1966604]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000875", "4f31b1eb-0c63-413a-a2d6-348a32ddbf26"
PAR = 6.42
TH = math.radians(13.3); EU=(math.cos(TH),math.sin(TH)); EV=(-math.sin(TH),math.cos(TH))
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def SEG(u0,v0,u1,v1): return (T(u0,v0),T(u1,v1))

def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    # perimeter in uv (from footprint ring, simplified to exact uv values)
    ring=[(14.92,-7.5),(14.92,7.75),(4.95,7.8),(4.95,6.15),(-5.6,6.15),(-5.6,7.82),
          (-13.15,7.85),(-13.15,2.85),(-16.24,2.85),(-16.24,-4.15),(-13.15,-4.15),
          (-13.15,-7.76),(-13.98,-7.76),(-13.98,-7.8),(-5.31,-7.8),(-5.31,-6.1),
          (5.75,-6.1),(5.75,-7.5)]
    # note (-13.98) jog is footprint noise at SW corner; keep wall run simple:
    ring=[(14.92,-7.5),(14.92,7.75),(4.95,7.8),(4.95,6.15),(-5.6,6.15),(-5.6,7.82),
          (-13.15,7.85),(-13.15,2.85),(-16.24,2.85),(-16.24,-4.15),(-13.15,-4.15),
          (-13.15,-7.8),(-5.31,-7.8),(-5.31,-6.1),(5.75,-6.1),(5.75,-7.5)]
    segs=[]
    for i in range(len(ring)):
        a,bb=SEG(*ring[i],*ring[(i+1)%len(ring)]); segs.append((a,bb,ring[i],ring[(i+1)%len(ring)]))
        # rear addition faces (u<-13.1) in light trim = masonite siding
        mat="trim" if (ring[i][0]<-13.1 and ring[(i+1)%len(ring)][0]<-13.05) else "wall"
        B.wall(a,bb,PAR,mat)
        B.strip(a,bb,PAR-0.16,PAR,"trim",0.09)       # metal coping
        B.strip(a,bb,0,0.65,"trim",0.05)             # concrete basement
        if mat=="wall":
            B.strip(a,bb,0.65,0.92,"wall",0.08)      # soldier row (brick only)
            B.strip(a,bb,1.02,1.22,"wall",0.07)      # header string
    # flat roof: fan over ring (convex-ish w/ recesses; use ear fan from centre, slight inset visual only)
    c=T(0,0)
    for i in range(len(ring)):
        a=T(*ring[i]); bb=T(*ring[(i+1)%len(ring)])
        g.triangle("roof",P(c,PAR-0.22),P(a,PAR-0.22),P(bb,PAR-0.22))
    def W(u0,v0,u1,v1,at,w,h0,h1,**kw):
        # at = uv coord along segment (u if horizontal, v if vertical)
        a,bb=SEG(u0,v0,u1,v1); L=math.hypot(u1-u0,v1-v0)
        d=abs(at-u0) if abs(u1-u0)>abs(v1-v0) else abs(at-v0)
        B.rect(a,bb,d/L,w,h0,h1,**kw)
    # EAST FRONT u=14.92, v north(+ left in photo) .. south
    for v in [6.0,3.7,1.4,-1.4,-3.7,-6.0]:
        pass
    for v in [5.9,3.55,-1.2,-3.55,-5.9]:  # upper: N2 + S3 (photo p.9)
        W(14.92,-7.5,14.92,7.75,v,1.0,3.85,5.55,mullions=0)
    W(14.92,-7.5,14.92,7.75,1.35,1.65,4.8,5.45,mullions=1)   # horizontal stair window, N of centre
    for v in [5.9,3.55,1.2,-1.2,-3.55,-5.9]:
        W(14.92,-7.5,14.92,7.75,v,1.05,1.35,3.05,mullions=0)
    # corbelled rows on front
    a,bb=SEG(14.92,-7.5,14.92,7.75)
    for h0,h1,off in [(5.75,5.95,0.10),(5.95,6.15,0.16),(3.25,3.42,0.08)]:
        B.strip(a,bb,h0,h1,"wall",off)
    # projecting entrance + French doors + arched awning
    # entrance bay: shallow box in uv via 3 faces
    for s in [SEG(14.92,-1.15,15.35,-1.15),SEG(15.35,-1.15,15.35,1.15),SEG(15.35,1.15,14.92,1.15)]:
        B.wall(s[0],s[1],3.6,"wall")
    a,bb=SEG(15.35,-1.15,15.35,1.15)
    B.door(a,bb,0.5,w=1.7,h0=0.35,h1=2.75,double=True,transom=True)
    B.steps(a,bb,0.5,w=2.2,top=0.35,n=2)
    # awning: sloped slab + sign panel (arched in photo, approximated)
    yaw=math.atan2(-EU[1],EU[0])
    c=T(15.75,0); g.box("accent",[c[0],3.85,-c[1]],[0.95,0.14,2.7],yaw=yaw)
    c=T(16.18,0); g.box("accent",[c[0],3.55,-c[1]],[0.10,0.75,2.7],yaw=yaw)
    # SOUTH side (p.11): west block, recessed centre, east block
    for u in [-11.5,-9.2,-6.9]:
        W(-13.15,-7.8,-5.31,-7.8,u,1.05,3.85,5.55,mullions=0)
        W(-13.15,-7.8,-5.31,-7.8,u,1.05,1.35,3.05,mullions=0)
    for u,w in [(-3.6,1.7),(0.2,1.0),(3.9,1.7)]:
        W(-5.31,-6.1,5.75,-6.1,u,w,3.85,5.55,mullions=1 if w>1.2 else 0)
        W(-5.31,-6.1,5.75,-6.1,u,w,1.35,3.05,mullions=1 if w>1.2 else 0)
    for u in [8.6,12.0]:
        W(5.75,-7.5,14.92,-7.5,u,1.05,3.85,5.55,mullions=0)
        W(5.75,-7.5,14.92,-7.5,u,1.05,1.35,3.05,mullions=0)
    # side door in S recess east return (p.11 dark opening)
    a,bb=SEG(5.75,-6.1,5.75,-7.5); B.door(a,bb,0.5,w=0.95,h0=0.3,h1=2.5,transom=False)
    # NORTH side: mirror rhythm, varied (inferred; recess text-confirmed)
    for u in [12.0,8.6]:
        W(4.95,7.8,14.92,7.75,u,1.05,3.85,5.55,mullions=0)
        W(4.95,7.8,14.92,7.75,u,1.05,1.35,3.05,mullions=0)
    for u,w in [(3.2,1.7),(-0.4,1.0),(-3.9,1.7)]:
        W(-5.6,6.15,4.95,6.15,u,w,3.85,5.55,mullions=1 if w>1.2 else 0)
        W(-5.6,6.15,4.95,6.15,u,w,1.35,3.05,mullions=1 if w>1.2 else 0)
    for u in [-7.2,-9.6,-12.0]:
        W(-13.15,7.85,-5.6,7.82,u,1.05,3.85,5.55,mullions=0)
        W(-13.15,7.85,-5.6,7.82,u,1.05,1.35,3.05,mullions=0)
    # recess return windows (light-court faces)
    for (u0,v0,u1,v1) in [(4.95,6.15,4.95,7.8),(-5.6,7.82,-5.6,6.15),(-5.31,-7.8,-5.31,-6.1)]:
        a,bb=SEG(u0,v0,u1,v1)
        B.rect(a,bb,0.5,0.85,3.9,5.4,mullions=0); B.rect(a,bb,0.5,0.85,1.4,2.9,mullions=0)
    # WEST rear: brick wings + masonite addition (light) w/ door+canopy
    for v in [5.6]:
        W(-13.15,2.85,-13.15,7.85,v,1.05,3.85,5.55,mullions=0)
        W(-13.15,2.85,-13.15,7.85,v,1.05,1.35,3.05,mullions=0)
    for v in [-6.0]:
        W(-13.15,-7.8,-13.15,-4.15,v,1.05,3.85,5.55,mullions=0)
        W(-13.15,-7.8,-13.15,-4.15,v,1.05,1.35,3.05,mullions=0)
    # addition west face u=-16.24 v[-4.15,2.85]: door centre-south, windows
    a,bb=SEG(-16.24,-4.15,-16.24,2.85)
    B.door(a,bb,0.62,w=1.05,h0=0.55,h1=2.65,transom=False)
    B.steps(a,bb,0.62,w=1.6,top=0.55,n=3)
    for t in (0.22,0.85):
        B.rect(a,bb,t,0.95,3.85,5.45,mullions=0); B.rect(a,bb,t,0.95,1.35,2.95,mullions=0)
    c=T(-16.75,-0.65+0.0)  # canopy over rear door (v of door ~0.19? recompute: -4.15+0.62*7=0.19)
    c=T(-16.75,0.19); g.box("roof",[c[0],2.95,-c[1]],[1.0,0.12,1.9],yaw=yaw)
    # addition side faces windows
    for (u0,v0,u1,v1) in [(-16.24,2.85,-13.15,2.85),(-13.15,-4.15,-16.24,-4.15)]:
        a,bb=SEG(u0,v0,u1,v1)
        B.rect(a,bb,0.5,0.9,3.85,5.45,mullions=0); B.rect(a,bb,0.5,0.9,1.35,2.95,mullions=0)
    # chimney at S recess east return (p.11) + rotary vents
    c=T(6.3,-4.6); g.box("wall",[c[0],(PAR+7.7)/2-0.4,-c[1]],[0.75,7.7-PAR+0.8,0.75],yaw=yaw)
    c=T(6.3,-4.6); g.box("trim",[c[0],7.64,-c[1]],[0.92,0.12,0.92],yaw=yaw)
    for u,v in [(-8,0),(2,2),(10,-2)]:
        c=T(u,v); g.cylinder("trim",[c[0],PAR-0.2,-c[1]],0.32,0.55,segments=10)
    return B

if __name__=="__main__":
    B=build()
    write_model(REF,"Brice Apartments",GERS,B,[0.68,0.42,0.28,1],[0.34,0.32,0.30,1],
      [0.15,0.19,0.23,1],PAR,7.7,
      "Manual bespoke from S7 + Photos pp.1,3,5,7,9,11 viewed. 2-story orange/red brick starved "
      "classicism, flat roof/metal coping 6.42m (Overture), corbelled front rows, header/soldier "
      "strings, projecting east entrance w/ French doors+awning, N/S light-court recesses, light "
      "masonite rear addition, chimney 7.7m per photo. Footprint ring used as-is (SW jog simplified). "
      "No generator, no photo textures.",texture="brick")
