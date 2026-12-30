#!/usr/bin/env python3
"""MANUAL bespoke: Young Brothers Chevrolet Garage (94000867), 201
Pennsylvania St, Chinook, 1912, Mission style. Read S7 + continuation p.1;
viewed Photos pp.1,3 (captions 2,4, both 'view SW': east facade + north
wall). Evidence: 59x140ft (18.0x42.7m) rectangular long-span arched-roof
stucco building, faces EAST (SW corner Pennsylvania/2nd), ornate Mission
facade: 4 pilasters above roofline, centre two with decorative
(pyramidal) caps, corner caps removed after 1940; large rectangular
central opening (originally arched, squared off, metal overhead door);
walk-in doors just outboard of centre pilasters (north operable, south
boarded); large symmetrical fixed showroom windows with transom lights
extending almost to corner pilasters; relief horizontal banding above
doors/windows and along upper edge of curvilinear gable; striped awnings
over showroom windows in photo (modeled, NO lettering). North wall:
concrete pilasters at 12ft intervals, window in each bay except front;
1935 rear 36ft addition blends (sagging roof); lot slopes rear exposing
~4ft concrete foundation NW corner. South wall similar, one window
(late-1950s, used-car lot), pilasters wider spaced. Rear (west) plain:
small overhead panel door right of centre, 2 pilasters 2/3 height, small
windows either side. 1953/1978/early-80s metal additions at rear form L
complex - NOT modeled.
FOOTPRINT FLAG (MAJOR): ML polygon is whole L complex ~48x55m incl. rear
metal additions; historic main block modeled only, occupying north strip
along footprint north+east edges (facade edge 19m vs 59ft/18m, north edge
42m vs 140ft/42.7m - main block fits those edges).
Heights: Overture 5.07 ~ arched roof mid; facade parapet centre 7.6,
pilaster caps 8.3, side eave 4.6, vault crown 6.85 by photo proportion.
Local: u south along east facade from NE corner, v west (depth).
u 0..18, v 0..42.7.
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
 {'gersId':'16ede446-4105-410c-810f-92010263de76','version':4,
  'outline':[[-109.232242,48.5939097],[-109.2328124,48.5939491],[-109.2328892,48.593463],[-109.23273,48.593452],[-109.2327001,48.5936415],[-109.2325952,48.5936343],[-109.2325751,48.5937615],[-109.2322687,48.5937404],[-109.232242,48.5939097]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000867", "16ede446-4105-410c-810f-92010263de76"
# NE corner (28.2,16.5); facade edge to (26.3,-2.3): u axis south-ish
EU = (-0.101, -0.995); EV = (-0.995, 0.101); ORIGIN = (28.2, 16.5)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, PARAPET, CAP = 4.6, 7.6, 8.3
W, D = 18.0, 42.7

def parapet_h(u):
    """Curvilinear Mission gable profile across facade u 0..18."""
    c = abs(u - 9.0) / 9.0            # 0 centre, 1 corners
    if c < 0.34:                      # central curvilinear gable plateau
        return PARAPET - 0.35 * (c/0.34)**2
    return 7.25 - 2.45 * ((c-0.34)/0.66)**1.15   # sweeping shoulders to 4.8

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    north = S(0, D, 0, 0); south = S(W, 0, W, D); rear = S(W, D, 0, D)
    # side/rear walls to eave; foundation strip taller at rear (slope)
    for seg in (north, south):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], EAVE-0.32, EAVE, "trim", 0.10)
    B.wall(rear[0], rear[1], 5.6, "wall", 0, 0)   # rear gable-ish wall to vault
    B.strip(rear[0], rear[1], 0, 1.15, "trim", 0.06)  # exposed concrete found.
    seg = S(0, D-9, 0, D); B.strip(seg[0], seg[1], 0, 1.15, "trim", 0.06)
    # east facade: segmented wall following curvilinear parapet
    NSEG = 36
    for i in range(NSEG):
        u0, u1 = W*i/NSEG, W*(i+1)/NSEG
        seg = S(u0, 0, u1, 0)
        B.wall(seg[0], seg[1], parapet_h((u0+u1)/2), "wall", 0, 0)
        # relief banding along upper edge of gable
        B.strip(seg[0], seg[1], parapet_h((u0+u1)/2)-0.42,
                parapet_h((u0+u1)/2)-0.18, "trim", 0.09)
    facade = S(0, 0, W, 0)
    B.strip(facade[0], facade[1], 3.72, 3.98, "trim", 0.10)  # relief band
    B.strip(facade[0], facade[1], 0, 0.42, "trim", 0.06)
    # 4 pilasters: corners (caps removed, flat) + centre pair pyramidal caps
    for u, top, capped in [(0.45, 5.55, False), (6.55, 7.85, True),
                           (11.45, 7.85, True), (17.55, 5.55, False)]:
        seg = S(u-0.42, -0.30, u+0.42, -0.30)
        B.wall(seg[0], seg[1], top, "wall", 0, 0)
        for sgn in (-1, 1):
            cheek = S(u+sgn*0.42, -0.30, u+sgn*0.42, 0.05)
            B.wall(cheek[0], cheek[1], top, "wall", 0, 0)
        B.strip(seg[0], seg[1], top-0.34, top-0.10, "trim", 0.06)
        if capped:  # pyramidal cap
            c = T(u, -0.12)
            g.cone("trim", [c[0], top-0.02, -c[1]], 0.78, CAP-top+0.02, segments=4)
        else:
            c = T(u, -0.12); yaw = math.atan2(-EU[1], EU[0])
            g.box("trim", [c[0], top+0.06, -c[1]], [1.0, 0.14, 0.55], yaw=yaw)
    def at(u): return u/W
    # central overhead door (squared-off opening) with panel lines
    B.rect(facade[0], facade[1], at(9.0), 3.7, 0.05, 3.45, mat="trim",
           trim=True, mullions=0)
    for h in (0.9, 1.75, 2.6):
        B.rect(facade[0], facade[1], at(9.0), 3.7, h, h+0.07, mat="accent",
               trim=False, mullions=0)
    B.rect(facade[0], facade[1], at(9.0), 3.7, 3.45, 3.68, mat="accent",
           trim=False, mullions=3)   # glazed top row of overhead door
    # walk-in doors outboard of centre pilasters (N operable, S boarded)
    B.door(facade[0], facade[1], at(5.55), w=1.0, h0=0.05, h1=2.5, transom=True)
    B.rect(facade[0], facade[1], at(12.45), 1.0, 0.05, 2.5, mat="roof",
           trim=True, mullions=0)    # boarded south door
    # showroom windows + transoms + striped awnings (no lettering)
    for u in (2.85, 15.15):
        B.rect(facade[0], facade[1], at(u), 3.9, 0.75, 2.95, mullions=2)
        B.rect(facade[0], facade[1], at(u), 3.9, 3.05, 3.62, mullions=3)
        # sloped awning: dark with light stripes as geometry strips
        B.roof_quad("accent", (T(u-2.15, -1.25), 3.02), (T(u+2.15, -1.25), 3.02),
                    (T(u+2.15, -0.05), 3.78), (T(u-2.15, -0.05), 3.78))
        for k in range(6):
            uu = u-1.8+k*0.72
            B.roof_quad("trim", (T(uu, -1.26), 3.03), (T(uu+0.34, -1.26), 3.03),
                        (T(uu+0.34, -0.06), 3.79), (T(uu, -0.06), 3.79))
        B.strip(*S(u-2.15, -1.25, u+2.15, -1.25), 2.62, 3.04, "accent", 0.0)
    # arched (barrel vault) roof: arc across width, extruded along depth,
    # behind facade parapet; slight sag in 1935 rear addition ignored
    NA = 14
    for i in range(NA):
        u0, u1 = W*i/NA, W*(i+1)/NA
        def vault_h(u):
            return EAVE + (6.85-EAVE) * math.cos((u/W-0.5)*math.pi*0.92)
        B.roof_quad("roof", (T(u0, 0.25), vault_h(u0)), (T(u1, 0.25), vault_h(u1)),
                    (T(u1, D), vault_h(u1)), (T(u0, D), vault_h(u0)))
    # north wall: pilasters every 12ft (3.66m), window each bay except front
    for k in range(12):
        v = 1.8 + k*3.66
        if v > D-0.5: break
        seg = S(-0.45, v-0.40, -0.45, v+0.40)
        B.wall(seg[0], seg[1], EAVE+0.25, "wall", 0, 0)
    for k in range(1, 11):   # skip front bay (k=0)
        v = 3.66 + k*3.66
        if v > D-2: break
        B.rect(north[0], north[1], 1-v/D, 1.85, 1.85, 3.65, mullions=2)
    B.rect(north[0], north[1], 1-5.2/D, 0.85, 2.1, 3.1, mullions=0)  # small front
    # south wall: wider-spaced pilasters, ONE window (1950s)
    for v in (2.0, 10.5, 19.0, 27.5, 36.0, 41.5):
        seg = S(W+0.28, v+0.34, W+0.28, v-0.34)
        B.wall(seg[0], seg[1], EAVE+0.25, "wall", 0, 0)
    B.rect(south[0], south[1], 7.5/D, 1.7, 1.8, 3.4, mullions=1)
    # rear west wall: overhead panel door right of centre, 2 pilasters 2/3
    # height, small windows either side
    B.rect(rear[0], rear[1], 1-10.6/W, 2.9, 0.05, 3.1, mat="trim",
           trim=True, mullions=0)
    for h in (1.05, 2.05):
        B.rect(rear[0], rear[1], 1-10.6/W, 2.9, h, h+0.07, mat="accent",
               trim=False, mullions=0)
    for u in (7.6, 13.6):
        seg = S(u-0.36, D+0.26, u+0.36, D+0.26)
        B.wall(seg[0], seg[1], 3.9, "wall", 0, 0)
    for u in (4.6, 16.2):
        B.rect(rear[0], rear[1], 1-u/W, 1.05, 2.2, 3.3, mullions=0)
    # roof vents (photo p.3 small stacks along vault)
    yaw = math.atan2(-EU[1], EU[0])
    for v in (9, 20, 31):
        c = T(7.2, v)
        g.cylinder("accent", [c[0], 6.15, -c[1]], 0.16, 0.85, segments=8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Young Brothers Chevrolet Garage", GERS, B,
        [0.90, 0.86, 0.78, 1], [0.45, 0.43, 0.41, 1], [0.18, 0.20, 0.22, 1],
        EAVE, CAP,
        "Manual bespoke from S7+continuation and Photos pp.1,3 viewed. "
        "Mission stucco facade east: curvilinear gable with relief banding, "
        "4 pilasters (centre pair pyramidal caps, corner caps removed), "
        "central overhead door, walk doors (south boarded), showroom "
        "windows+transoms with striped awnings (no lettering); barrel-vault "
        "arched roof crown 6.5 behind parapet 7.6/caps 8.3, side eave 4.6 "
        "(Overture 5.07 is vault-mid); north pilasters at 12ft with bay "
        "windows, south one window, plain rear with panel door. Footprint "
        "is merged L complex incl. 1953+ metal additions - historic main "
        "59x140ft block only modeled. No generator/photo textures.",
        texture="stucco")
