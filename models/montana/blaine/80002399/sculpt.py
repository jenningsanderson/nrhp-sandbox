#!/usr/bin/env python3
"""MANUAL bespoke: Lohman Block (80002399), Chinook, 1900/1910.
Read S7 + Photos pp.1,3,5,7,9,11,13,15 (captions even pp.).
Evidence: two-storey brick masonry, partial basement, built-up roof;
front (east, Indiana St) 118 ft, south side (Third St) 140 ft with rear
50 ft only one storey; northern portion 1900 56x90 ft, southern 1910
62x90 ft; two-foot parapet, walls total 28 ft (8.53 m, Overture ML
height 8.49 m agrees); east second storey window balconies (caption
p.4: three balconies; text says two balconies of three double-hung
windows in cathedral arches -- photos show three projecting oriel
balconies in the 1900 north half, diamond panels below, 4 round arches
between, A.S. LOHMAN-1900 panel; 1910 south half 5 round arches,
A.S. LOHMAN-1910 panel); south wall ten double-hung windows in brick
arches, five horizontal metal trim strips continuing to front; ground
storefronts (some altered late-1940s) plate glass, diamond-pattern
transom bands, awning; rear exterior enclosed porch/balcony access;
one-storey SW office wing (p.7 south face white cornice + storefront,
p.11 west face two grid windows + door); tall chimney at SW of main
block (p.7). Stone foundation.
FOOTPRINT FLAG: ML polygon is the 118x90 ft two-storey main block only
(east edge 35.6 m, south 27.0 m) with a west bump = rear access
projection; it OMITS the documented/photographed one-storey SW wing
extending ~50 ft west along Third St. Wing modeled from text+photos
(15.2 m west, 12.8 m wide from ground-floor area arithmetic), flagged.
Plan x=east y=north, footprint centroid origin.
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
from manual_lib import footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'19923fd9-e1f1-41fd-8632-b2a1020bd13d','version':4,
  'outline':[[-109.2312216,48.5931125],[-109.2312369,48.5929945],[-109.2308721,48.5929737],[-109.2308305,48.5932942],[-109.2312045,48.5933155],[-109.2312123,48.5932556],[-109.2312722,48.5932591],[-109.2312793,48.5932045],[-109.2312367,48.593202],[-109.2312482,48.593114],[-109.2312216,48.5931125]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder

REF, GERS = "80002399", "19923fd9-e1f1-41fd-8632-b2a1020bd13d"
PARAPET = 8.53  # 28 ft incl. 2 ft parapet, per nomination

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    SE, NE, NW, SW = pts[2], pts[3], pts[4], pts[1]
    C = [0.0, -1.0]  # ref centre for outward normals
    east, south, north, west = (SE, NE), (SW, SE), (NE, NW), (NW, SW)
    # --- main two-storey block walls ---
    for a, b in (east, south, north, west):
        B.wall(a, b, PARAPET, "wall", 0, 0, C)
        B.strip(a, b, 0, 0.5, "trim", 0.06, C)          # stone foundation
    B.roof_slab([SE, NE, NW, SW], 7.95, "roof")
    # five horizontal metal trim strips, east + south (text); plainer N/W
    for a, b in (east, south):
        for h0, h1, off in [(4.02, 4.38, 0.20), (4.52, 4.68, 0.12),
                            (7.38, 7.56, 0.12), (7.92, 8.14, 0.22),
                            (8.38, PARAPET, 0.14)]:
            B.strip(a, b, h0, h1, "trim", off, C)
    for a, b in (north, west):
        B.strip(a, b, 7.92, 8.14, "trim", 0.16, C)
        B.strip(a, b, 4.02, 4.30, "trim", 0.12, C)
    # name/date panels (geometry panel; lettering not modeled)
    for t in (0.25, 0.72):
        B.rect(east[0], east[1], t, 4.6, 7.60, 7.94, "accent", 0.10, C)
        B.rect(east[0], east[1], t, 4.3, 7.66, 7.88, "trim", 0.13, C)
    # --- east upper: 1910 south half, 5 round arches ---
    for t in (0.055, 0.145, 0.235, 0.325, 0.415):
        B.arch(east[0], east[1], t, 1.15, 4.85, 7.30, ref=C, mullion=True)
    # 1900 north half: 4 round arches between oriel balconies
    for t in (0.665, 0.725, 0.785, 0.845):
        B.arch(east[0], east[1], t, 0.95, 4.95, 7.25, ref=C, mullion=True)
    # three projecting oriel window-balconies (photos pp.3,9,13)
    n_e, L_e = B.outward(east[0], east[1], C)
    yaw_e = math.atan2(-(east[1][1] - east[0][1]) / L_e, (east[1][0] - east[0][0]) / L_e)
    for t in (0.555, 0.755, 0.945):
        cx = east[0][0] + (east[1][0] - east[0][0]) * t + n_e[0] * 0.42
        cy = east[0][1] + (east[1][1] - east[0][1]) * t + n_e[1] * 0.42
        g.box("wall", [cx, 6.05, -cy], [3.7, 3.2, 1.0], yaw=yaw_e)       # oriel body 4.5-7.6
        g.box("trim", [cx + n_e[0] * 0.06, 7.68, -(cy + n_e[1] * 0.06)],
              [4.0, 0.24, 1.18], yaw=yaw_e)                                # cap cornice
        g.box("trim", [cx - n_e[0] * 0.10, 4.42, -(cy - n_e[1] * 0.10)],
              [2.6, 0.28, 0.62], yaw=yaw_e)                               # corbel base
        # front face segment, offset out, three cathedral-arch windows
        a2 = [east[0][0] + n_e[0] * 0.94, east[0][1] + n_e[1] * 0.94]
        b2 = [east[1][0] + n_e[0] * 0.94, east[1][1] + n_e[1] * 0.94]
        for dt in (-1.18, 0.0, 1.18):
            B.arch(a2, b2, t + dt / L_e, 0.88, 5.05, 7.35, ref=C, mullion=False)
        # diamond panel below oriel front
        B.rect(a2, b2, t, 2.9, 4.58, 4.98, "accent", 0.02, C)
        for dt in (-0.95, 0.0, 0.95):
            B.disc(a2, b2, t + dt / L_e, 0.34, 4.78, "trim", 0.05, seg=4, ref=C)
    # --- east ground storefronts: plate glass + diamond transom band ---
    for t in (0.09, 0.25, 0.41, 0.59, 0.75, 0.91):
        B.window(east[0], east[1], t, 3.6, 0.65, 2.95, mullions=1, ref=C)
        B.rect(east[0], east[1], t, 3.6, 3.08, 3.95, "accent", 0.07, C)
        for dt in (-1.2, 0.0, 1.2):
            B.disc(east[0], east[1], t + dt / L_e, 0.42, 3.52, "trim", 0.10, seg=4, ref=C)
    for t in (0.17, 0.50, 0.83):
        B.door(east[0], east[1], t, w=1.25, h0=0.12, h1=2.85, ref=C, transom_h=0.5)
    # awning over central storefronts (photo p.9)
    a_aw = [east[0][0] + (east[1][0] - east[0][0]) * 0.44, east[0][1] + (east[1][1] - east[0][1]) * 0.44]
    b_aw = [east[0][0] + (east[1][0] - east[0][0]) * 0.66, east[0][1] + (east[1][1] - east[0][1]) * 0.66]
    g.quad("accent", P(a_aw, 3.55), P(b_aw, 3.55),
           P([b_aw[0] + n_e[0] * 1.7, b_aw[1] + n_e[1] * 1.7], 3.05),
           P([a_aw[0] + n_e[0] * 1.7, a_aw[1] + n_e[1] * 1.7], 3.05), u=4, v=1)
    # --- south upper: ten brick-arch windows (text) ---
    for i in range(10):
        B.arch(south[0], south[1], 0.06 + i * 0.098, 0.95, 4.85, 7.30, ref=C, mullion=True)
    # south ground: storefronts + doors (Senior Citizens side, p.7)
    for t in (0.18, 0.45, 0.72):
        B.window(south[0], south[1], t, 3.4, 0.65, 2.95, mullions=1, ref=C)
        B.rect(south[0], south[1], t, 3.4, 3.08, 3.80, "accent", 0.07, C)
    for t in (0.32, 0.88):
        B.door(south[0], south[1], t, w=1.2, h0=0.12, h1=2.85, ref=C, transom_h=0.45)
    # --- north + west: plainer brick, arched windows, rear doors ---
    for i in range(6):
        t = 0.10 + i * 0.16
        B.arch(north[0], north[1], t, 1.0, 4.9, 7.2, ref=C)
        B.arch(north[0], north[1], t, 1.0, 1.0, 3.2, ref=C)
    B.door(north[0], north[1], 0.5, w=1.2, h0=0.12, h1=2.8, ref=C)
    for i in range(7):
        t = 0.08 + i * 0.14
        B.arch(west[0], west[1], t, 1.0, 4.9, 7.2, ref=C)
        if i not in (2, 3):  # rear access projection covers middle bays
            B.arch(west[0], west[1], t, 1.0, 1.0, 3.2, ref=C)
    # rear enclosed porch/balcony access projection (footprint west bump)
    bump = [pts[5], pts[6], pts[7], pts[8]]
    for i in range(4):
        B.wall(bump[i], bump[(i + 1) % 4], 7.55, "wall", 0, 0, [-14.0, 9.0])
    B.roof_slab(bump, 7.55, "roof")
    B.window(bump[1], bump[2], 0.5, 1.4, 4.9, 7.0, mullions=1, ref=[-14.0, 9.0])
    B.door(bump[1], bump[2], 0.5, w=1.1, h0=0.12, h1=2.7, ref=[-14.0, 9.0])
    B.strip(bump[1], bump[2], 4.55, 4.75, "trim", 0.30, [-14.0, 9.0])  # balcony edge
    # chimneys: tall stack SW (p.7), small stack north roof
    g.box("wall", [SW[0] + 2.2, 9.3, -(SW[1] + 2.0)], [1.1, 2.6, 1.1])
    g.box("trim", [SW[0] + 2.2, 10.55, -(SW[1] + 2.0)], [1.35, 0.22, 1.35])
    g.box("wall", [NW[0] + 4.0, 8.9, -(NW[1] - 3.0)], [0.9, 1.9, 0.9])
    # --- one-storey SW office wing (text + pp.7,11; absent from ML footprint) ---
    u_s = [(SE[0] - SW[0]) / 27.0, (SE[1] - SW[1]) / 27.0]     # east along south face
    u_n = [(NE[0] - SE[0]) / 35.56, (NE[1] - SE[1]) / 35.56]   # north along east face
    W_SW = [SW[0] - u_s[0] * 15.2, SW[1] - u_s[1] * 15.2]
    W_NW = [W_SW[0] + u_n[0] * 12.8, W_SW[1] + u_n[1] * 12.8]
    W_NE = [SW[0] + u_n[0] * 12.8, SW[1] + u_n[1] * 12.8]
    WC = [(W_SW[0] + W_NE[0]) / 2, (W_SW[1] + W_NE[1]) / 2]
    wing = [(W_SW, SW), (SW, W_NE), (W_NE, W_NW), (W_NW, W_SW)]  # S, E(shared), N, W
    for a, b in (wing[0], wing[2], wing[3]):
        B.wall(a, b, 4.35, "wall", 0, 0, WC)
        B.strip(a, b, 3.88, 4.35, "trim", 0.30, WC)   # white cornice (p.7)
        B.strip(a, b, 0, 0.45, "trim", 0.05, WC)
    B.roof_slab([W_SW, SW, W_NE, W_NW], 4.18, "roof")
    # wing south storefront + entrance (p.7)
    B.window(wing[0][0], wing[0][1], 0.30, 4.2, 0.65, 3.15, mullions=1, ref=WC)
    B.rect(wing[0][0], wing[0][1], 0.30, 4.6, 3.20, 3.85, "trim", 0.06, WC)
    B.door(wing[0][0], wing[0][1], 0.62, w=1.15, h0=0.12, h1=3.0, ref=WC)
    B.window(wing[0][0], wing[0][1], 0.85, 2.2, 0.85, 2.95, mullions=0, ref=WC)
    # wing west face: two grid windows + door (p.11)
    for t in (0.30, 0.68):
        B.window(wing[3][0], wing[3][1], t, 2.0, 1.05, 2.85, mullions=3, ref=WC)
        B.rect(wing[3][0], wing[3][1], t, 2.0, 1.95, 2.05, "trim", 0.10, WC)
    B.door(wing[3][0], wing[3][1], 0.90, w=1.05, h0=0.12, h1=2.75, ref=WC)
    for t in (0.3, 0.7):
        B.window(wing[2][0], wing[2][1], t, 1.4, 1.1, 2.8, mullions=1, ref=WC)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Lohman Block", GERS, B,
                [0.42, 0.24, 0.20, 1], [0.35, 0.33, 0.31, 1], [0.16, 0.20, 0.24, 1],
                7.95, PARAPET,
                "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13,15 viewed. "
                "2-storey brick, parapet 8.53m=28ft per nomination (Overture 8.49m agrees), "
                "3 oriel window-balconies + round arches east, 10 arches + 5 metal trim strips south, "
                "diamond transom storefronts, rear access projection, chimney. ML footprint omits "
                "1-storey SW wing (50ft, text+photos) - modeled from evidence, flagged. "
                "No generator, no photo textures.", texture="brick")
