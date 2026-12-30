#!/usr/bin/env python3
"""MANUAL bespoke: Great Northern Railway Passenger and Freight Depot and
Division Office (02000766), Whitefish, 1928, Thomas D'Arcy McMahon,
Tudor Revival.
Read S7 (detailed) + Photos pp.1,3,5 viewed (p.1 north/track facade
oblique, p.3 south+west, p.5 non-contributing baggage bldg SW + west end).
Evidence: 36x150ft (11x45.7m) 2-story frame, side-gabled clipped-gable
roof, wide slightly flared eaves, green composition shingles, carved
brackets/rafter tails, stucco+false timbers above 2nd-story windows,
quatrefoil band above windows, 8in clapboard belt below, vertical boards
around 1st-floor windows, 12in clapboard below, concrete foundation,
tan/brown paint. North (front, tracks): 2 large clipped-gable wall
dormers (triple 4/6), central steep-gabled wall dormer (arched truss,
projecting upper stories, pair 4/4), 2 small shed dormers (6-lite),
flower boxes, 6/6 2nd, 6/1 1st, 3 original 6-lite doors w/ transoms,
baggage doors both ends. South (rear): central clipped-gable dormer
(three 4/6, flower box), 2 small shed dormers each side, 3 doors incl
fold-up garage/baggage door west, metal exterior stair. East end: 3rd
1 win+vent, 2nd 4 win+fire-escape door, 1st 3 pairs. West end: 3rd 1,
2nd 5, WHITEFISH lettering band (modelled blank, no lettering), 1st door.
Plank platform W/S/E, concrete walkway N.
FOOTPRINT FLAG: Overture polygon 54x18.5m includes platform and the
non-contributing c.1997 baggage building SW; depot itself 45.7x11m
centred in it, baggage building NOT modelled. Heights estimated from
stories/photos: eave 6.7m, ridge 10.8m (manifest area-default 9.7 total
superseded, flagged). Local u=east, v=north (axis -2deg), north front v+.
Materials: wall=tan stucco, trim=dark brown timber/bands, accent=glass,
roof=green shingles.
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
 {'gersId':'59ffd6c3-1c7c-4d0b-8ab1-7ff2e89e60ed','version':3,
  'outline':[[-114.3357505,48.4136724],[-114.3359929,48.4136804],[-114.335996,48.413516],[-114.3358885,48.4135156],[-114.3357411,48.4135109],[-114.3352684,48.4134955],[-114.3352713,48.4136616],[-114.3354802,48.4136648],[-114.3357505,48.4136724]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "02000766", "59ffd6c3-1c7c-4d0b-8ab1-7ff2e89e60ed"
ANG = math.radians(-2); EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, V0, V1 = -22.85, 22.85, -5.5, 5.5
EAVE, RIDGE = 6.7, 10.8
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    plan = [(U0,V0),(U1,V0),(U1,V1),(U0,V1)]
    for i in range(4):
        a, bb = plan[i], plan[(i+1)%4]
        B.wall(T(*a), T(*bb), EAVE, "wall")
    north = S(U0,V1,U1,V1); south = S(U1,V0,U0,V0)
    east = S(U1,V0,U1,V1); west = S(U0,V1,U0,V0)
    def atu(u): return (u-U0)/(U1-U0)
    def ats(u): return (U1-u)/(U1-U0)
    # cladding bands all round: dark clapboard below 1st windows, vertical-board
    # zone, belt, quatrefoil band above 2nd windows
    for face in (north, south, east, west):
        B.strip(face[0], face[1], 0, 1.05, "accent", 0.06)
        B.strip(face[0], face[1], 1.05, 3.35, "wall", 0.03)
        B.strip(face[0], face[1], 3.35, 4.05, "accent", 0.07)     # clapboard belt
        B.strip(face[0], face[1], 5.85, 6.35, "accent", 0.07)     # quatrefoil band
        B.strip(face[0], face[1], 0, 0.4, "accent", 0.09)       # foundation
    # quatrefoil discs + half-timber verticals on long facades
    for face, fn in [(north, atu), (south, ats)]:
        for i in range(28):
            u = -21 + i*1.55
            B.disc(face[0], face[1], fn(u), 0.30, 6.10, "trim", 0.11, seg=8)
        for i in range(24):
            u = -21.5 + i*1.87
            B.poly(face[0], face[1], fn(u), 0.20, [(-0.5,4.05),(0.5,4.05),(0.5,6.7),(-0.5,6.7)], "accent", 0.09)
    # clipped-gable (jerkinhead) main roof, wide flared eaves: 2-stage slope
    ov = 0.85
    for sgn in (1, -1):  # north, south slopes with flare break
        v_e, v_m = sgn*(5.5+ov), sgn*3.4
        B.roof_quad("roof", (T(U0-ov, v_e), EAVE-0.15), (T(U1+ov, v_e), EAVE-0.15),
                    (T(U1+ov, v_m), 8.15), (T(U0-ov, v_m), 8.15)) if sgn > 0 else \
        B.roof_quad("roof", (T(U1+ov, v_e), EAVE-0.15), (T(U0-ov, v_e), EAVE-0.15),
                    (T(U0-ov, v_m), 8.15), (T(U1+ov, v_m), 8.15))
        if sgn > 0:
            B.roof_quad("roof", (T(U0-ov, v_m), 8.15), (T(U1+ov, v_m), 8.15),
                        (T(U1-2.2, 0), RIDGE), (T(U0+2.2, 0), RIDGE))
        else:
            B.roof_quad("roof", (T(U1+ov, v_m), 8.15), (T(U0-ov, v_m), 8.15),
                        (T(U0+2.2, 0), RIDGE), (T(U1-2.2, 0), RIDGE))
    for u, sgn in [(U0, -1), (U1, 1)]:  # clipped end hips + gable wall
        g.triangle("wall", P(T(u,V0),EAVE), P(T(u,V1),EAVE), P(T(u,0),9.55))
        B.roof_quad("roof", (T(u+sgn*ov,V0-ov),EAVE-0.15), (T(u+sgn*ov,V1+ov),EAVE-0.15),
                    (T(u,0),9.55), (T(u,0),9.55)) if sgn > 0 else \
        B.roof_quad("roof", (T(u+sgn*ov,V1+ov),EAVE-0.15), (T(u+sgn*ov,V0-ov),EAVE-0.15),
                    (T(u,0),9.55), (T(u,0),9.55))
        B.roof_quad("roof", (T(u,0),9.55), (T(u,0),9.55),
                    (T(u-sgn*2.2,0),RIDGE), (T(u-sgn*2.2,0),RIDGE))
    # rafter tails / brackets under long eaves
    for face, fn in [(north, atu), (south, ats)]:
        for i in range(30):
            u = -21.5 + i*1.48
            B.poly(face[0], face[1], fn(u), 0.16, [(-0.5,6.05),(0.5,6.05),(0.5,6.62),(-0.5,6.62)], "accent", 0.55)
    # ---- dormers ----
    def wall_dormer(u_c, side, w, top, kind):
        """side +1 north / -1 south; wall dormer flush-ish, projecting 0.35"""
        v_face = side*(5.5+0.35); v_back = side*2.6
        a, bb = (T(u_c-w/2, v_face), T(u_c+w/2, v_face)) if side > 0 else (T(u_c+w/2, v_face), T(u_c-w/2, v_face))
        B.wall(a, bb, top-1.15, "wall", 4.0, 0)
        for seg in [S(u_c-w/2, v_face, u_c-w/2, v_back), S(u_c+w/2, v_back, u_c+w/2, v_face)]:
            B.wall(seg[0], seg[1], top-1.15, "accent", 4.0, 0)
        # half-timber verticals on dormer face
        for du in (-w/2+0.25, 0, w/2-0.25):
            t = 0.5 + (du/w if side > 0 else -du/w)
            B.poly(a, bb, t, 0.18, [(-0.5,4.0),(0.5,4.0),(0.5,top-1.15),(-0.5,top-1.15)], "accent", 0.06)
        if kind == "shed":
            B.roof_quad("roof", (T(u_c-w/2-0.4, v_face+side*0.45), top-0.95),
                        (T(u_c+w/2+0.4, v_face+side*0.45), top-0.95),
                        (T(u_c+w/2+0.4, v_back), top+0.25), (T(u_c-w/2-0.4, v_back), top+0.25)) \
                if side > 0 else \
            B.roof_quad("roof", (T(u_c+w/2+0.4, v_face+side*0.45), top-0.95),
                        (T(u_c-w/2-0.4, v_face+side*0.45), top-0.95),
                        (T(u_c-w/2-0.4, v_back), top+0.25), (T(u_c+w/2+0.4, v_back), top+0.25))
        else:  # gabled / clipped-gable dormer roof, ridge along v
            clip = 0.55 if kind == "clipped" else 0.0
            for s2 in (-1, 1):
                B.roof_quad("roof", (T(u_c+s2*(w/2+0.45), v_face+side*0.5), top-1.25),
                            (T(u_c+s2*(w/2+0.45), v_back- side*0.6), top-1.25),
                            (T(u_c+s2*clip, v_back-side*0.6), top), (T(u_c+s2*clip, v_face+side*0.5), top)) \
                    if (s2*side) > 0 else \
                B.roof_quad("roof", (T(u_c+s2*(w/2+0.45), v_back-side*0.6), top-1.25),
                            (T(u_c+s2*(w/2+0.45), v_face+side*0.5), top-1.25),
                            (T(u_c+s2*clip, v_face+side*0.5), top), (T(u_c+s2*clip, v_back-side*0.6), top))
            # gable triangle on face
            g.triangle("wall", P(T(u_c-w/2, v_face), top-1.15), P(T(u_c+w/2, v_face), top-1.15),
                       P(T(u_c, v_face), top-0.18))
            if kind == "clipped":  # small hip cap hint
                B.roof_quad("roof", (T(u_c-clip, v_face+side*0.5), top), (T(u_c+clip, v_face+side*0.5), top),
                            (T(u_c, v_face-side*0.7), top-0.55), (T(u_c, v_face-side*0.7), top-0.55))
        return a, bb
    def dormer_windows(face, offsets_w, h0, h1, w=0.85):
        for t in offsets_w:
            B.rect(face[0], face[1], t, w, h0, h1, mullions=0)
    # north dormers: clipped at +-13.5, central steep gable, shed at +-6.8
    for u_c in (-13.5, 13.5):
        f = wall_dormer(u_c, 1, 6.2, 10.3, "clipped")
        dormer_windows(f, [0.24, 0.5, 0.76], 6.95, 8.9, 1.15)       # triple 4/6
        B.strip(f[0], f[1], 6.72, 7.0, "accent", 0.28)               # flower box
    f = wall_dormer(0, 1, 6.4, 10.75, "gable")
    dormer_windows(f, [0.34, 0.66], 7.15, 8.95, 1.15)                 # pair 4/4
    B.arch(f[0], f[1], 0.5, 2.0, 9.05, 10.15, mat="accent")        # arched truss hint
    B.strip(f[0], f[1], 6.95, 7.25, "accent", 0.28)
    for u_c in (-6.8, 6.8):
        f = wall_dormer(u_c, 1, 3.2, 9.3, "shed")
        dormer_windows(f, [0.5], 7.1, 8.15, 1.15)
    # south dormers: central clipped, 2 shed each side
    f = wall_dormer(0, -1, 6.4, 10.3, "clipped")
    dormer_windows(f, [0.24, 0.5, 0.76], 6.95, 8.9, 1.1)
    B.strip(f[0], f[1], 6.72, 7.0, "accent", 0.28)
    for u_c in (-17.5, -8.5, 8.5, 17.5):
        f = wall_dormer(u_c, -1, 3.2, 9.3, "shed")
        dormer_windows(f, [0.30, 0.55, 0.80], 7.1, 8.1, 0.55)
    # ---- long facade fenestration ----
    def win(face, fn, u, w, h0, h1):
        B.rect(face[0], face[1], fn(u), w, h0, h1, mullions=0)
    # north 2nd 6/6 row, 1st 6/1 row (skipping door positions roughly)
    for u in [x for x in range(-21, 22, 3)]:
        win(north, atu, u+0.5, 1.2, 4.25, 5.8)
    for u in [-20,-17,-11,-8,-3.2,3.2,8,11,17]:
        win(north, atu, u, 1.2, 1.35, 3.2)
    for u in (-13.5, 13.5):  # 6/6 + transom under clipped dormers
        win(north, atu, u-1.1, 1.0, 1.45, 3.15); win(north, atu, u+1.1, 1.0, 1.45, 3.15)
        B.rect(north[0], north[1], atu(u), 3.0, 3.22, 3.55, mat="accent", trim=False, mullions=2)
    for u in (-5.5, 0, 5.5):  # 3 original doors w/ transoms
        B.door(north[0], north[1], atu(u), w=1.15, h0=0.45, h1=2.75, transom=True)
    for u in (-20.8, 20.8):   # baggage doors at ends
        B.poly(north[0], north[1], atu(u), 2.3, [(-0.5,0.4),(0.5,0.4),(0.5,3.1),(-0.5,3.1)], "trim", 0.07)
        B.poly(north[0], north[1], atu(u), 1.9, [(-0.5,2.15),(0.5,2.15),(0.5,2.9),(-0.5,2.9)], "accent", 0.09)
        B.poly(north[0], north[1], atu(u), 0.09, [(-0.5,0.4),(0.5,0.4),(0.5,3.1),(-0.5,3.1)], "accent", 0.09)
    # south rows + doors
    for u in [x for x in range(-21, 22, 3)]:
        win(south, ats, u+0.5, 1.2, 4.25, 5.8)
    for u in [-16,-11,-6,-1,4,9,14,19]:
        win(south, ats, u, 1.2, 1.35, 3.2)
    B.door(south[0], south[1], ats(16.5), w=1.15, h0=0.45, h1=2.75, transom=True)
    B.door(south[0], south[1], ats(6.5), w=1.3, h0=0.45, h1=2.75, transom=True)
    # west fold-up garage/baggage door south
    B.poly(south[0], south[1], ats(-20.3), 2.6, [(-0.5,0.4),(0.5,0.4),(0.5,3.1),(-0.5,3.1)], "trim", 0.07)
    B.poly(south[0], south[1], ats(-20.3), 2.2, [(-0.5,2.2),(0.5,2.2),(0.5,2.95),(-0.5,2.95)], "accent", 0.09)
    # metal exterior stair south (1969): stepped boxes + rail
    for i in range(10):
        cc = T(11.5-i*0.42, -6.35)
        g.box("accent", [cc[0], 4.35-i*0.42, -cc[1]], [0.45, 0.09, 1.0], yaw=yaw)
    B.door(south[0], south[1], ats(11.9), w=0.95, h0=4.35, h1=6.35, transom=False)
    # east end
    for t in (0.22, 0.42, 0.62, 0.82):
        B.rect(east[0], east[1], t, 1.0, 4.35, 5.75, mullions=0)
    for t in (0.20, 0.50, 0.80):
        B.rect(east[0], east[1], t-0.055, 0.8, 1.45, 3.15, mullions=0)
        B.rect(east[0], east[1], t+0.055, 0.8, 1.45, 3.15, mullions=0)
    B.rect(east[0], east[1], 0.42, 0.95, 7.15, 8.5, mullions=0)   # 3rd window
    B.rect(east[0], east[1], 0.62, 0.7, 7.3, 8.3, mat="trim", mullions=0)  # vent
    # west end
    for t in (0.16, 0.33, 0.50, 0.67, 0.84):
        B.rect(west[0], west[1], t, 1.0, 4.35, 5.75, mullions=0)
    B.strip(west[0], west[1], 3.55, 4.05, "wall", 0.12)           # blank lettering band
    B.rect(west[0], west[1], 0.42, 0.95, 7.15, 8.5, mullions=0)
    B.door(west[0], west[1], 0.82, w=1.05, h0=0.45, h1=2.75, transom=True)
    B.rect(west[0], west[1], 0.30, 1.0, 1.45, 3.15, mullions=0)
    B.rect(west[0], west[1], 0.55, 1.0, 1.45, 3.15, mullions=0)
    # half-timber verticals on ends
    for face in (east, west):
        for k in range(6):
            B.poly(face[0], face[1], (k+0.5)/6, 0.20, [(-0.5,4.05),(0.5,4.05),(0.5,6.7),(-0.5,6.7)], "accent", 0.09)
    # plank platform W/S/E + concrete walkway N (low slabs)
    for (cu, cv, w, d, mat) in [(0,-6.9,49,2.8,"accent"),(0,6.7,49,2.4,"wall"),
                                (-24.2,0,2.7,11,"accent"),(24.2,0,2.7,11,"accent")]:
        cc = T(cu, cv); g.box(mat, [cc[0], 0.22, -cc[1]], [w, 0.44, d], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Great Northern Railway Passenger and Freight Depot and Division Office", GERS, B,
      [0.76,0.66,0.50,1],[0.25,0.38,0.30,1],[0.30,0.20,0.14,1], EAVE, RIDGE,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Tudor Revival depot 45.7x11m (36x150ft NRHP), clipped-gable flared roof green shingles eave 6.7m ridge 10.8m estimated (manifest 9.7 superseded), half-timber stucco/quatrefoil band/clapboard belts, N clipped+central+shed dormers, S central+shed dormers, baggage doors, platform. Footprint includes platform+noncontributing baggage bldg (not modelled) - flagged. No generator, no photo textures, no lettering.",
      texture="clapboard")
