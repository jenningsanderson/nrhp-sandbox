#!/usr/bin/env python3
"""MANUAL bespoke, TEXT ONLY: The Coram Hotel (12000593), Libby, 1898-1910.
Photos PDF is an NPS 'Not Authorized' placeholder (fetched 2026-12-17, PNG
1924 bytes) - no nomination photos available; sculpted from the detailed
Section 7 narrative only and labeled as such. Evidence: 3-story + basement
Western Commercial wood building, L-shaped original portion + two small
additions, main facade east to California Ave, north facade to 3rd St,
cross-hipped roof (wood/asphalt shingles), asbestos-cement horizontal
cladding upper floors + vertical tongue-and-groove ground floor east/north,
east upper 6 one-over-one windows/floor, north upper 9/floor (2nd boarded),
east + north roof slopes each 3 dormers (barrel-vaulted centre flanked by
hipped dormers), south end 1 window/floor + metal fire-escape ladder,
courtyard south face 4 windows/floor with far-east arched 9-light stair
windows, courtyard west face 4 windows/floor + gable-porch door, neon
'Libby Hotel' signs east + north. Detached 2000 garage (noncontributing,
SW) NOT modeled. Footprint (OSM) L: east leg 14.3x24.3m, north leg
37.4x13.7m - matches 6-bay east / 9-bay north counts; west additions are
outside/merged in footprint (flagged, not separately modeled).
Local: a = metres west from NE corner along north facade, b = metres south
from NE corner along east facade. Eave 10.0m (3 hotel floors; ML 8.41m is
low), cross-hip ridge 13.2m.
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
 {'gersId':'b4ad8b1a-1ab3-4cd3-baf8-e9956e58ecba','version':2,
  'outline':[[-115.5527463,48.393185],[-115.5525724,48.3931285],[-115.5524266,48.3933259],[-115.5528822,48.3934742],[-115.5529644,48.3933629],[-115.5526827,48.3932712],[-115.5527463,48.393185]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "12000593", "b4ad8b1a-1ab3-4cd3-baf8-e9956e58ecba"
NE = (18.73, 1.60)
A = (-0.899, 0.438)    # west along north facade
Bb = (-0.443, -0.897)  # south along east facade
def T(a, b): return [NE[0]+a*A[0]+b*Bb[0], NE[1]+a*A[1]+b*Bb[1]]
EAVE, TOTAL = 10.0, 13.2
# L extents: east leg a 0..14.3, b 0..24.34; north leg a 0..37.45, b 0..13.72
def build():
    pts, bld = footprint(GERS); B = Builder(pts); B.c = T(9, 8); g = B.g
    def seg(a0, b0, a1, b1): return T(a0, b0), T(a1, b1)
    def box(mat, ac, bc, da, db, h0, h1):
        c = T(ac, bc); yaw = math.atan2(-A[1], A[0])
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [da, h1-h0, db], yaw=yaw)
    # perimeter walls of the L (6 faces)
    faces = {
        "E": seg(0, 24.34, 0, 0),          # east main facade (California Ave)
        "N": seg(0, 0, 37.45, 0),          # north facade (3rd St)
        "W": seg(37.45, 0, 37.45, 13.72),  # west end (additions beyond)
        "CS": seg(37.45, 13.72, 14.3, 13.72),  # courtyard south face
        "CW": seg(14.3, 13.72, 14.3, 24.34),   # courtyard west face
        "S": seg(14.3, 24.34, 0, 24.34),   # south end
    }
    for name, (a, bb) in faces.items():
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 0.7, "trim", 0.09)            # foundation
        B.strip(a, bb, EAVE-0.45, EAVE, "trim", 0.18)   # eave cornice
        if name in ("E", "N"):  # vertical tongue-and-groove ground floor (text)
            B.strip(a, bb, 0.7, 3.55, "trim", 0.045)
    def at(face_len, pos): return pos/face_len
    def upper(face, length, positions, boarded2=False):
        a, bb = faces[face]
        for p in positions:
            t = at(length, p)
            B.rect(a, bb, t, 1.05, 7.15, 9.15, mullions=0)          # 3rd floor 1/1
            if boarded2:
                B.rect(a, bb, t, 1.05, 4.15, 6.15, mat="trim", trim=False, mullions=1)
            else:
                B.rect(a, bb, t, 1.05, 4.15, 6.15, mullions=0)      # 2nd floor 1/1
    # EAST facade: 6 upper windows/floor; ground door + fixed windows + neon sign
    # positions measured from south end (face seg runs b 24.34 -> 0)
    upper("E", 24.34, [2.6+3.85*i for i in range(6)])
    a, bb = faces["E"]
    B.door(a, bb, at(24.34, 12.2), w=1.5, h0=0.25, h1=2.95, double=True, transom=True)
    B.steps(a, bb, at(24.34, 12.2), w=2.4, top=0.25, n=2)
    for p, w in [(8.2, 1.7), (10.0, 1.7), (15.6, 1.1), (17.6, 1.9)]:  # fixed/sliding (text)
        B.rect(a, bb, at(24.34, p), w, 1.15, 3.05, mullions=1)
    for p in (4.2, 6.0, 20.2, 22.0):  # enclosed original bays, plain panels
        B.rect(a, bb, at(24.34, p), 1.5, 1.15, 3.05, mat="wall", trim=False, mullions=0)
    box("accent", -0.35, 12.15, 0.18, 3.4, 3.35, 4.05)   # neon Libby Hotel sign panel
    box("trim", -0.42, 12.15, 0.06, 3.0, 3.55, 3.85)
    # NORTH facade: 9 upper/floor (2nd boarded); ground 2 fixed + 4 dh + 2 doors
    upper("N", 37.45, [2.4+4.05*i for i in range(9)], boarded2=True)
    a, bb = faces["N"]
    for p in (3.2, 6.4):      # fixed one-light, east end
        B.rect(a, bb, at(37.45, p), 1.5, 1.2, 3.05, mullions=0)
    box("accent", 3.2, -0.35, 3.2, 0.18, 3.35, 4.05)     # neon sign (text)
    box("trim", 3.2, -0.42, 2.8, 0.06, 3.55, 3.85)
    B.door(a, bb, at(37.45, 10.6), w=1.3, h0=0.3, h1=3.0, double=False, transom=False)  # 20-light
    B.steps(a, bb, at(37.45, 10.6), w=2.0, top=0.3, n=2)
    for p in (14.2, 17.2, 20.2, 23.2):  # smaller double-hung ground windows
        B.rect(a, bb, at(37.45, p), 1.0, 1.35, 2.95, mullions=0)
    B.door(a, bb, at(37.45, 27.2), w=1.3, h0=0.3, h1=3.0, double=False, transom=False)  # 15-light
    B.steps(a, bb, at(37.45, 27.2), w=2.0, top=0.3, n=2)
    for p in (31.5, 35.0):
        B.rect(a, bb, at(37.45, p), 1.0, 1.35, 2.95, mullions=0)
    # SOUTH end: 1 window/floor + fire-escape ladder east of them (text)
    a, bb = faces["S"]  # runs a 14.3 -> 0; window near a=7 (t from west)
    B.rect(a, bb, at(14.3, 7.3), 1.1, 7.15, 9.15, mullions=0)
    B.rect(a, bb, at(14.3, 7.3), 1.1, 4.15, 6.15, mullions=0)
    B.rect(a, bb, at(14.3, 7.3), 1.0, 1.3, 2.9, mullions=0)
    for da in (-0.32, 0.32):  # ladder rails east of windows (a smaller = east)
        box("accent", 5.6+da, 24.62, 0.09, 0.09, 1.5, 9.3)
    for i in range(22):
        box("accent", 5.6, 24.62, 0.72, 0.07, 1.75+i*0.35, 1.82+i*0.35)
    # COURTYARD south face: 4/floor, far-east arched 9-light stair windows
    a, bb = faces["CS"]  # runs a 37.45 -> 14.3 (west to east); length 23.15
    for i, p in enumerate([3.2, 8.6, 14.0, 19.6]):
        t = at(23.15, p)
        if i == 3:
            B.arch(a, bb, t, 1.35, 7.0, 9.35); B.arch(a, bb, t, 1.35, 4.0, 6.35)
        else:
            B.rect(a, bb, t, 1.05, 7.15, 9.15, mullions=0)
            B.rect(a, bb, t, 1.05, 4.15, 6.15, mullions=0)
        B.rect(a, bb, t, 1.0, 1.3, 2.9, mullions=0)
    B.door(a, bb, at(23.15, 11.3), w=1.15, h0=0.35, h1=2.95, double=False, transom=False)
    B.steps(a, bb, at(23.15, 11.3), w=1.9, top=0.35, n=2)
    # COURTYARD west face: 4/floor (northernmost smaller), gable-porch door
    a, bb = faces["CW"]  # runs b 13.72 -> 24.34; length 10.62
    for i, p in enumerate([1.6, 4.1, 6.6, 9.1]):
        t = at(10.62, p); w = 0.8 if i == 0 else 1.05
        B.rect(a, bb, t, w, 7.15, 9.15, mullions=0)
        B.rect(a, bb, t, w, 4.15, 6.15, mullions=0)
    B.door(a, bb, at(10.62, 5.4), w=1.15, h0=0.35, h1=2.95, double=False, transom=False)
    B.steps(a, bb, at(10.62, 5.4), w=1.9, top=0.35, n=2)
    for p in (2.4, 8.6):
        B.rect(a, bb, at(10.62, p), 1.0, 1.3, 2.9, mullions=0)
    # small gable porch over courtyard door (text)
    pc = T(15.35, 19.12)
    for db in (-0.95, 0.95):
        p = T(16.15, 19.12+db); B.column(p[0], p[1], 0.35, 3.25, r=0.09, mat="trim")
    g.quad("roof", P(T(14.15, 17.95), 3.3), P(T(16.45, 17.95), 3.3),
           P(T(16.45, 19.12), 4.15), P(T(14.15, 19.12), 4.15), u=2, v=1)
    g.quad("roof", P(T(16.45, 20.29), 3.3), P(T(14.15, 20.29), 3.3),
           P(T(14.15, 19.12), 4.15), P(T(16.45, 19.12), 4.15), u=2, v=1)
    # WEST end: plain, few windows (additions project beyond, flagged)
    a, bb = faces["W"]
    for p in (3.6, 8.6):
        B.rect(a, bb, at(13.72, p), 1.0, 7.15, 9.15, mullions=0)
        B.rect(a, bb, at(13.72, p), 1.0, 4.15, 6.15, mullions=0)
    # --- cross-hipped roof: hip over each leg, intersecting at corner ---
    def hip_rect(a0, a1, b0, b1, top, inset):
        # eave corners (overhang 0.35), ridge along longer axis
        ov = 0.35; a0 -= ov; a1 += ov; b0 -= ov; b1 += ov
        if (a1-a0) >= (b1-b0):
            bc = (b0+b1)/2; r0, r1 = a0+inset, a1-inset
            g.quad("roof", P(T(a0, b0), EAVE), P(T(a1, b0), EAVE), P(T(r1, bc), top), P(T(r0, bc), top), u=8, v=3)
            g.quad("roof", P(T(a1, b1), EAVE), P(T(a0, b1), EAVE), P(T(r0, bc), top), P(T(r1, bc), top), u=8, v=3)
            g.triangle("roof", P(T(a1, b0), EAVE), P(T(a1, b1), EAVE), P(T(r1, bc), top))
            g.triangle("roof", P(T(a0, b1), EAVE), P(T(a0, b0), EAVE), P(T(r0, bc), top))
        else:
            ac = (a0+a1)/2; r0, r1 = b0+inset, b1-inset
            g.quad("roof", P(T(a1, b0), EAVE), P(T(a1, b1), EAVE), P(T(ac, r1), top), P(T(ac, r0), top), u=6, v=3)
            g.quad("roof", P(T(a0, b1), EAVE), P(T(a0, b0), EAVE), P(T(ac, r0), top), P(T(ac, r1), top), u=6, v=3)
            g.triangle("roof", P(T(a0, b1), EAVE), P(T(a1, b1), EAVE), P(T(ac, r1), top))
            g.triangle("roof", P(T(a1, b0), EAVE), P(T(a0, b0), EAVE), P(T(ac, r0), top))
    hip_rect(0, 37.45, 0, 13.72, TOTAL, 6.9)       # north leg
    hip_rect(0, 14.3, 0, 24.34, TOTAL, 7.2)        # east leg (cross-hip)
    # dormers: 3 on north slope + 3 on east slope, barrel centre (text)
    def dormer(ac, bc, facing):
        # facing 'N': front toward b decreasing; 'E': front toward a decreasing
        if facing == "N":
            box("wall", ac, bc, 1.9, 2.4, 9.7, 12.1)
            a, bb = seg(ac-0.95, bc-1.22, ac+0.95, bc-1.22)
        else:
            box("wall", ac, bc, 2.4, 1.9, 9.7, 12.1)
            a, bb = seg(ac-1.22, bc+0.95, ac-1.22, bc-0.95)
        return a, bb
    def hipped_dormer(ac, bc, facing, boarded=False):
        a, bb = dormer(ac, bc, facing)
        # pyramid/hip cap
        if facing == "N":
            lo = [T(ac-1.15, bc-1.45), T(ac+1.15, bc-1.45), T(ac+1.15, bc+1.3), T(ac-1.15, bc+1.3)]
        else:
            lo = [T(ac-1.45, bc-1.15), T(ac-1.45, bc+1.15), T(ac+1.3, bc+1.15), T(ac+1.3, bc-1.15)]
        apex = T(ac, bc)
        for i in range(4):
            g.triangle("roof", P(lo[i], 12.1), P(lo[(i+1) % 4], 12.1), P(apex, 13.05))
        if boarded:
            B.rect(a, bb, 0.5, 1.05, 10.35, 11.9, mat="trim", trim=False, mullions=1)
        else:
            B.rect(a, bb, 0.5, 1.05, 10.35, 11.9, mullions=2)  # six-light
    def barrel_dormer(ac, bc, facing):
        a, bb = dormer(ac, bc, facing)
        # barrel vault: half-cylinder shell over dormer, axis front-back
        for i in range(6):
            t0, t1 = math.pi*i/6, math.pi*(i+1)/6
            def pt(t, depth):
                off = 1.12*math.cos(t); h = 12.05+1.0*math.sin(t)
                if facing == "N": return P(T(ac+off, bc+depth), h)
                return P(T(ac+depth, bc+off), h)
            g.quad("roof", pt(t0, -1.45), pt(t1, -1.45), pt(t1, 1.3), pt(t0, 1.3), u=1, v=1)
        B.arch(a, bb, 0.5, 1.25, 10.25, 12.65)   # rectangular + semicircular light
    # north slope dormers (centred on north leg, b~2.6 on slope)
    hipped_dormer(11.5, 2.35, "N"); barrel_dormer(18.7, 2.35, "N")
    hipped_dormer(25.9, 2.35, "N", boarded=True)   # westernmost plywood (text)
    # east slope dormers (a~2.7 on slope, centred on east leg)
    hipped_dormer(2.35, 5.2, "E"); barrel_dormer(2.35, 12.2, "E"); hipped_dormer(2.35, 19.2, "E")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Coram Hotel, The", GERS, B,
      [0.66, 0.68, 0.63, 1], [0.36, 0.33, 0.30, 1], [0.17, 0.21, 0.26, 1],
      EAVE, TOTAL,
      "Manual bespoke TEXT-ONLY (Photos PDF is NPS 'Not Authorized' placeholder). "
      "3-story L-shaped Western Commercial hotel, cross-hipped roof, barrel+hipped "
      "dormers x3 east + x3 north slopes, asbestos-cement upper / tongue-and-groove "
      "ground, exact S7 fenestration counts (east 6, north 9 boarded 2nd), arched "
      "stair windows, fire-escape ladder, neon sign panels. Eave 10.0m/ridge 13.2m "
      "(ML 8.41m low). West additions + noncontributing garage not modeled. "
      "No generator, no photo textures.", texture="clapboard")
