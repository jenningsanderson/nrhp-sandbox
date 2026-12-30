#!/usr/bin/env python3
"""MANUAL bespoke: Rundle Building, Glasgow (06001092), 1915-era.
Read S7 + Photos pp.1,3,5 (p.1 NE corner street view, p.3 south/alley
elevation with fire escape + painted Glasgow Courier sign, p.5 interior
pressed-tin ceiling - not modeled). Evidence: rectangular brick three-story
Western Commercial, colorful terra cotta tile work, raised brick arches,
coped shaped parapet walls (Spanish Mission Revival), enframed two-part
commercial block, flat roof, street-level mid-century aluminum storefronts,
2nd-story single wood 1-over-1 windows with terra-cotta sills, 3rd-story
8-light upper sash; two facades north+east, emphasis NE corner with angled
45-degree entry bay, end bays project slightly and terminate in high shaped
parapets with slender raised arch + terra cotta keystone + tiled panels
below 2nd-story and above 3rd-story windows; enameled metal panels wrap
ground floor north/east thirds, flat canopy shades corner + eastern third
of north elevation; north elevation 10 storefront plate-glass + 10 window
openings each upper floor; east elevation 15 window openings each upper
floor, centered double-door entry + 3 more entries south; west against
2-story neighbour, no fenestration above it; south alley elevation unpainted
concrete, painted sign, metal fire escape roof-to-ground, 2 service entries,
4 plywood-covered ground openings, 9 windows each upper floor, brick
chimney ground-to-above-roofline behind boiler room, south wall runs ~60ft
then north ~25ft then west ~30ft (cul-de-sac notch in footprint).
Building announced 90x130ft. Footprint polygon (36.9m east edge, 24.1m
north edge, chamfered NE corner, SW notch) fits tolerably - slightly
under 90x130ft, used as-is. Height: Overture 10.11m adopted as parapet;
shaped crests to 11.15m by photo proportion.
Polygon pts index: 0-1 east facade, 1-2 corner chamfer, 2-3 north facade,
3..10 west/notch, 10-11 south alley, 11-0 east lower.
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
 {'gersId':'13753afb-59fe-40a0-aa4f-79f8a882bdc7','version':2,
  'outline':[[-106.6371454,48.1937837],[-106.6370351,48.1939257],[-106.6370492,48.1939583],[-106.6373398,48.1940586],[-106.6374478,48.1939196],[-106.6373731,48.1938938],[-106.6373854,48.1938779],[-106.6374568,48.1939026],[-106.6375279,48.1938111],[-106.6374523,48.193785],[-106.6375077,48.1937137],[-106.6372649,48.1936298],[-106.6371454,48.1937837]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "06001092", "13753afb-59fe-40a0-aa4f-79f8a882bdc7"
PARAPET, TOTAL = 9.85, 11.15

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    n = len(pts)
    edges = [(pts[i], pts[(i + 1) % n]) for i in range(n)]
    east = (pts[11], pts[1])       # long facade (through pt0)
    north = (pts[2], pts[3])
    corner = (pts[1], pts[2])
    south = (pts[10], pts[11])
    for a, bb in edges:
        B.wall(a, bb, PARAPET, "wall")
    # flat roof behind parapet
    cen = [sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n]
    for a, bb in edges:
        g.triangle("roof", P(cen, PARAPET - 0.5), P(a, PARAPET - 0.5), P(bb, PARAPET - 0.5))
    street = [east, north, corner]
    for seg in street:
        B.strip(seg[0], seg[1], 0, 3.45, "trim", 0.07)        # enameled ground panels
        B.strip(seg[0], seg[1], 3.45, 3.82, "trim", 0.14)     # belt above storefront
        B.strip(seg[0], seg[1], 6.32, 6.58, "trim", 0.10)     # floor belt course
        B.strip(seg[0], seg[1], 9.28, PARAPET, "wall", 0.15)  # parapet coping band
    def upper(seg, count, arch_ends=True):
        for i in range(count):
            t = (i + 0.5) / count
            B.rect(seg[0], seg[1], t, 1.05, 4.25, 6.15, mat="roof", mullions=0)
            B.rect(seg[0], seg[1], t, 1.05, 6.95, 8.85, mat="roof", mullions=1)
            # terra cotta tile panels below 2nd + above 3rd windows
            B.rect(seg[0], seg[1], t, 0.8, 3.88, 4.18, mat="accent", trim=False, mullions=0)
            B.rect(seg[0], seg[1], t, 0.8, 8.92, 9.25, mat="accent", trim=False, mullions=0)
        if arch_ends:  # raised brick arches over end-bay top windows
            for t in (0.5 / count, 1 - 0.5 / count):
                B.arch(seg[0], seg[1], t, 1.35, 6.9, 9.45, mat="accent")
                B.rect(seg[0], seg[1], t, 1.05, 6.95, 8.85, mat="roof", mullions=1)
                B.rect(seg[0], seg[1], t, 0.3, 9.35, 9.72, mat="accent", trim=False, mullions=0)
    upper(east, 15)    # text: 15 openings each upper floor
    upper(north, 10)   # text: 10 openings each upper floor
    # corner bay: single windows in raised arch both upper floors
    B.rect(corner[0], corner[1], 0.5, 1.0, 4.25, 6.15, mat="roof", mullions=0)
    B.arch(corner[0], corner[1], 0.5, 1.05, 6.95, 9.05, mat="roof", keystone=True)
    B.rect(corner[0], corner[1], 0.5, 0.85, 3.88, 4.18, mat="accent", trim=False, mullions=0)
    # shaped parapet crests: corner (highest) + far end bays of each facade
    def crest(seg, t, w, h):
        B.poly(seg[0], seg[1], t, w,
               [(-0.5, PARAPET - 0.05), (0.5, PARAPET - 0.05), (0.5, h - 0.55),
                (0.30, h - 0.55), (0.24, h), (-0.24, h), (-0.30, h - 0.55),
                (-0.5, h - 0.55)], "wall", 0.13)
        B.disc(seg[0], seg[1], t, 0.55, h - 0.62, "accent", 0.17, ring=True)
    crest(corner, 0.5, 3.4, TOTAL)
    crest(east, 0.5 / 15, 2.6, 10.75)
    crest(north, 1 - 0.5 / 10, 2.6, 10.75)
    # storefronts: north 10 plate-glass, east plate glass + entries, corner door
    for i in range(10):
        B.rect(north[0], north[1], (i + 0.5) / 10, 1.55, 0.45, 3.05, mat="roof", mullions=0)
    for i in range(13):
        t = (i + 0.5) / 14
        if abs(t - 0.5) < 0.05:
            continue
        B.rect(east[0], east[1], t, 1.7, 0.45, 3.05, mat="roof", mullions=0)
    B.door(east[0], east[1], 0.5, w=1.9, h0=0.1, h1=3.0, double=True, transom=False)
    for t in (0.72, 0.82, 0.93):
        B.door(east[0], east[1], t, w=1.05, h0=0.1, h1=2.85, transom=False)
    B.door(corner[0], corner[1], 0.5, w=1.35, h0=0.1, h1=3.0, double=True, transom=False)
    B.rect(corner[0], corner[1], 0.5, 1.25, 0.15, 2.95, mat="roof", trim=False, mullions=1)
    # flat canopy: corner + eastern third of north + corner end of east
    def canopy(seg, t0, t1):
        nn, L = B.outward(seg[0], seg[1])
        a = [seg[0][0] + (seg[1][0] - seg[0][0]) * t0, seg[0][1] + (seg[1][1] - seg[0][1]) * t0]
        bb = [seg[0][0] + (seg[1][0] - seg[0][0]) * t1, seg[0][1] + (seg[1][1] - seg[0][1]) * t1]
        g.quad("trim", P([a[0]+nn[0]*0.08, a[1]+nn[1]*0.08], 3.42),
               P([bb[0]+nn[0]*0.08, bb[1]+nn[1]*0.08], 3.42),
               P([bb[0]+nn[0]*1.25, bb[1]+nn[1]*1.25], 3.32),
               P([a[0]+nn[0]*1.25, a[1]+nn[1]*1.25], 3.32), u=4, v=1, normal=[0, 1, 0])
    canopy(corner, 0, 1); canopy(north, 0, 0.36); canopy(east, 0.86, 1.0)
    # south alley elevation: concrete overlay, windows, sign, fire escape
    B.wall(south[0], south[1], PARAPET, "trim", off=0.05)
    for i in range(7):
        t = (i + 0.5) / 7
        B.rect(south[0], south[1], t, 1.0, 4.3, 6.1, mat="roof", mullions=0)
        B.rect(south[0], south[1], t, 1.0, 7.0, 8.8, mat="roof", mullions=0)
    for t in (0.18, 0.42, 0.66, 0.88):  # plywood-covered ground openings
        B.rect(south[0], south[1], t, 1.25, 0.5, 2.9, mat="accent", trim=False, mullions=0)
    for t in (0.30, 0.78):
        B.door(south[0], south[1], t, w=1.05, h0=0.1, h1=2.7, transom=False)
    B.rect(south[0], south[1], 0.86, 4.6, 7.1, 9.55, mat="wall", trim=False, mullions=0)  # painted sign field
    # fire escape: 2 platforms + diagonal stair runs (accent iron)
    nn, L = B.outward(south[0], south[1])
    def fe_box(t, off, w, h0, h1):
        cx = south[0][0] + (south[1][0] - south[0][0]) * t + nn[0] * off
        cy = south[0][1] + (south[1][1] - south[0][1]) * t + nn[1] * off
        yaw = math.atan2(-(south[1][1] - south[0][1]), south[1][0] - south[0][0])
        g.box("roof", [cx, (h0 + h1) / 2, -cy], [w, h1 - h0, 0.95], yaw=yaw)
    fe_box(0.60, 0.62, 5.2, 6.55, 6.72); fe_box(0.60, 0.62, 5.2, 3.85, 4.02)
    fe_box(0.60, 1.05, 5.2, 7.55, 7.65); fe_box(0.60, 1.05, 5.2, 4.85, 4.95)
    for i in range(7):
        fe_box(0.60 + (i - 3) * 0.028, 0.62, 0.85, 6.35 - i * 0.36, 6.48 - i * 0.36)
        fe_box(0.60 + (i - 3) * 0.028, 0.62, 0.85, 3.65 - i * 0.5, 3.78 - i * 0.5)
    # west / notch walls: plain, few windows above neighbour; brick chimney
    for idx in (3, 7, 8, 9):
        a, bb = edges[idx]
        segL = math.hypot(bb[0]-a[0], bb[1]-a[1])
        cnt = max(1, int(segL // 4.5))
        for i in range(cnt):
            t = (i + 0.5) / cnt
            B.rect(a, bb, t, 0.95, 7.0, 8.8, mat="roof", mullions=0)
            if idx != 3:
                B.rect(a, bb, t, 0.95, 4.3, 6.1, mat="roof", mullions=0)
    ch = pts[9]
    g.box("wall", [ch[0] + 0.4, 5.4, -(ch[1] - 0.4)], [1.05, 10.8, 1.05])
    g.box("trim", [ch[0] + 0.4, 10.85, -(ch[1] - 0.4)], [1.3, 0.22, 1.3])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Rundle Building", GERS, B,
        [0.52, 0.33, 0.26, 1], [0.17, 0.20, 0.24, 1], [0.30, 0.52, 0.50, 1],
        PARAPET, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. 3-story brick Western "
        "Commercial, flat roof behind shaped/coped parapets (parapet 9.85m from "
        "Overture 10.11m, crests 11.15m), chamfered NE corner entry bay, terra "
        "cotta tile panels, raised arches at end/corner bays, east 15 + north 10 "
        "upper windows/floor per text, enameled storefronts + canopy, south "
        "concrete alley wall with fire escape + sign field + chimney. Footprint "
        "polygon used as-is (slightly under announced 90x130ft). No generator, "
        "no photo textures.", texture="brick")
