#!/usr/bin/env python3
"""MANUAL bespoke: Gebo Barn (05000512), 1909.
Read S7 + Photos PDF pp.1,3,5,7,9,11,13,15,17,19,21 (captions even).
Evidence: 2.5-story cross-plan barn 154x72ft, concrete walls ~20ft,
cross-gambrel plank roof white jointed metal (2000), gambrel ends red
drop siding, east front central double sliding doors + grain doors +
Hill L/H brand, paired 4-light sash, north/south bay sliding doors,
north vehicle entrance 12x20ft cross-buck, hay-mow doors in N/S gambrel
ends, large central cross-gambrel ventilator + smaller gable ventilators
N/S with weathervanes. Photo p.1 SE oblique, p.9 central east facade.
FOOTPRINT FLAG: ML polygon 48.8m long, asymmetric side bays (N bay shifted
W, S bay E) vs text symmetric cross 46.9x21.9m; sculpted symmetric
evidence form on footprint axis (12deg) / centroid.
Local u=east-ish (12deg), v=north-ish along 154ft axis."""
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
 {'gersId':'508c210f-8a96-4685-ae11-2bf0b60abbed','version':4,
  'outline':[[-108.906109,45.353956],[-108.9059,45.353987],[-108.905946,45.35414],[-108.905896,45.354147],[-108.905939,45.35429],[-108.906015,45.354278],[-108.906056,45.354415],[-108.90627,45.354383],[-108.906182,45.354093],[-108.906152,45.354098],[-108.906109,45.353956]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "05000512", "508c210f-8a96-4685-ae11-2bf0b60abbed"
A = math.radians(12); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def seg(u0,v0,u1,v1): return T(u0,v0), T(u1,v1)
EAVE = 6.1; RIDGE = 11.9
PROFILE = [(-8.55,6.0),(-5.4,9.6),(0,RIDGE),(5.4,9.6),(8.55,6.0)]  # across u, main
CPROF = [(-8.1,6.0),(-5.2,9.6),(0,RIDGE),(5.2,9.6),(8.1,6.0)]    # across v, central

def gambrel_end(B, fixed, axis, sign):
    # red gambrel-end wall: profile polygon at v=fixed (axis='v') or u=fixed
    prof = PROFILE if axis=='v' else CPROF
    # scale profile width to wall width
    w = 8.4 if axis=='v' else 8.0
    pts = []
    for x,h in prof:
        xx = x * w/ (8.55 if axis=='v' else 8.1)
        pts.append(T(xx, fixed) if axis=='v' else T(fixed, xx))
        pts[-1] = (pts[-1], max(h, EAVE))
    # fan from centroid-ish point
    cplan = T(0,fixed) if axis=='v' else T(fixed,0)
    cen = P(cplan, 8.6)
    ring = [(P(p,h)) for p,h in pts] + [P(T(w,fixed) if axis=='v' else T(fixed,w), EAVE),
                                        P(T(-w,fixed) if axis=='v' else T(fixed,-w), EAVE)]
    for i in range(len(ring)):
        B.g.triangle("accent", cen, ring[i], ring[(i+1)%len(ring)])

def roof_prism(B, axis):
    # gambrel roof surface extruded along axis
    if axis=='v':  # main, ridge N-S, v -23.7..23.7, profile across u
        for (x0,h0),(x1,h1) in zip(PROFILE, PROFILE[1:]):
            B.g.quad("roof", P(T(x0,-23.7),h0), P(T(x1,-23.7),h1),
                     P(T(x1,23.7),h1), P(T(x0,23.7),h0), u=8, v=3)
    else:          # central, ridge E-W, u -11.3..11.3, profile across v
        for (y0,h0),(y1,h1) in zip(CPROF, CPROF[1:]):
            B.g.quad("roof", P(T(-11.3,y0),h0), P(T(11.3,y0),h0),
                     P(T(11.3,y1),h1), P(T(-11.3,y1),h1), u=4, v=3)

def cupola(B, u, v, s, hbase, cross=False):
    yaw = math.atan2(-EU[1], EU[0])
    c = T(u,v)
    B.g.box("accent", [c[0], hbase+0.75*s, -c[1]], [2.6*s, 1.5*s, 2.6*s], yaw=yaw)
    # louver bands trim
    for du,dv in [(0,1.32*s),(0,-1.32*s),(1.32*s,0),(-1.32*s,0)]:
        a,b = seg(u+du-(0.8*s if dv else 0), v+dv-(0 if dv else 0.8*s),
                  u+du+(0.8*s if dv else 0), v+dv+(0 if dv else 0.8*s))
        B.rect(a,b,0.5,1.5*s,hbase+0.45*s,hbase+1.15*s,mat="trim",trim=False,mullions=0)
    # gable (and cross-gable) cap: two sloped quads each way
    for axis in (['v','u'] if cross else ['v']):
        if axis=='v':
            for sgn in (-1,1):
                B.g.quad("roof", P(T(u+sgn*1.55*s,v-1.55*s),hbase+1.5*s),
                         P(T(u+sgn*1.55*s,v+1.55*s),hbase+1.5*s),
                         P(T(u,v+1.55*s),hbase+2.45*s), P(T(u,v-1.55*s),hbase+2.45*s), u=2,v=1)
            for vv in (v-1.3*s, v+1.3*s):
                B.g.triangle("accent", P(T(u-1.3*s,vv),hbase+1.5*s),
                             P(T(u+1.3*s,vv),hbase+1.5*s), P(T(u,vv),hbase+2.45*s))
        else:
            for sgn in (-1,1):
                B.g.quad("roof", P(T(u-1.55*s,v+sgn*1.55*s),hbase+1.5*s),
                         P(T(u+1.55*s,v+sgn*1.55*s),hbase+1.5*s),
                         P(T(u+1.55*s,v),hbase+2.45*s), P(T(u-1.55*s,v),hbase+2.45*s), u=2,v=1)
    # weathervane shaft + animal silhouette (small accent box)
    B.g.cylinder("accent", [c[0], hbase+2.45*s, -c[1]], 0.035, 1.15*s, segments=6)
    B.g.box("accent", [c[0], hbase+3.45*s, -c[1]], [0.75*s,0.32*s,0.05], yaw=yaw)

def build():
    pts,b = footprint(GERS); B = Builder(pts)
    # cross-plan concrete walls
    poly = [(8.4,-23.45),(8.4,-8),(11,-8),(11,8),(8.4,8),(8.4,23.45),
            (-8.4,23.45),(-8.4,8),(-11,8),(-11,-8),(-8.4,-8),(-8.4,-23.45)]
    for i in range(len(poly)):
        a,bb = seg(*poly[i], *poly[(i+1)%len(poly)])
        B.wall(a,bb,EAVE,"wall",0,0)
        B.strip(a,bb,0,0.45,"trim",0.05)
    roof_prism(B,'v'); roof_prism(B,'u')
    gambrel_end(B, 23.45,'v',1); gambrel_end(B,-23.45,'v',-1)
    gambrel_end(B, 11,'u',1);    gambrel_end(B,-11,'u',-1)
    # --- east front (u=+ faces) and west rear, per S7 ---
    for sgn, front in [(1,True),(-1,False)]:
        # central bay face
        a,bb = seg(sgn*11,-8, sgn*11,8)
        def at(v): return (v+8)/16
        # double sliding doors + door windows + paired wall sash
        B.rect(a,bb,at(0),4.4,0.05,3.7,mat="accent",mullions=1)
        for v in (-1.1,1.1): B.rect(a,bb,at(v),0.85,1.9,2.8,mat="trim",trim=False,mullions=1)
        for v in (-5.6,5.6): B.rect(a,bb,at(v),1.7,2.1,3.1,mat="accent",mullions=3)
        # grain loading doors in gambrel end
        B.rect(a,bb,at(0),3.9,6.25,9.2,mat="trim",trim=False,mullions=0)
        B.rect(a,bb,at(0),3.5,6.35,9.1,mat="accent",mullions=1)
        B.strip(a,bb,7.65,7.8,"trim",0.09)
        for v in (-4.9,4.9): B.rect(a,bb,at(v),1.9,7.9,9.7,mat="accent",mullions=3)
        B.rect(a,bb,at(0),1.0,10.05,11.25,mat="accent",mullions=1)
        if front:  # Hill brand L over sideways H, white dimensional lumber
            B.rect(a,bb,at(-0.28),0.16,9.55,10.0,mat="trim",trim=False,mullions=0)
            B.rect(a,bb,at(0),0.75,9.42,9.58,mat="trim",trim=False,mullions=0)
            B.rect(a,bb,at(0),0.95,9.22,9.36,mat="trim",trim=False,mullions=0)
        # north bay face (v 8..23.45)
        a,bb = seg(sgn*8.4,8, sgn*8.4,23.45)
        def atn(v): return (v-8)/15.45
        if front:
            B.rect(a,bb,atn(10.6),2.6,0.05,3.5,mat="accent",mullions=0)
            B.rect(a,bb,atn(10.6),1.5,1.9,2.8,mat="trim",trim=False,mullions=1)
            B.rect(a,bb,atn(18.2),4.2,0.05,3.7,mat="accent",mullions=1)
            for v in (17.1,19.3): B.rect(a,bb,atn(v),0.85,1.9,2.8,mat="trim",trim=False,mullions=1)
            for v in (13.8,15.2,21.8): B.rect(a,bb,atn(v),1.05,2.3,3.3,mat="accent",mullions=1)
        else:
            B.rect(a,bb,atn(10.6),2.6,0.05,3.5,mat="accent",mullions=0)
            B.rect(a,bb,atn(10.6),1.5,1.9,2.8,mat="trim",trim=False,mullions=1)
            for v in (13.8,15.2): B.rect(a,bb,atn(v),1.05,2.3,3.3,mat="accent",mullions=1)
        # south bay face (v -23.45..-8): two identical single sliding doors
        a,bb = seg(sgn*8.4,-23.45, sgn*8.4,-8)
        def ats(v): return (v+23.45)/15.45
        for v in (-11.0,-18.5):
            B.rect(a,bb,ats(v),2.9,0.05,3.6,mat="accent",mullions=0)
            B.rect(a,bb,ats(v),1.6,1.9,2.85,mat="trim",trim=False,mullions=1)
            B.rect(a,bb,ats(v-3.4),1.05,2.3,3.3,mat="accent",mullions=1)
        # projecting central side walls: single 4-light sash
        for vv in (8,-8):
            a,bb = seg(sgn*8.4,vv, sgn*11,vv)
            B.rect(a,bb,0.5,1.0,2.3,3.3,mat="accent",mullions=1)
    # --- north end: vehicle entrance + hay door ---
    a,bb = seg(-8.4,23.45, 8.4,23.45)
    def ate(u): return (u+8.4)/16.8
    B.rect(a,bb,ate(-2.0),6.1,0.05,3.66,mat="accent",mullions=1)
    for h in (1.1,2.5): B.strip(a,bb,h,h+0.18,"trim",0.09)
    B.rect(a,bb,ate(2.6),1.0,2.2,3.2,mat="accent",mullions=1)
    B.rect(a,bb,ate(0),2.0,7.4,11.2,mat="accent",mullions=0)      # hay-mow door
    for u in (-4.6,4.6): B.rect(a,bb,ate(u),1.7,7.9,9.6,mat="accent",mullions=1)
    # --- south end: 4 sash + hay door ---
    a,bb = seg(8.4,-23.45, -8.4,-23.45)
    def atw(u): return (8.4-u)/16.8
    for u in (-6,-2,2,6): B.rect(a,bb,atw(u),1.05,2.45,3.45,mat="accent",mullions=1)
    B.rect(a,bb,atw(0),2.0,7.4,11.2,mat="accent",mullions=0)
    for u in (-4.6,4.6): B.rect(a,bb,atw(u),1.7,7.9,9.6,mat="accent",mullions=1)
    # ventilators: large central cross, smaller gable N/S
    cupola(B,0,0,1.6,11.0,cross=True)
    cupola(B,0,16,1.05,11.25); cupola(B,0,-16,1.05,11.25)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Gebo Barn",GERS,B,[0.74,0.70,0.63,1],[0.92,0.92,0.90,1],
      [0.38,0.16,0.13,1],EAVE,16.8,
      "Manual bespoke S7+Photos pp.1,9 etc. Cross-plan 46.9x21.9m concrete walls 6.1m (20ft text), cross-gambrel white metal roof ridge 11.9m by photo proportion, red gambrel ends/doors, grain+sliding+hay doors, brand, 3 ventilators to 16.8m incl weathervane. ML footprint asymmetric/oversized - symmetric evidence form on footprint axis (flagged). No generator/textures.",
      texture="ashlar")
