#!/usr/bin/env python3
"""MANUAL bespoke: U. S. Post Office / Federal Building U.S. Courthouse,
Butte (79001426), 400 N. Main St.
Read Section 7 (Description/Facade Analysis/openings chart) + Photos
pp.1 (principal facade),3 (principal+north),5 (north),7 (south+rear),
17 (light court interior); captions pp.2,4,6,8,18; interiors pp.9-16.
Evidence: originally U-shaped 3-storey, 121'8" x 82'; 1933 addition
overall 121'8" x 157'7.5", NE corner indented 29'4" x 30'11", light
court 61'2.5" x 53'6" bounded at roof by parapeted balustrade matching
exterior; vertical: basement 12'3", 1st 18'1", 2nd 15'9", 3rd 11'6",
attic 8'11.25" concealed behind entablature, balustrade 4'6"; flat
composition roof, light-court sawtooth skylight ends; principal facade
west on Main St, winged 3-bay center pavilion projection, 7 bays,
granite basement/steps (exposure varies with slope), rusticated terra
cotta banding 1st storey, beltcourse, tall arcaded pavilion windows
spanning 2nd-3rd with eagle-relief spandrel, flat arches with radiating
voussoirs/beveled keystones, quoins/rustication 2nd-3rd, red Flemish
brick between, entablature architrave/frieze/cornice dentils+modillions,
balustraded parapet, elaborate central cartouche; south 10 bays with
center pavilion semi-circular arch, north 8 bays, rear 8 bays plain
brick (addition), loading platform at rear, indent faces 3 bays each.
Heights from text storeys: grade->1st floor 1.6 (avg basement exposure),
beltcourse 7.1, entablature 15.4-16.4, balustrade top 17.75,
cartouche 18.6. Manifest 6.5 m area-default rejected, flagged.
FOOTPRINT FLAG: Overture polygon (named Butte-Silver Bow Courthouse)
is ~42.5 m facade x ~57 m deep, larger than nominated 37.1 x 48.0 m
and irregular/merged. Model is evidence-form building centered on
polygon centroid, principal facade axis from polygon west edge
(facing WNW to Main St); polygon not filled.
Local: u north(+), v principal facade(0) -> rear/east(48.02).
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
 {'gersId':'a1bb3a4f-5d9c-4ca0-b4d6-74b3cf0d828a','version':1,
  'outline':[[-112.5384681,46.0147882],[-112.5384827,46.0148914],[-112.5386891,46.0148772],[-112.538696,46.0149246],[-112.538995,46.014904],[-112.5389891,46.0148626],[-112.5392112,46.0148471],[-112.5391934,46.0147225],[-112.5391622,46.0147247],[-112.5391433,46.0145935],[-112.5391729,46.0145915],[-112.5391548,46.0144649],[-112.5389313,46.0144805],[-112.5389199,46.0144647],[-112.5386365,46.0144837],[-112.53864,46.0145094],[-112.5384121,46.0145248],[-112.5384283,46.0146413],[-112.5384724,46.0146383],[-112.5384932,46.0147865],[-112.5384681,46.0147882]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "79001426", "a1bb3a4f-5d9c-4ca0-b4d6-74b3cf0d828a"
W, D = 37.08, 48.02                 # 121'8" x 157'7.5"
BASE, BELT, ENT, CORN, BAL = 1.6, 7.1, 15.4, 16.4, 17.75
IND_U, IND_V = 9.60, 38.60          # NE indent corner (u, v)
COURT = (-9.3, 9.3, 15.0, 31.3)     # u0,u1,v0,v1 light court

def build():
    pts, b = footprint(GERS)
    e = [pts[6][0] - pts[11][0], pts[6][1] - pts[11][1]]   # west edge, northward
    L = math.hypot(*e); EU = (e[0] / L, e[1] / L)
    EV = (EU[1], -EU[0])                                    # inward, east
    def T(u, v): return [u * EU[0] + (v - D / 2) * EV[0],
                         u * EU[1] + (v - D / 2) * EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    B = Builder([T(-W/2, 0), T(W/2, 0), T(W/2, D), T(-W/2, D)]); g = B.g
    yaw = math.atan2(-EU[1], EU[0])

    front = S(-W/2, 0, W/2, 0)
    north = S(W/2, 0, W/2, IND_V)
    ind_e = S(W/2, IND_V, IND_U, IND_V)       # faces east
    ind_n = S(IND_U, IND_V, IND_U, D)         # faces north
    rear = S(IND_U, D, -W/2, D)
    south = S(-W/2, D, -W/2, 0)
    outer = [front, north, ind_e, ind_n, rear, south]
    for seg in outer:
        B.wall(seg[0], seg[1], CORN, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, BASE, "roof", 0.08)                 # granite basement
        B.strip(seg[0], seg[1], BELT, BELT + 0.35, "trim", 0.16)       # beltcourse
        B.strip(seg[0], seg[1], ENT, ENT + 0.45, "trim", 0.13)         # architrave
        B.strip(seg[0], seg[1], ENT + 0.45, CORN - 0.28, "trim", 0.09) # frieze
        B.strip(seg[0], seg[1], CORN - 0.28, CORN, "trim", 0.26)       # cornice
        # balustraded parapet
        B.strip(seg[0], seg[1], CORN, CORN + 0.22, "trim", 0.10)
        B.strip(seg[0], seg[1], BAL - 0.24, BAL, "trim", 0.12)
        n, Lf = B.outward(seg[0], seg[1])
        nb = max(2, int(Lf / 1.0))
        for i in range(nb):
            B.rect(seg[0], seg[1], (i + .5) / nb, 0.17, CORN + 0.22, BAL - 0.24,
                   mat="trim", trim=False, mullions=0)
    # rusticated terra-cotta banding, 1st storey (not rear/indent)
    for seg in [front, north, south]:
        h = BASE + 0.3
        while h < BELT - 0.2:
            B.strip(seg[0], seg[1], h, h + 0.16, "trim", 0.07)
            h += 0.62
    # dentils under cornice, principal + side facades
    for seg in [front, north, south]:
        n, Lf = B.outward(seg[0], seg[1])
        nd = int(Lf / 1.1)
        for i in range(nd):
            B.rect(seg[0], seg[1], (i + .5) / nd, 0.30, ENT + 0.62, ENT + 0.92,
                   mat="trim", trim=False, mullions=0)

    # --- roof ring around light court + concealed attic mass ---
    cu0, cu1, cv0, cv1 = COURT
    def slab(u0, v0, u1, v1, h, mat="roof"):
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad(mat, P(a, h), P(bb, h), P(c, h), P(d, h), u=8, v=5, normal=[0, 1, 0])
    slab(-W/2, 0, W/2, cv0, CORN - 0.25)
    slab(-W/2, cv1, IND_U, D, CORN - 0.25)
    slab(IND_U, cv1, W/2, IND_V, CORN - 0.25)
    slab(cu1, cv0, W/2, cv1, CORN - 0.25)
    slab(-W/2, cv0, cu0, cv1, CORN - 0.25)
    # attic walls inset, roof ring at 17.55 (attic concealed from street)
    for seg in [S(-16.2, 2.2, 16.2, 2.2), S(16.2, 2.2, 16.2, 36.4),
                S(16.2, 36.4, 7.4, 36.4), S(7.4, 36.4, 7.4, 45.8),
                S(7.4, 45.8, -16.2, 45.8), S(-16.2, 45.8, -16.2, 2.2)]:
        B.wall(seg[0], seg[1], 17.55, "wall", CORN - 0.25, 0)
    slab(-16.2, 2.2, 16.2, cv0, 17.55)
    slab(-16.2, cv1, 7.4, 45.8, 17.55)
    slab(7.4, cv1, 16.2, 36.4, 17.55)
    slab(cu1, cv0, 16.2, cv1, 17.55)
    slab(-16.2, cv0, cu0, cv1, 17.55)

    # --- light court inner walls (face into court) ---
    B2 = Builder([T(cu0, cv0), T(cu1, cv0), T(cu1, cv1), T(cu0, cv1)])
    B2.g = g
    court_faces = [
        (S(cu0, cv0, cu1, cv0), T(0, cv0 - 12)),    # west court wall, ref in building
        (S(cu1, cv1, cu0, cv1), T(0, cv1 + 12)),
        (S(cu1, cv0, cu1, cv1), T(cu1 + 12, (cv0 + cv1) / 2)),
        (S(cu0, cv1, cu0, cv0), T(cu0 - 12, (cv0 + cv1) / 2)),
    ]
    for seg, ref in court_faces:
        B2.c = ref
        B2.wall(seg[0], seg[1], CORN, "wall", BELT, 0)
        B2.strip(seg[0], seg[1], ENT, CORN, "trim", 0.10)
        B2.strip(seg[0], seg[1], CORN, CORN + 0.22, "trim", 0.10)
        B2.strip(seg[0], seg[1], BAL - 0.24, BAL, "trim", 0.12)
        n, Lf = B2.outward(seg[0], seg[1])
        nb = int(Lf / 1.0)
        for i in range(nb):
            B2.rect(seg[0], seg[1], (i + .5) / nb, 0.17, CORN + 0.22, BAL - 0.24,
                    mat="trim", trim=False, mullions=0)
        for i in range(4):
            t = (i + .5) / 4
            B2.rect(seg[0], seg[1], t, 1.15, 8.1, 10.9, mullions=1)
            B2.rect(seg[0], seg[1], t, 1.15, 12.3, 14.8, mullions=1)
    slab(cu0, cv0, cu1, cv1, BELT - 0.05)   # court roof over 1st storey
    for v0, v1 in [(cv0, cv0 + 3.2), (cv1 - 3.2, cv1)]:   # sawtooth skylights
        a, bb = T(cu0 + 1, v0), T(cu1 - 1, v0)
        c, d = T(cu1 - 1, v1), T(cu0 + 1, v1)
        g.quad("accent", P(a, BELT + 0.75), P(bb, BELT + 0.75),
               P(c, BELT + 0.05), P(d, BELT + 0.05), u=6, v=2)

    def keystone(seg, t, h):
        B.poly(seg[0], seg[1], t, 0.30, [(-.5, h), (.5, h), (.5, h + 0.42), (-.5, h + 0.42)],
               "trim", 0.12)
    def upper_pair(seg, t, w=1.45):
        B.rect(seg[0], seg[1], t, w, 8.05, 11.05, mullions=1)          # 2nd
        B.poly(seg[0], seg[1], t, w + 0.25, [(-.5, 11.35), (.5, 11.35),
                                             (.5, 12.05), (-.5, 12.05)], "trim", 0.08)
        B.rect(seg[0], seg[1], t, w, 12.35, 14.85, mullions=1)         # 3rd
        keystone(seg, t, 11.05); keystone(seg, t, 14.85)
    def first_win(seg, t, w=1.5):
        B.rect(seg[0], seg[1], t, w, 2.65, 6.35, mullions=1)
        keystone(seg, t, 6.35)

    # --- principal facade ---
    def tf(u): return (u + W / 2) / W
    # center pavilion projection
    pav = S(-7.6, -0.45, 7.6, -0.45)
    B.wall(pav[0], pav[1], ENT, "wall", BASE, 0)
    for seg in [S(-7.6, 0, -7.6, -0.45), S(7.6, -0.45, 7.6, 0)]:
        B.wall(seg[0], seg[1], ENT, "wall", BASE, 0)
    h = BASE + 0.3
    while h < BELT - 0.2:
        B.strip(pav[0], pav[1], h, h + 0.16, "trim", 0.07); h += 0.62
    B.strip(pav[0], pav[1], BELT, BELT + 0.35, "trim", 0.16)
    def tp(u): return (u + 7.6) / 15.2
    for u in (-5.0, 0.0, 5.0):
        B.arch(pav[0], pav[1], tp(u), 2.55, 7.75, 15.0, keystone=True)
    B.disc(pav[0], pav[1], tp(0), 0.85, 7.42, mat="trim", off=0.14, ring=True)  # eagle spandrel
    B.door(pav[0], pav[1], tp(0), w=1.9, h0=BASE, h1=4.6, double=True, transom=True)
    for u in (-5.0, 5.0):   # former doors converted to windows
        B.rect(pav[0], pav[1], tp(u), 1.7, 1.95, 6.05, mullions=1)
        keystone(pav, tp(u), 6.05)
    for u in (-15.0, -10.0, 10.0, 15.0):
        first_win(front, tf(u)); upper_pair(front, tf(u))
    for u in (-15.0, -10.0, 10.0, 15.0):
        B.rect(front[0], front[1], tf(u), 1.3, 0.28, 1.32, mullions=1)  # basement, grille
    # quoins at corners + pavilion edges
    for seg, t in [(front, tf(-18.05)), (front, tf(18.05)), (pav, tp(-7.25)), (pav, tp(7.25))]:
        hh = BELT + 0.45
        while hh < ENT - 0.5:
            B.poly(seg[0], seg[1], t, 0.72, [(-.5, hh), (.5, hh), (.5, hh + 0.55), (-.5, hh + 0.55)],
                   "trim", 0.11)
            hh += 1.4
    # entrance steps, cheek pedestals, lamp standards
    B.steps(front[0], front[1], 0.5, w=6.4, top=BASE, n=6)
    for u in (-3.6, 3.6):
        c = T(u, -1.35)
        g.box("roof", [c[0], 0.85, -c[1]], [0.8, 1.7, 0.8], yaw=yaw)
        B.column(c[0], c[1], 1.7, 3.6, r=0.06, mat="accent")
        B.disc(front[0], front[1], tf(u), 0.36, 3.85, mat="trim", off=1.42)
    # cartouche over center balustrade
    cc = T(0, -0.15)
    g.box("trim", [cc[0], BAL + 0.38, -cc[1]], [1.7, 0.95, 0.42], yaw=yaw)
    B.disc(front[0], front[1], 0.5, 0.95, BAL + 0.42, mat="wall", off=0.42, ring=True)
    g.box("trim", [cc[0], BAL + 1.02, -cc[1]], [0.55, 0.42, 0.4], yaw=yaw)

    # --- south facade (Copper St), 10 bays, pavilion arch near front ---
    for i in range(10):
        v = 3.6 + i * 4.55; t = 1 - v / D
        first_win(south, t)
        B.rect(south[0], south[1], t, 1.1, 0.35, 1.25, mullions=2)
        if i == 2:
            B.arch(south[0], south[1], t, 2.4, 7.75, 15.0, keystone=True)
        else:
            upper_pair(south, t)
    # --- north facade, 8 bays ---
    for i in range(8):
        v = 3.2 + i * 4.7; t = v / IND_V
        first_win(north, t); upper_pair(north, t)
        B.rect(north[0], north[1], t, 1.1, 0.35, 1.25, mullions=2)
    # --- rear, 8 plain bays + loading platform ---
    for i in range(8):
        u = 7.4 - i * 3.55; t = (IND_U - u) / (IND_U + W / 2)
        if i in (3, 4):
            B.rect(rear[0], rear[1], t, 1.45, 8.05, 11.05, mullions=1)
            B.rect(rear[0], rear[1], t, 1.45, 12.35, 14.85, mullions=1)
        else:
            first_win(rear, t); upper_pair(rear, t)
    pc = T(-1.8, D + 1.75)
    g.box("roof", [pc[0], 0.58, -pc[1]], [11.5, 1.16, 3.5], yaw=yaw)   # loading platform
    B.door(rear[0], rear[1], (IND_U + 1.8) / (IND_U + W / 2), w=1.8, h0=1.16, h1=3.9,
           double=True, transom=False)
    # --- indent faces, 3 bays each ---
    for seg in [ind_e, ind_n]:
        for i in range(3):
            t = (i + .5) / 3
            B.rect(seg[0], seg[1], t, 1.05, 2.8, 5.6, mullions=0)
            B.rect(seg[0], seg[1], t, 1.05, 8.3, 10.8, mullions=0)
            B.rect(seg[0], seg[1], t, 1.05, 12.6, 14.7, mullions=0)
    B.door(ind_n[0], ind_n[1], 0.5, w=1.05, h0=0.1, h1=2.5, transom=False)  # basement entry
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "U. S. Post Office", GERS, B,
                [0.54, 0.32, 0.26, 1], [0.36, 0.35, 0.34, 1], [0.15, 0.19, 0.23, 1],
                CORN, BAL + 1.23,
                "Manual bespoke from Section 7 + Photos pp.1,3,5,7,17 viewed. "
                "37.08x48.02m (121'8 x 157'7.5) 3-storey+attic, NE indent, light "
                "court with balustrade+skylights, granite basement, rusticated "
                "terra-cotta ground floor, 3-bay pavilion with tall arches, "
                "quoins, entablature with dentils, balustraded parapet, cartouche. "
                "Heights from text storeys: cornice 16.4m balustrade 17.75m "
                "cartouche 18.98m; manifest 6.5m rejected. Footprint polygon "
                "larger/merged (courthouse) - evidence form centered, facade WNW. "
                "No generator, no photo textures.",
                texture="brick")
