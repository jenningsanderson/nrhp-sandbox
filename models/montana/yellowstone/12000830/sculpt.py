#!/usr/bin/env python3
"""MANUAL bespoke: Garfield School (12000830), Billings, 1920/1934/1948, Chandler Cohagen.
Read nomination S7 (full narrative) + Photos PDF pp.1-13 all viewed.
Evidence: two-story plus daylit basement brick masonry, ~60,000 sq ft, L-shaped
plan, flat roof concealed by parapet, terracotta ornament, Simple Neo-Classical
Revival. West wing = 1920 + 1934 north/south additions; 1948 long rectangular
addition along north edge with gymnasium at east. West facade: three fenestrated
bays separated by two main entrances flanking central bay; central bay stepped
parapet with decorative terracotta, recessed terracotta niche with urn/scroll
above 2nd-story windows; 11 first-floor openings, ganged windows flanked by
singles, brick pilasters, terracotta sills, brick lintels; strong terracotta
stringcourse above 2nd windows + projecting band at 2nd sills; decorative
terracotta tiles between floors; entrances paired doors, terracotta frame,
scrolling pediment. Windows now aluminum, opaque panel top 2/3, vision glass
bottom 1/3 (photo: beige panels). East elevation 18 openings, central 2-story
projection (former corridor, now main entrance, ramp/stair), two square brick
chimneys. 1948 north: 4ft rubbed concrete base, west half 8+8 large 12-lite
steel-sash openings, east gym half six 36-lite 12ft-tall steel windows on
continuous terracotta sill, stringcourses maintained, recessed 1-story gym
entrance at east end. South/east 1948 elevations plainer, blank gym walls.
Footprint: Overture polygon is the whole L complex on Billings' rotated grid
(edges at 34/124 deg); in local frame u=NE, v=NW it decomposes cleanly into
west wing u[-26.5,-9.4] v[-49,26] + west projection + 1948 north wing
u[-19,43] v[8,26] + recessed east gym block u[43,52] v[8,21] + central-east
and south-of-1948 projections. Model follows those masses; minor projections
at south end simplified. Height: Overture ML 6.88m rejected (2 stories +
daylit basement + parapet); parapet 9.6m, stepped centre 11.0m, chimneys
14.2m by photo proportion, flagged.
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
 {'gersId':'521f7b4c-dd79-4bcf-a1a4-7da34df60286','version':2,
  'outline':[[-108.5084176,45.7761115],[-108.5083578,45.7761394],[-108.5087944,45.7765939],[-108.5086488,45.776662],[-108.5086071,45.7766186],[-108.5084027,45.7767141],[-108.5084365,45.7767492],[-108.5081314,45.7768918],[-108.5082217,45.7769858],[-108.5083105,45.7769442],[-108.5083487,45.776984],[-108.5090137,45.7766732],[-108.5089745,45.7766324],[-108.5090033,45.776619],[-108.5089119,45.7765239],[-108.5090198,45.7764735],[-108.5089612,45.7764126],[-108.5089108,45.7764361],[-108.5086113,45.7761244],[-108.5086316,45.7761149],[-108.5085769,45.776058],[-108.5084315,45.776126],[-108.5084176,45.7761115]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "12000830", "521f7b4c-dd79-4bcf-a1a4-7da34df60286"
EU = (math.cos(math.radians(33.5)), math.sin(math.radians(33.5)))   # NE
EV = (-math.sin(math.radians(33.5)), math.cos(math.radians(33.5)))  # NW
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET = 9.6

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    B.c = tuple(T(-5, 0))
    def mass(u0, u1, v0, v1, h=PARAPET, bands=True):
        faces = [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]
        for seg in faces:
            B.wall(seg[0], seg[1], h, "wall")
            B.strip(seg[0], seg[1], 0, 1.05, "trim", 0.07)       # concrete/rubbed base
            if bands:
                B.strip(seg[0], seg[1], 5.12, 5.34, "trim", 0.12)  # 2nd-sill band
                B.strip(seg[0], seg[1], 8.52, 8.78, "trim", 0.14)  # stringcourse
            B.strip(seg[0], seg[1], h - 0.28, h, "trim", 0.13)     # terracotta coping
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad("roof", P(a, h - 0.32), P(bb, h - 0.32), P(c, h - 0.32), P(d, h - 0.32),
               u=6, v=6, normal=[0, 1, 0])
        return faces
    A = mass(-26.5, -9.4, -49, 26.2)          # west wing 1920/34
    Bp = mass(-31.3, -26.4, -0.2, 7.9)        # west projection
    C = mass(-19, 43.3, 8.3, 26.2, 9.45)      # 1948 north wing incl gym west
    D = mass(43.2, 51.7, 8.4, 20.9, 9.45)     # east gym block, recessed north
    G = mass(-9.5, 4.3, 3.6, 9.4)             # central-east projection
    H = mass(4.3, 23.3, 3.7, 8.4, 9.45)       # south-of-1948 projection
    J = mass(-28, -14.4, -49.4, -41.8)        # south-end step
    # 1-story gym entrance projection, east end (photo p.9)
    E = mass(49.5, 53.6, 11.5, 19.5, 4.3, bands=False)
    def win(seg, t, w=2.2, h0=1.75, h1=4.55, opaque=True, mullions=1):
        B.rect(seg[0], seg[1], t, w, h0, h1, mullions=mullions)
        if opaque:  # beige opaque panel top 2/3 (1970s windows, photo)
            B.rect(seg[0], seg[1], t, w - 0.12, h0 + (h1 - h0) * 0.36, h1 - 0.06,
                   mat="trim", trim=False, mullions=0)
    def win2(seg, t, w=2.2):
        win(seg, t, w, 1.75, 4.55); win(seg, t, w, 5.4, 8.25)
        # terracotta tile between floors
        B.disc(seg[0], seg[1], t, 0.34, 4.92, "trim", 0.10, seg=4)
    # ---- west facade (A west face: u=-26.5, v -49..26; t along v) ----
    west = S(-26.5, -49, -26.5, 26.2)
    def vt(v): return (v + 49) / 75.2
    for v in (-40, -34, -28.5, -18.5, -9.5, 10.5, 16.5, 22):
        win2(west, vt(v), 2.6)
    for v in (-25.5, -2.5):   # single openings flanking entrances
        win2(west, vt(v), 1.25)
    # west projection face windows
    bwest = S(-31.3, -0.2, -31.3, 7.9)
    win2(bwest, 0.5, 2.8)
    jwest = S(-28, -49.4, -28, -41.8)
    win2(jwest, 0.5, 2.6)
    # two main entrances flanking central bay, terracotta pediments, red doors
    for v in (-22, -6):
        B.rect(west[0], west[1], vt(v), 2.3, 0.15, 3.85, mat="trim", trim=False, mullions=0)
        B.rect(west[0], west[1], vt(v), 1.9, 0.2, 3.3, mat="accent", trim=False, mullions=1)
        B.poly(west[0], west[1], vt(v), 2.7, [(-.5, 3.9), (.5, 3.9), (0, 4.55)], "trim", 0.12)
        win(west, vt(v), 1.9, 5.4, 8.25)
        B.steps(west[0], west[1], vt(v), w=2.6, top=0.35, n=2)
    # stepped parapet + niche over central bay (v=-14)
    for dv, w, h in [(0, 7.0, 10.35), (0, 4.6, 10.9), (0, 2.4, 11.45)]:
        seg = S(-27.15, -14 - w / 2, -27.15, -14 + w / 2)
        B.wall(seg[0], seg[1], h, "wall", PARAPET - 0.1, 0)
        B.strip(seg[0], seg[1], h - 0.18, h, "trim", 0.06)
        for vv in (-14 - w / 2, -14 + w / 2):
            rseg = S(-27.15, vv, -26.4, vv)
            B.wall(rseg[0], rseg[1], h, "wall", PARAPET - 0.1, 0)
    B.rect(west[0], west[1], vt(-14), 0.95, 8.75, 10.35, mat="trim", trim=False, mullions=0)
    B.disc(west[0], west[1], vt(-14), 0.55, 9.75, "accent", 0.12, seg=10)  # urn niche
    # basement windows west
    for v in range(-44, 25, 8):
        B.rect(west[0], west[1], vt(v), 1.1, 0.25, 0.95, mullions=0)
    # ---- east facade of west wing (u=-9.4, v -49..3.6) ----
    east = S(-9.4, -49, -9.4, 3.6)
    for i in range(8):
        win2(east, (i + 0.5) / 8, 2.7)
    # central-east projection east face = now main entrance
    geast = S(4.3, 3.6, 4.3, 9.4)
    B.door(geast[0], geast[1], 0.5, w=1.9, h0=0.35, h1=3.2, double=True, transom=True)
    win(geast, 0.5, 2.4, 5.4, 8.25)
    B.steps(geast[0], geast[1], 0.5, w=3.0, top=0.35, n=2)
    # ---- south end (v=-49) ----
    south = S(-26.5, -49, -9.4, -49)
    for t in (0.22, 0.5, 0.78):
        win2(south, t, 2.4)
    # ---- 1948 north facade (v=26.2, u -19..43.3) ----
    north = S(43.3, 26.2, -19, 26.2)   # t: u = 43.3 - t*62.3
    def ut(u): return (43.3 - u) / 62.3
    for i in range(8):   # west half 8+8 12-lite steel sash
        u = -14.5 + i * 4.35
        for h0, h1 in [(1.8, 4.5), (5.35, 8.05)]:
            B.rect(north[0], north[1], ut(u), 2.5, h0, h1, mullions=2)
            B.rect(north[0], north[1], ut(u), 2.5, (h0 + h1) / 2 - 0.04, (h0 + h1) / 2 + 0.04,
                   mat="trim", trim=False, mullions=0)
    B.door(north[0], north[1], ut(20.5), w=1.15, h0=0.2, h1=2.85, transom=True)
    B.rect(north[0], north[1], ut(20.5), 1.0, 5.6, 7.6, mullions=1)  # 6-lite above entry
    for i in range(6):   # gym: six 36-lite 12ft windows
        u = 26.5 + i * 2.85
        B.rect(north[0], north[1], ut(u), 2.05, 2.15, 7.75, mullions=2)
        for hh in (3.9, 5.8):
            B.rect(north[0], north[1], ut(u), 2.05, hh, hh + 0.09, mat="trim", trim=False, mullions=0)
    B.strip(north[0], north[1], 1.95, 2.18, "trim", 0.16)  # continuous gym sill
    # recessed east gym north face + entrance doors (p.9)
    dnorth = S(51.7, 20.9, 43.2, 20.9)
    B.rect(dnorth[0], dnorth[1], 0.5, 2.2, 2.2, 7.4, mullions=2)
    eeast = S(53.6, 11.5, 53.6, 19.5)
    B.rect(eeast[0], eeast[1], 0.5, 3.4, 0.2, 3.6, mat="accent", trim=False, mullions=2)
    B.steps(eeast[0], eeast[1], 0.5, w=3.8, top=0.3, n=2)
    # ---- south faces of 1948 (courtyard side): plainer ----
    hsouth = S(4.3, 3.7, 23.3, 3.7)
    for t in (0.2, 0.45, 0.7):
        B.rect(hsouth[0], hsouth[1], t, 1.7, 1.8, 4.3, mullions=1)
        B.rect(hsouth[0], hsouth[1], t, 1.7, 5.4, 7.9, mullions=1)
    B.door(hsouth[0], hsouth[1], 0.9, w=1.05, h0=0.2, h1=2.7, transom=False)
    csouth = S(23.3, 8.3, 43.3, 8.3)   # blank gym south wall, band only
    B.strip(csouth[0], csouth[1], 6.9, 7.15, "trim", 0.14)
    # north end of west wing / 1934 north face windows (v=26.2 west part already
    # covered by 1948 north windows west half - shared plane, no double count)
    # ---- chimneys: square brick, tall (photos pp.5,10) ----
    for u, v in [(1.5, 8.2), (-13.5, 23.5)]:
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("wall", [c[0], 11.4, -c[1]], [1.25, 5.6, 1.25], yaw=yaw)
        g.box("trim", [c[0], 14.25, -c[1]], [1.5, 0.22, 1.5], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Garfield School", GERS, B,
        [0.56, 0.33, 0.26, 1], [0.37, 0.35, 0.33, 1], [0.17, 0.21, 0.26, 1],
        PARAPET, 14.36,
        "Manual bespoke from S7+Photos pp.1-13 viewed. L-shaped 2-story+daylit-basement brick school: 1920/34 west wing w/ stepped-parapet central bay, terracotta niche, twin pedimented entrances, terracotta stringcourses/tiles, opaque-panel windows; 1948 north wing 12-lite steel sash + six tall gym windows, recessed east gym entrance; central-east projection entrance; two square chimneys. Footprint polygon is whole complex on rotated grid, masses follow it. Parapet 9.6m/chimneys 14.36m by photo proportion; Overture ML 6.88m rejected (flagged). No generator, no photo textures.",
        texture="brick")
