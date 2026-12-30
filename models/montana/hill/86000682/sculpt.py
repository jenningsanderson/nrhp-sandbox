#!/usr/bin/env python3
"""MANUAL bespoke: US Post Office and Courthouse--Havre Main (86000682).
Read nomination S7 (.cache-nrhp-text/86000682.txt) + Photos PDF pp.1,3,5
(captions 2,4,6: view to southwest / to north / to west, Mar 1984).
Evidence: three-story reinforced-concrete/steel, nine-bayed front (east)
facade faced with red brick detailed by limestone, Neo-Classical; slightly
projecting portico supported by Greek Corinthian colonnade of colossal order
(four free-standing limestone columns on pedestals, Ionic bases) rising to
parapet of second story; third story set back five feet from second-story
parapet, divided into three sections, middle section above colonnade projects
slightly, triangular-pedimented gable roof flanked by hipped roof sections,
elevator penthouse extending above north wing; hipped roof asphalt shingles
(originally metal clad), flat portions built-up tar; limestone basement wall,
granite entry platform (six inches, interior stairs), broken scroll pediment
over door, 18-light transom, lanterns flanking entry; first-floor 12-over-8
windows with carved limestone lintels/panels, outer bays semi-circular arches
with cartouche/fan motifs; second-story 6-over-6, festoon panels between
floors; limestone quoins at corners to second-story cornice; parapet
balustraded (limestone) over central colonnade, solid brick with fluted
limestone panels over flanking wings; recessed third floor three bays each
side of central portion, central three 8-over-8 topped by 5-light fan windows
in semi-circular arches, 4-light fan in pediment, limestone cornice; side
facades identical, three bays, central Palladian window, single-story rear
wing with loading platform; rear second story ten 6-over-6, third three
gabled sections. 1982 T-111 loading-platform extension at angle (not modeled,
flagged).
Photos: p.5 front - 4 columns, 9 bays, arched ground bays, quoins, balustrade,
setback third story + pediment; p.1 NE corner - north side arched bays, rear
wing, large square penthouse block above north wing; p.3 SE corner - south
side, portico, hip/gable roofs light metal.
FOOTPRINT: OSM polygon in building axes (u north along front, v west):
front v=-12.1 u[-15.7,16.6] (32.3 m, 9 bays), depth to rear v~7.3-9.1,
single-story rear wing protruding west to v~22.7 at u[-6,4]. Main block
modeled u[-15.7,16.6] x v[-12.1,8.2], rear wing u[-6,4] x v[8.2,19] +
loading platform; angled 1982 extension and exact rear jog simplified
(minor mismatch flagged).
Heights: Overture ML height 9.94 m ~ second-story parapet; modeled parapet
9.6 m, third-story cornice 12.7 m, gable ridge 14.3 m, penthouse 15.2 m
(photo proportion; placeholder total 13.14 m superseded, flagged).
Local axes: u = north (0.123,0.992), v = west (-0.992,0.123) plan metres.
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
 {'gersId':'d36ad1f3-5209-4867-ac98-26d1b9c57174','version':2,
  'outline':[[-109.6789892,48.5510948],[-109.6789353,48.5513847],[-109.6791974,48.551406],[-109.6792182,48.5512939],[-109.6793503,48.5513047],[-109.6793578,48.5512641],[-109.6794366,48.5512519],[-109.6794247,48.5512182],[-109.6793377,48.5512317],[-109.6792554,48.551225],[-109.6792753,48.5511182],[-109.6789892,48.5510948]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "86000682", "d36ad1f3-5209-4867-ac98-26d1b9c57174"
A, Bv = (0.123, 0.992), (-0.992, 0.123)
YAW = math.atan2(-A[1], A[0])
PARAPET, CORNICE3 = 9.6, 12.7
U0, U1, V0, V1 = -15.7, 16.6, -12.1, 8.2   # south, north, front(east), rear(west)

def T(u, v): return [u * A[0] + v * Bv[0], u * A[1] + v * Bv[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=YAW)
    def hip_uv(u0, u1, v0, v1, eave, top, inset):
        # hip roof over uv rectangle, ridge along u
        ru0, ru1, rv = u0 + inset, u1 - inset, (v0 + v1) / 2
        B.roof_quad("roof", (T(u0, v0), eave), (T(u1, v0), eave), (T(ru1, rv), top), (T(ru0, rv), top))
        B.roof_quad("roof", (T(u1, v1), eave), (T(u0, v1), eave), (T(ru0, rv), top), (T(ru1, rv), top))
        g.triangle("roof", P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(ru1, rv), top))
        g.triangle("roof", P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(ru0, rv), top))
    front = S(U0, V0, U1, V0); rear = S(U1, V1, U0, V1)
    north = S(U1, V0, U1, V1); south = S(U0, V1, U0, V0)
    for seg in (front, rear, north, south):
        B.wall(seg[0], seg[1], PARAPET - 0.35, "wall")
        B.strip(seg[0], seg[1], 0, 0.95, "trim", 0.08)            # limestone basement
        B.strip(seg[0], seg[1], PARAPET - 0.75, PARAPET - 0.35, "trim", 0.26)  # limestone cornice
        B.strip(seg[0], seg[1], 4.95, 5.25, "trim", 0.10)         # belt between floors
    # solid parapet wings (front) with fluted panels; balustrade over centre
    for seg in (S(U0, V0, -6.2, V0), S(6.2, V0, U1, V0), north, south):
        B.strip(seg[0], seg[1], PARAPET - 0.35, PARAPET + 0.35, "wall", 0.12)
        B.strip(seg[0], seg[1], PARAPET + 0.35, PARAPET + 0.5, "trim", 0.18)
    cen = S(-6.2, V0 - 1.3, 6.2, V0 - 1.3)
    B.strip(cen[0], cen[1], PARAPET + 0.55, PARAPET + 0.78, "trim", 0.10)
    for i in range(25):
        B.rect(cen[0], cen[1], (i + .5) / 25, 0.15, PARAPET - 0.05, PARAPET + 0.55,
               mat="trim", trim=False, mullions=0)
    # terrace floor behind parapet (third story set back 5 ft)
    box_uv("roof", U0, U1, V0, V1, PARAPET - 0.55, PARAPET - 0.35)
    # limestone quoins at front corners (alternating blocks, front + sides)
    def quoins(seg, t):
        for i in range(12):
            h0 = 1.0 + i * 0.68
            B.rect(seg[0], seg[1], t, 0.85 if i % 2 else 0.55, h0, h0 + 0.55,
                   mat="trim", trim=False, mullions=0)
    def ft(u): return (u - U0) / (U1 - U0)
    quoins(front, ft(U0 + 0.45)); quoins(front, ft(U1 - 0.45))
    quoins(south, 0.97); quoins(north, 0.03)
    # --- portico: 4 Corinthian columns, pedestals, entablature
    for u in (-4.8, -1.6, 1.6, 4.8):
        c = T(u, V0 - 1.35)
        B.column(c[0], c[1], 0.95, 8.55, r=0.42)
        box_uv("trim", u - 0.55, u + 0.55, V0 - 1.9, V0 - 0.8, 0, 0.95)
    box_uv("trim", -6.3, 6.3, V0 - 1.95, V0 + 0.1, 8.55, PARAPET - 0.35)  # entablature/frieze
    box_uv("wall", -6.3, 6.3, V0 - 2.0, V0 - 1.82, 8.85, 9.05)  # frieze shadow line
    box_uv("trim", -6.6, 6.6, V0 - 2.15, V0 - 0.9, 0, 0.35)       # granite entry platform
    # --- front 9 bays
    for u in (-14, -10.5, -7, -3.5, 3.5, 7, 10.5, 14):
        t = ft(u)
        if abs(u) < 5:                                            # flanking entry: lintel windows
            B.rect(front[0], front[1], t, 1.45, 1.5, 4.55, mullions=1)
            B.rect(front[0], front[1], t, 1.85, 4.62, 4.92, mat="trim", trim=False, mullions=0)
        else:                                                     # arched outer bays
            B.arch(front[0], front[1], t, 1.65, 1.35, 4.75, keystone=True)
        B.rect(front[0], front[1], t, 1.7, 1.02, 1.32, mat="trim", trim=False, mullions=0)
        B.rect(front[0], front[1], t, 1.4, 5.65, 8.25, mullions=1)   # second story 6/6
        B.rect(front[0], front[1], t, 1.5, 5.28, 5.58, mat="trim", trim=False, mullions=0)  # festoon panel
    # central entry: double doors, transom, pediment, lanterns
    B.poly(front[0], front[1], ft(0), 2.3, [(-.5, 0.3), (.5, 0.3), (.5, 5.1), (-.5, 5.1)], "trim", 0.055)
    B.rect(front[0], front[1], ft(0), 1.9, 0.35, 3.9, mat="accent", trim=False, mullions=1)
    B.rect(front[0], front[1], ft(0), 1.9, 4.0, 4.85, mat="accent", trim=False, mullions=3)
    g.triangle("trim", P(T(-1.5, V0 - 0.25), 5.05), P(T(1.5, V0 - 0.25), 5.05), P(T(0, V0 - 0.25), 5.75))
    B.rect(front[0], front[1], ft(0), 1.5, 5.9, 8.25, mullions=1)  # paired window over entry
    for u in (-2.6, 2.6):
        c = T(u, V0 - 0.35); g.box("accent", [c[0], 3.4, -c[1]], [0.26, 0.65, 0.26], yaw=YAW)
    # fluted panels on solid parapet wings over bays
    for u in (-14, -10.5, -7, 7, 10.5, 14):
        B.rect(front[0], front[1], ft(u), 1.3, PARAPET - 0.2, PARAPET + 0.3,
               mat="trim", trim=False, mullions=2)
    # --- side facades: 3 bays, central Palladian
    for seg, flip in ((north, False), (south, True)):
        for v in (-8.0, -1.9, 4.2):
            t = (v - V0) / (V1 - V0) if not flip else (V1 - v) / (V1 - V0)
            if v == -1.9:
                B.arch(seg[0], seg[1], t, 1.7, 1.35, 4.75, keystone=True)
                for dt in (-0.085, 0.085):
                    B.rect(seg[0], seg[1], t + dt, 0.65, 1.5, 3.9, mullions=0)
            else:
                B.arch(seg[0], seg[1], t, 1.55, 1.35, 4.75, keystone=True)
            B.rect(seg[0], seg[1], t, 1.35, 5.65, 8.25, mullions=1)
    # --- third story, set back: wings + projecting central section
    t_front = S(-14.2, -10.6, 15.1, -10.6)
    t_rear = S(15.1, 6.8, -14.2, 6.8)
    t_north = S(15.1, -10.6, 15.1, 6.8); t_south = S(-14.2, 6.8, -14.2, -10.6)
    for seg in (t_front, t_rear, t_north, t_south):
        B.wall(seg[0], seg[1], CORNICE3, "wall", PARAPET - 0.35, 0)
        B.strip(seg[0], seg[1], CORNICE3 - 0.35, CORNICE3, "trim", 0.20)
    # central projecting section + pedimented gable (ridge along v)
    c_front = S(-5.2, -11.15, 5.2, -11.15)
    B.wall(c_front[0], c_front[1], CORNICE3, "wall", PARAPET - 0.35, 0)
    B.strip(c_front[0], c_front[1], CORNICE3 - 0.35, CORNICE3, "trim", 0.22)
    g.triangle("wall", P(T(-5.2, -11.15), CORNICE3), P(T(5.2, -11.15), CORNICE3), P(T(0, -11.15), 14.3))
    B.roof_quad("roof", (T(-5.5, -11.4), CORNICE3), (T(0, -11.4), 14.35),
                (T(0, 7.0), 14.35), (T(-5.5, 7.0), CORNICE3))
    B.roof_quad("roof", (T(0, -11.4), 14.35), (T(5.5, -11.4), CORNICE3),
                (T(5.5, 7.0), CORNICE3), (T(0, 7.0), 14.35))
    B.disc(c_front[0], c_front[1], 0.5, 0.95, 13.15, mat="accent", ring=True)  # pediment fan
    for u in (-3.2, 0, 3.2):
        B.arch(c_front[0], c_front[1], (u + 5.2) / 10.4, 1.5, 10.15, 12.35)
    # third-story wing windows front + sides + rear
    def tft(u): return (u + 14.2) / 29.3
    for u in (-12.5, -9.5, -6.8, 6.8, 9.8, 12.8):
        B.rect(t_front[0], t_front[1], tft(u), 1.25, 10.6, 12.2, mullions=1)
    for seg, flip in ((t_north, False), (t_south, True)):
        for v in (-7.5, -1.9, 3.8):
            t = (v + 10.6) / 17.4 if not flip else (6.8 - v) / 17.4
            B.rect(seg[0], seg[1], t, 1.3, 10.35, 12.25, mullions=1)
    for i in range(9):
        u = -12 + i * 3.1
        B.rect(t_rear[0], t_rear[1], (15.1 - u) / 29.3, 1.3, 10.35, 12.25, mullions=1)
    # hip roofs over third-story wings (light metal in photos)
    hip_uv(-14.5, -5.0, -10.9, 7.1, CORNICE3, 14.2, inset=2.7)
    hip_uv(5.0, 15.4, -10.9, 7.1, CORNICE3, 14.2, inset=2.7)
    # elevator penthouse above north wing (photo: large square block)
    box_uv("wall", 7.0, 14.8, -0.5, 6.2, CORNICE3 - 0.2, 15.0)
    box_uv("trim", 6.8, 15.0, -0.7, 6.4, 15.0, 15.2)
    ph_f = S(7.0, -0.5, 14.8, -0.5); ph_n = S(14.8, -0.5, 14.8, 6.2)
    B.rect(ph_f[0], ph_f[1], 0.5, 1.1, 13.6, 14.7, mullions=1)
    B.rect(ph_n[0], ph_n[1], 0.5, 1.1, 13.6, 14.7, mullions=1)
    # --- rear main facade upper windows + rear single-story wing
    for i in range(10):
        u = -13.5 + i * 3.0
        B.rect(rear[0], rear[1], (U1 - u) / (U1 - U0), 1.35, 5.65, 8.25, mullions=1)
    wing_h = 4.6
    w_rear = S(4.0, 19.0, -6.0, 19.0); w_n = S(4.0, V1, 4.0, 19.0); w_s = S(-6.0, 19.0, -6.0, V1)
    for seg in (w_rear, w_n, w_s):
        B.wall(seg[0], seg[1], wing_h, "wall")
        B.strip(seg[0], seg[1], wing_h - 0.3, wing_h, "trim", 0.16)   # limestone coping
        B.strip(seg[0], seg[1], 0, 0.8, "trim", 0.07)
    box_uv("roof", -6.0, 4.0, V1, 19.0, wing_h - 0.18, wing_h - 0.02)
    for seg, ts in ((w_n, (0.35, 0.7)), (w_s, (0.35, 0.7))):
        for t in ts:
            B.rect(seg[0], seg[1], t, 1.4, 1.5, 3.9, mullions=1)
    B.door(w_rear[0], w_rear[1], 0.5, w=2.2, h0=1.0, h1=3.8, double=True, transom=True)
    for t in (0.18, 0.82):
        B.rect(w_rear[0], w_rear[1], t, 1.4, 1.5, 3.9, mullions=1)
    box_uv("trim", -3.2, 2.2, 19.0, 21.2, 0, 1.0)                 # loading platform
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "US Post Office and Courthouse--Havre Main", GERS, B,
        [0.56, 0.29, 0.21, 1], [0.60, 0.62, 0.60, 1], [0.16, 0.20, 0.24, 1],
        PARAPET + 0.5, 15.2,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Red brick + limestone "
        "Neo-Classical, 9-bay front, 4-column Corinthian portico to balustraded "
        "second-story parapet 10.1m, quoins, arched ground bays; setback third "
        "story with pedimented gable centre (ridge 14.3m) flanked by light "
        "hipped roofs, elevator penthouse 15.2m over north wing (photos); "
        "single-story rear wing + loading platform. OSM footprint rooted; "
        "angled 1982 platform extension omitted. No generator, no photo "
        "textures.", texture="brick")
