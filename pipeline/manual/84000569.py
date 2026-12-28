#!/usr/bin/env python3
"""MANUAL bespoke model: Young Women's Christian Association (84000569), Helena.

Sculpted from nomination Section 7 (.cache-nrhp-text/84000569.txt) and
Photos PDF pp.1,3,5,7 viewed (west facade; east+south; south loggia;
loggia detail), NOT the generic generator. No photo textures.
Evidence: 2.5-story earth-tone brick, basically rectangular, daylight
basement full story at east/rear on sloping lot, inset collonaded
south loggia/terrace with balcony above (French doors from lobby),
rectilinear west entry portico on brick-faced columns supporting
2nd-floor balcony (YWCA sign), similar porch+balcony at east end,
simulated brick quoining, soldier course between basement/1st, belt
course at 2nd-floor sills, stacked-brick surrounds, 4/1 double-hung
windows, gently pitched hipped roof, modillioned overhang, large shed
dormers (3 windows west, wide multi-window south over loggia).
Footprint: Overture/OSM 16-gon 38.6x16.3m incl. south loggia inset and
east porch protrusion; main walls follow it. Heights: basement
0-2.7, 1st 2.7-5.9, 2nd 5.9-9.0 eave, hip ridge 12.1 (Overture
height 8.2m read as eave from higher west grade; manifest total
11.4m). North fenestration inferred regular (unseen).
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_common import Builder, footprint, write_model, P

REF, GERS = "84000569", "37076085-eeb6-4f11-8d90-5eb3a19aa74d"
EAVE, RIDGE = 9.0, 12.1
B1, F1, F2 = 2.7, 5.9, 9.0  # basement top / 1st top / eave

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    # main walls follow footprint polygon exactly
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        B.wall(a, b, EAVE, "wall", 0.0, 0.0)
        B.strip(a, b, B1 - 0.14, B1 + 0.10, "trim", 0.07)   # soldier course
        B.strip(a, b, 6.55, 6.78, "trim", 0.07)             # belt at 2nd sills
        B.strip(a, b, EAVE - 0.42, EAVE - 0.10, "trim", 0.30)  # cornice
        B.dentils(a, b, EAVE - 0.72, spacing=0.55)          # modillions
    # quoining: alternating trim blocks at main corners
    for cx, cy in [(-18.45, -7.9), (-18.5, 5.75), (16.5, -7.45), (16.45, 6.5)]:
        for k in range(9):
            h = 0.5 + k * 0.95
            g.box("wall", [cx, h, -cy], [0.6, 0.42, 0.6])
    # hipped roof over main rectangle (porch protrusion roofed separately)
    x0, x1, y0, y1 = -18.75, 16.75, -8.05, 8.15
    rx0, rx1, ry = -7.5, 5.5, 0.1
    def quad(mat, a, b, c, d):
        g.quad(mat, P(a[0], a[1]), P(b[0], b[1]), P(c[0], c[1]), P(d[0], d[1]), u=6, v=3)
    quad("roof", ([x0, y0], EAVE), ([x1, y0], EAVE), ([rx1, ry], RIDGE), ([rx0, ry], RIDGE))
    quad("roof", ([x1, y1], EAVE), ([x0, y1], EAVE), ([rx0, ry], RIDGE), ([rx1, ry], RIDGE))
    g.triangle("roof", P([x1, y0], EAVE), P([x1, y1], EAVE), P([rx1, ry], RIDGE))
    g.triangle("roof", P([x0, y1], EAVE), P([x0, y0], EAVE), P([rx0, ry], RIDGE))
    g.box("roof", [(rx0 + rx1) / 2, RIDGE + 0.03, -ry], [rx1 - rx0, 0.14, 0.5])

    def shed_dormer(a, b, t, width, nwin, h0=9.45, h1=10.95, depth=2.6):
        """Shed dormer proud of a facade segment a->b (front face + cheeks + shed cap)."""
        n, L = B.outward(a, b)
        d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
        cx, cy = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        # front face sits depth inside the eave line, i.e. back from facade
        fx, fy = cx - n[0] * 1.15, cy - n[1] * 1.15
        fa = [fx - d[0] * width / 2, fy - d[1] * width / 2]
        fb = [fx + d[0] * width / 2, fy + d[1] * width / 2]
        B.wall(fa, fb, h1, "wall", h0 - 0.7, 0.0, ref=[cx - n[0] * 6, cy - n[1] * 6])
        for s in (-1, 1):  # cheeks back into roof
            p = [fx + d[0] * s * width / 2, fy + d[1] * s * width / 2]
            q = [p[0] - n[0] * depth, p[1] - n[1] * depth]
            quad("wall", (p, h0 - 0.7), (q, h0 - 0.7), (q, h1 + 0.55), (p, h1))
        # shed cap sloping down toward facade
        ba = [fa[0] - n[0] * depth, fa[1] - n[1] * depth]
        bb = [fb[0] - n[0] * depth, fb[1] - n[1] * depth]
        quad("roof", (fa, h1), (fb, h1), (bb, h1 + 0.6), (ba, h1 + 0.6))
        for i in range(nwin):
            tt = (i + 0.5) / nwin
            B.window(fa, fb, tt, min(1.05, width / nwin * 0.55), h0, h1 - 0.25,
                     ref=[cx - n[0] * 6, cy - n[1] * 6])

    def balustrade(a, b, hbase, htop=1.0):
        n, L = B.outward(a, b)
        B.strip(a, b, hbase + htop - 0.12, hbase + htop, "trim", 0.05)
        B.strip(a, b, hbase + 0.06, hbase + 0.18, "trim", 0.05)
        count = max(3, int(L / 0.34))
        for i in range(count):
            B.rect(a, b, (i + 0.5) / count, 0.09, hbase + 0.15, hbase + htop - 0.12, "trim", 0.05)

    def win_row(a, b, ts, w=1.15, floors=((3.55, 5.45), (6.8, 8.45))):
        for t in ts:
            for h0, h1 in floors:
                B.window(a, b, t, w, h0, h1, mullions=1)

    # ---- SOUTH facade (photo p.5): west block 3 bays, loggia, east 3 bays
    sw = ([-18.29, -7.98], [-7.36, -7.78])
    win_row(sw[0], sw[1], [0.18, 0.47, 0.76])
    for t in (0.18, 0.47, 0.76):
        B.window(sw[0], sw[1], t, 1.0, 0.75, 1.95)
    se = ([5.77, -7.65], [16.50, -7.45])
    win_row(se[0], se[1], [0.22, 0.52, 0.82])
    for t in (0.22, 0.52, 0.82):
        B.window(se[0], se[1], t, 1.05, 0.7, 2.05)
    # inset loggia: back wall French doors, columns at terrace edge, balcony above
    log = ([-7.38, -6.46], [5.75, -6.23])
    for t in (0.16, 0.42, 0.68, 0.90):
        B.door(log[0], log[1], t, w=1.7, h0=B1, h1=5.35, transom_h=0.4)
        B.window(log[0], log[1], t, 1.15, 6.8, 8.45)
    # terrace slab + brick terrace wall to street (daylight basement face)
    g.box("trim", [-0.8, B1 - 0.12, 7.05], [13.6, 0.24, 1.75])
    B.wall([-7.4, -7.9], [5.8, -7.68], B1, "wall", 0.0, 0.02, ref=[-0.8, 0])
    for t in (0.14, 0.38, 0.62, 0.86):
        B.window([-7.4, -7.9], [5.8, -7.68], t, 1.0, 0.7, 2.0, ref=[-0.8, 0])
    for i in range(6):  # loggia columns (brick-faced piers)
        x = -6.9 + i * 2.45
        g.box("wall", [x, (B1 + F1) / 2, 7.55], [0.42, F1 - B1, 0.42])
    g.box("trim", [-0.8, F1 + 0.14, 7.05], [13.7, 0.3, 1.85])  # balcony slab
    balustrade([-7.35, -7.88], [5.75, -7.66], F1 + 0.29)
    B.steps([-7.4, -7.9], [5.8, -7.68], 0.045, w=1.9, top=B1, nsteps=7, ref=[-0.8, 0])

    # ---- WEST facade (photo p.1): portico + balcony, 4 bays
    west = ([-18.54, 5.74], [-18.29, -7.98])
    for t in (0.16, 0.82):
        B.window(west[0], west[1], t, 1.15, 3.55, 5.45)
        B.window(west[0], west[1], t, 1.15, 6.8, 8.45)
    B.window(west[0], west[1], 0.38, 1.15, 6.8, 8.45)
    B.window(west[0], west[1], 0.66, 1.15, 3.55, 5.45)
    B.door(west[0], west[1], 0.52, w=1.25, h0=3.15, h1=5.45, transom_h=0.35)
    B.door(west[0], west[1], 0.52, w=1.1, h0=6.15, h1=8.35)  # balcony door
    # portico: slab on brick piers + slender columns, balustraded balcony
    g.box("trim", [-19.55, F1 + 0.12, 0.6], [2.3, 0.3, 6.4])
    for yy in (-2.35, 3.55):
        g.box("wall", [-20.35, F1 / 2, -yy], [0.5, F1, 0.5])
    for yy in (-0.9, 2.1):
        B.column([-20.35, yy], 0.11, 3.0, F1)
    balustrade([-20.62, 3.75], [-20.62, -2.55], F1 + 0.27)
    balustrade([-20.62, -2.55], [-18.45, -2.55], F1 + 0.27)
    balustrade([-20.62, 3.75], [-18.45, 3.75], F1 + 0.27)
    B.rect([-20.62, 3.75], [-20.62, -2.55], 0.5, 1.7, F1 - 0.38, F1 - 0.05, "accent", 0.06,
           ref=[-10, 0.6])  # YWCA sign band (lettering not modeled)
    B.steps(west[0], west[1], 0.52, w=2.2, top=3.15, nsteps=6)

    # ---- EAST end (photo p.3): porch + balcony on protrusion, basement door
    east = ([20.04, -3.25], [19.91, 3.95])
    B.door(east[0], east[1], 0.5, w=1.2, h0=B1, h1=5.35, transom_h=0.35)
    B.door(east[0], east[1], 0.5, w=1.05, h0=6.15, h1=8.35)
    for t in (0.18, 0.82):
        B.window(east[0], east[1], t, 1.05, 3.55, 5.45)
        B.window(east[0], east[1], t, 1.05, 6.8, 8.45)
        B.window(east[0], east[1], t, 0.95, 0.7, 2.0)
    B.door(east[0], east[1], 0.5, w=1.0, h0=0.15, h1=2.3)
    g.box("trim", [18.25, F1 + 0.12, -0.35], [4.1, 0.3, 7.5])  # porch/balcony slab
    for yy in (-3.0, 3.7):
        g.box("wall", [20.15, (B1 + F1) / 2, -yy], [0.48, F1 - B1, 0.48])
    for yy in (-0.9, 1.6):
        B.column([20.15, yy], 0.11, B1, F1)
    balustrade([20.35, 3.95], [20.35, -3.25], F1 + 0.27)
    balustrade([20.35, -3.25], [16.55, -3.3], F1 + 0.27)
    balustrade([20.35, 3.95], [16.55, 3.9], F1 + 0.27)
    # east porch side windows on protrusion flanks
    B.window([16.50, -7.45], [16.43, -3.31], 0.5, 1.05, 3.55, 5.45)
    B.window([16.43, -3.31], [20.04, -3.25], 0.5, 1.05, 6.8, 8.45)
    B.window([19.91, 3.95], [16.48, 3.88], 0.5, 1.05, 6.8, 8.45)

    # ---- NORTH facade (inferred regular; unseen in photos)
    for a, b, ts in [([-9.59, 7.98], [7.36, 8.29], [0.1, 0.26, 0.42, 0.58, 0.74, 0.9]),
                     ([-18.54, 5.74], [-9.55, 5.90], [0.25, 0.55, 0.85]),
                     ([7.40, 6.38], [16.43, 6.55], [0.25, 0.55, 0.85])]:
        win_row(a, b, ts)
        for t in ts[::2]:
            B.window(a, b, t, 0.95, 0.75, 1.95)

    # ---- dormers + chimneys (photos pp.1,3,5)
    shed_dormer(sw[0], sw[1], 0.47, 4.6, 2)          # south-west
    shed_dormer(log[0], log[1], 0.5, 11.5, 6)        # wide south over loggia
    shed_dormer(se[0], se[1], 0.52, 5.2, 3)          # south-east
    shed_dormer(west[0], west[1], 0.52, 5.6, 3)      # west (p.1)
    shed_dormer(east[0], east[1], 0.5, 4.8, 3)       # east (p.3)
    shed_dormer([-9.59, 7.98], [7.36, 8.29], 0.5, 10.0, 5)  # north inferred
    # tall brick chimney NW (p.1) + west-center (p.5) + east
    for x, y, h, w in [(-16.6, 4.6, 14.4, 1.15), (-11.5, -1.5, 13.2, 1.0), (13.5, 1.0, 12.9, 0.9)]:
        g.box("wall", [x, (h + 6.0) / 2, -y], [w, h - 6.0, w])
        g.box("trim", [x, h + 0.08, -y], [w + 0.22, 0.18, w + 0.22])
    return B

def main():
    B = build()
    model = {"slug": REF, "name": "Young Women's Christian Association (Independent)",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.48, 0.30, 0.22, 1],   # earth-tone brick
             "roofColor": [0.30, 0.28, 0.27, 1],
             "accentColor": [0.16, 0.20, 0.25, 1],
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "Manual model from nomination Section 7 + Photos PDF pp.1,3,5,7; daylight basement + 2 floors to 9.0m eave, hipped ridge 12.1m by photo proportion (Overture height 8.2m). No generic generator, no photo textures."}
    print(write_model(model, B))

if __name__ == "__main__":
    main()
