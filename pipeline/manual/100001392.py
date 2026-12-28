#!/usr/bin/env python3
"""MANUAL bespoke: Montana Aeronautics Commission Operations Historic
District (100001392), Helena, 2630 Airport Rd. Operations building 1958,
expanded 1965, Ostheimer & Campeau; garage 1965; storage 2003 noncontrib.
Read nomination S7 (pp.4-8) + photographs embedded in Text PDF pp.56-71
(Photos PDF endpoint returned a 150x90 PNG placeholder, not a PDF -- see
REVIEW; no separate Photos PDF exists to view).
Evidence (operations building): one-story irregular Modernist, flat roof
deep eaves over banks of windows, brick masonry, built-up roof, concrete
foundation; entries west + south, rear north to runway. Three components:
lower L-shaped office wing front, taller L element rear housing taller
hangar, lower linear wing behind housing smaller hangars.
Main entrance west facade: slightly V-shaped open concrete screen wall
(solid CMU, square openings) supporting pentagon-shaped flat-roof
overhang, three round metal posts, open floating appearance, fixed to
brick endwall below metal coping; wood door full-height glass, wide
sidelight left, brass emblem right. Office wing bank of eight 1-over-1
wood windows, brick sills, upper lights ~3/4 fixed, lower operable/panels
1-2-1-2-1-1, deep overhang exposed rafters, wood fascia. North side
executive-office projection with 3 windows + repeating bank. 1965 N-S
conference wing: secondary entry at L apex, door+sidelights+3-light
transom anodized aluminium, bank of 3 windows each side, brick endwall
short parapet, no openings (south end). East hangar wing, three hangars:
west bay high, overhead door + vertical multi-light steel window; middle
lower, sliding folding doors south; steel window + smaller overhead door
right; east endwall steel window; north two corrugated doors (lower east,
higher west) separated by steel window, slide up; horizontal wood arm
each end. Oversized deep-red combed/striated brick, running bond; wood
window frames/fascia; hangar steel windows small narrow lights, 4 rows.
Garage (contributing, 70 ft south, 35x85 ft, side-gable, 4 overhead doors
north, 5 skylights) and storage (noncontributing, 40x40 ft metal, east of
garage) are SEPARATE buildings, NOT in the GERS footprint.
FOOTPRINT FLAG (major, district): GERS polygon (54.5 x 19.8 m irregular)
is the operations building only. Modelled that building rooted in the
footprint; garage + storage omitted rather than fabricated at guessed
offsets -- district is incomplete in this single-model join, flagged in
result.json footprintMismatch. Screen wall/canopy project west of
footprint as photographed.
HEIGHTS: Overture area-default 5.0 m replaced by photo-proportioned
office eave 3.5 m, conference parapet 3.9 m, lower hangar 4.7 m, taller
hangar 6.5 m. Reported eave 3.5 (office), total 6.5.
Plan coords x=east, y=north, footprint centroid origin (footprint()).
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from manual_lib import Builder, footprint, write_model, P

REF, GERS = "100001392", "21366810-88e0-4bf4-91d7-600c119d70d4"
EAVE, TOTAL = 3.5, 6.5

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    # ---- massing blocks (union approximates irregular footprint) ----
    def block(x0, x1, y0, y1, h, roof_h=None):
        B.box("wall", x0, x1, y0, y1, 0, h)
        B.box("roof", x0-0.12, x1+0.12, y0-0.12, y1+0.12, h-0.14, h+0.02)
        B.box("trim", x0-0.16, x1+0.16, y0-0.16, y1+0.16, h-0.30, h-0.14)  # coping/fascia
    block(-26.8, -13.7, -4.4, 6.6, EAVE)          # west office wing
    block(-21.7, -18.4, 6.6, 8.1, EAVE)           # executive office projection N
    block(-13.7, -0.8, -4.4, 6.8, EAVE)           # connector / L apex
    block(-13.7, -2.1, -11.7, -4.2, 3.9)          # 1965 conference wing S
    block(-0.8, 8.2, -3.7, 6.9, TOTAL)            # taller hangar bay W
    block(8.2, 27.6, -3.7, 6.7, 4.7)              # lower hangar wing E
    # concrete foundation strips on principal faces
    for seg in [([-26.8, -4.4], [-0.8, -4.4]), ([-13.7, -11.7], [-2.1, -11.7]),
                ([-0.8, -3.7], [27.6, -3.7]), ([-21.7, 8.1], [27.6, 6.7])]:
        pass
    def face(x0, y0, x1, y1): return [x0, y0], [x1, y1]
    def bank(seg, n, h0=0.78, h1=3.05, w=1.45):
        """Bank of office windows with brick sill + deep eave above."""
        a, bb = seg; L = math.hypot(bb[0]-a[0], bb[1]-a[1])
        B.strip(a, bb, h0-0.22, h0-0.06, "wall", 0.10)      # brick sill course
        for i in range(n):
            t = (i+0.5)/n
            B.rect(a, bb, t, min(w, L/n-0.25), h0, h1, mullions=0)
            # lower operable/panel division (~lower quarter)
            B.poly(a, bb, t, min(w, L/n-0.25),
                   [(-.5, h0+0.48), (.5, h0+0.48), (.5, h0+0.56), (-.5, h0+0.56)], "trim", 0.09)
        # deep overhang slab + exposed rafter ends + wood fascia
        nn, _ = B.outward(a, bb)
        for i in range(max(3, int(L/1.1))):
            t = (i+0.5)/max(3, int(L/1.1))
            cx, cy = a[0]+(bb[0]-a[0])*t+nn[0]*0.45, a[1]+(bb[1]-a[1])*t+nn[1]*0.45
            yaw = math.atan2(-(bb[1]-a[1])/L, (bb[0]-a[0])/L)
            g.box("accent", [cx, 3.32, -cy], [0.14, 0.16, 1.0], yaw=yaw)
        B.strip(a, bb, 3.34, 3.62, "trim", 0.98)            # fascia edge (approx slab face)
        # slab top
        a2 = [a[0]+nn[0]*1.0, a[1]+nn[1]*1.0]; b2 = [bb[0]+nn[0]*1.0, bb[1]+nn[1]*1.0]
        g.quad("roof", P(a2, 3.58), P(b2, 3.58), P(bb, 3.62), P(a, 3.62), u=6, v=1)
    # office banks: south (8), north (repeat), exec projection (3)
    bank(face(-22.0, -4.4, -14.2, -4.4), 6, w=1.15)
    bank(face(-18.4, 6.6, -2.0, 6.6), 8, w=1.5)
    bank(face(-21.5, 8.1, -18.6, 8.1), 3, w=0.8)
    # conference wing banks west + east (3 each), blank south endwall
    bank(face(-13.7, -11.0, -13.7, -5.2), 3, w=1.45)
    bank(face(-2.1, -5.2, -2.1, -11.0), 3, w=1.45)
    # secondary entry at L apex (south face of connector)
    seg = face(-13.7, -4.4, -0.8, -4.4)
    B.door(seg[0], seg[1], 0.16, w=1.15, h0=0.08, h1=2.55, transom=False)
    for dt in (-0.075, 0.075):
        B.rect(seg[0], seg[1], 0.16+dt, 0.55, 0.25, 2.55, mullions=0)
    B.rect(seg[0], seg[1], 0.16, 2.2, 2.65, 3.05, mullions=2)   # 3-light transom
    bank(face(-9.5, -4.4, -2.5, -4.4), 3, w=1.6)                # connector south windows
    # ---- main west entry: door, sidelight, emblem, screen wall, canopy ----
    west = face(-26.8, 3.9, -26.8, -1.6)         # west endwall, N->S
    B.door(west[0], west[1], 0.52, w=1.05, h0=0.08, h1=2.5, transom=False)
    B.rect(west[0], west[1], 0.34, 0.7, 0.2, 2.5, mullions=0)   # wide sidelight
    B.disc(west[0], west[1], 0.72, 0.85, 1.75, "trim", 0.10, ring=True)  # brass emblem
    # V-shaped open concrete screen wall west of entry (white CMU, square holes)
    scr = [([-30.6, 3.4], [-29.2, 0.9]), ([-29.2, 0.9], [-30.4, -2.2])]
    for a, bb in scr:
        B.wall(a, bb, 2.72, "trim", 0, 0)
        B.wall(a, bb, 2.72, "trim", 0, -0.18)
        L = math.hypot(bb[0]-a[0], bb[1]-a[1])
        for i in range(int(L/0.62)):
            for j in range(4):
                B.poly(a, bb, (i+0.5)/int(L/0.62), 0.30,
                       [(-.5, 0.35+j*0.55), (.5, 0.35+j*0.55),
                        (.5, 0.62+j*0.55), (-.5, 0.62+j*0.55)], "accent", 0.06)
    # pentagon flat-roof overhang over entry + screen wall
    pent = [(-31.3, 4.3), (-26.6, 4.3), (-26.6, -2.6), (-30.9, -3.1), (-31.6, 0.7)]
    cx = sum(p[0] for p in pent)/5; cy = sum(p[1] for p in pent)/5
    for i in range(5):
        a, bb = pent[i], pent[(i+1) % 5]
        g.triangle("trim", P([cx, cy], 3.42), P(a, 3.42), P(bb, 3.42), normal=[0, 1, 0])
        B.wall(a, bb, 3.42, "trim", 3.18, 0)     # fascia depth
    for (px, py) in [(-30.9, 3.2), (-30.2, 0.8), (-30.7, -2.4)]:  # 3 round posts
        B.column(px, py, 2.55, 3.20, r=0.09, mat="accent")
    # ---- hangar wing ----
    def steel_window(seg, t, w=1.5, h0=1.5, h1=3.6):
        B.rect(seg[0], seg[1], t, w, h0, h1, mullions=3)
        for k in range(1, 4):                    # 4 rows of small lights
            h = h0 + k*(h1-h0)/4
            B.poly(seg[0], seg[1], t, w, [(-.5, h-.03), (.5, h-.03), (.5, h+.03), (-.5, h+.03)], "trim", 0.09)
        B.poly(seg[0], seg[1], t, w+0.25, [(-.5, h0-0.16), (.5, h0-0.16), (.5, h0-0.03), (-.5, h0-0.03)], "wall", 0.09)
    def white_door(seg, t, w, h1, panels=4):
        B.poly(seg[0], seg[1], t, w, [(-.5, 0.05), (.5, 0.05), (.5, h1), (-.5, h1)], "trim", 0.08)
        a, bb = seg; L = math.hypot(bb[0]-a[0], bb[1]-a[1])
        for i in range(1, panels):
            B.poly(a, bb, t + (i/panels-0.5)*w/L, 0.06,
                   [(-.5, 0.05), (.5, 0.05), (.5, h1), (-.5, h1)], "accent", 0.10)
        B.poly(a, bb, t, w, [(-.5, h1*0.52), (.5, h1*0.52), (.5, h1*0.52+0.07), (-.5, h1*0.52+0.07)], "accent", 0.10)
    south_h = face(-0.8, -3.7, 27.6, -3.7)
    # taller west bay overhead door + steel window (south)
    white_door(south_h, 3.2/28.4, 4.6, 4.9, panels=4)
    steel_window(south_h, 7.3/28.4, w=1.7, h0=1.8, h1=4.6)
    # central sliding/folding doors: six white panels (photo p.67)
    white_door(south_h, 15.5/28.4, 11.5, 3.85, panels=6)
    B.strip(south_h[0], south_h[1], 3.95, 4.18, "accent", 0.55)  # red-brown canopy strip
    steel_window(south_h, 23.3/28.4, w=1.7, h0=1.4, h1=3.8)
    white_door(south_h, 26.2/28.4, 2.6, 3.1, panels=2)           # smaller overhead
    # north hangar doors: tall west, lower east, steel window between
    north_h = face(27.6, 6.7, -0.8, 6.7)
    def nt(x): return (27.6-x)/28.4
    white_door(north_h, nt(3.8), 7.5, 5.5, panels=5)
    steel_window(north_h, nt(10.5), w=1.5, h0=1.9, h1=4.2)
    white_door(north_h, nt(19.5), 12.5, 4.15, panels=6)
    steel_window(north_h, nt(26.3), w=1.3)
    # east endwall steel window + small door; west tall-bay endwall window
    east = face(27.6, -3.7, 27.6, 6.7)
    steel_window(east, 0.72, w=1.4)
    white_door(east, 0.30, 2.2, 2.9, panels=2)
    # horizontal wood arms at hangar ends (purpose unknown in text)
    for (ax, ay) in [(0.2, 7.15), (26.8, 7.15)]:
        g.box("accent", [ax, 4.35, -ay], [1.6, 0.16, 0.9])
    # roof vents / units on taller hangar + office (photos p.56)
    for (x, y, h) in [(2.5, 4.5, TOTAL), (6.0, 1.0, TOTAL), (-6.0, 3.5, EAVE)]:
        B.box("trim", x-0.55, x+0.55, y-0.45, y+0.45, h, h+0.55)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Montana Aeronautics Commission Operations Historic District", GERS, B,
                [0.45, 0.22, 0.17, 1], [0.62, 0.62, 0.60, 1], [0.16, 0.19, 0.21, 1],
                EAVE, TOTAL,
                "Manual bespoke from S7 + Text-PDF photos pp.56-71 viewed (Photos PDF is a "
                "placeholder PNG, labelled). Operations building only: L office wing deep "
                "eaves/window banks, V concrete screen wall + pentagon canopy + emblem, "
                "conference wing blank endwall, taller + lower hangar bays white doors/steel "
                "windows, deep-red striated brick. DISTRICT FLAG: contributing garage and "
                "noncontributing storage are separate buildings not in GERS footprint, "
                "omitted not fabricated. Heights photo-proportioned. No generator, "
                "no photo textures.", texture="brick")
