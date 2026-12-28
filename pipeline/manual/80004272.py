#!/usr/bin/env python3
"""MANUAL bespoke model: T. H. Kleinschmidt House, Helena (80004272).

Read nomination Section 7 (.cache-nrhp-text/80004272.txt) and viewed
Photos PDF pp.1 (northern facade), 3 (southeast corner), 5 (southwest
corner), 7 (from east); pp.9+ carriage/hen house excluded (cache-first,
no NPS fetch). No generic generator, no photo textures.
Evidence: 1892, 2.5-story red-brick masonry, rubble-stone basement partly
above grade on sloping lot above street; one-story wooden porch curves
around east side to carriage entrance, steep entry gable with open spindle
decoration above flattened arch; steep gabled roof, tall brick chimneys
(five fireplaces); main front gable Gingerbread with half-circle opening
in peak; tower capped quasi-onion pointed roof, small triangular dormers
framing semi-circular light; several first-floor semi-circular-headed
windows, most tall narrow 1-over-1 flat-headed; attic story fish-scale
shingles; large east dining window semi-circular head, stained-glass
transom, slightly projecting bay; paired paneled front doors.
Photos add: NE square tower (paired windows N, single E, shingled attic
story, onion roof + finial); north gable west-of-center with recessed
balcony/loggia + fanlight; east + south + west fish-scale gables (cross-
gabled); west second-floor loggia over ground-floor triple arcade;
east loggia balcony; SE screened/lattice rear porch; stone basement.
Footprint: Overture plain rectangle 14.38 (E-W) x 15.25 (N-S) m.
FOOTPRINT MISMATCH (flagged): no tower/bay/porch/loggia articulation;
tower, bay, porches built proud, cross-gable prisms overlap (valleys
approximate). Overture height 6.07 m is below brick eave (~7.7 m);
heights by photo proportion: eave 7.7, gables ~11.7, onion ~13.9 m.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model, P

REF, GERS = "80004272", "fcb2e424-6621-48f7-a270-9c3fb0609ae1"
EAVE, GABLE, TOWER_TOP = 7.7, 11.7, 13.9
X, Y = 7.19, 7.63

def onion(B, x0, x1, y0, y1, h0, h1):
    """Quasi-onion square tower roof: stacked shrinking frustums + finial."""
    stages = [(h0, 0.0), (h0 + (h1 - h0) * 0.38, 0.55),
              (h0 + (h1 - h0) * 0.72, 1.45), (h1 - 0.55, 2.15)]
    for (ha, ia), (hb, ib) in zip(stages, stages[1:]):
        a = [(x0 + ia, y0 + ia), (x1 - ia, y0 + ia), (x1 - ia, y1 - ia), (x0 + ia, y1 - ia)]
        b = [(x0 + ib, y0 + ib), (x1 - ib, y0 + ib), (x1 - ib, y1 - ib), (x0 + ib, y1 - ib)]
        for k in range(4):
            B.roof_quad("roof", (list(a[k]), ha), (list(a[(k + 1) % 4]), ha),
                        (list(b[(k + 1) % 4]), hb), (list(b[k]), hb))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    B.g.cone("roof", [cx, h1 - 0.6, -cy], 0.32, 0.75, segments=8)
    B.g.cylinder("trim", [cx, h1 - 0.05, -cy], 0.05, 0.35, segments=6)

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts); g = B.g
    N = ([-X, Y], [X, Y]); E = ([X, Y], [X, -Y])
    S = ([X, -Y], [-X, -Y]); W = ([-X, -Y], [-X, Y])
    # stone basement + brick main block + string courses
    for a, b in (N, E, S, W):
        B.wall(a, b, 1.0, "roof")
        B.wall(a, b, EAVE, "wall", h0=1.0)
        B.strip(a, b, 4.28, 4.48, "trim", 0.09)
        B.strip(a, b, EAVE - 0.28, EAVE, "trim", 0.16)
        _n, _L = B.outward(a, b)
        for _i in range(int(_L / 0.55)):
            B.rect(a, b, (_i + 0.5) / int(_L / 0.55), 0.2, EAVE - 0.52,
                   EAVE - 0.3, mat="trim", trim=False, mullions=0)
    # cross-gabled roof: N-S prism (N/S gables) + E-W prism (E/W gables),
    # fish-scale gable triangles in trim material
    B.gable(-7.19, 3.1, -Y, Y, EAVE, GABLE, axis="y", gable_mat="trim", over=0.42)
    B.gable(-X, X, -5.9, 4.9, EAVE, GABLE - 0.35, axis="x", gable_mat="trim", over=0.42)
    # north gable loggia + fanlight (p.1)
    nf = ([-7.19, Y], [3.1, Y])
    B.arch(nf[0], nf[1], 0.5, 1.9, 8.15, 10.35)
    B.rect(nf[0], nf[1], 0.5, 2.1, 7.95, 8.35, mat="trim", trim=False, mullions=0)
    for i in range(9):
        B.rect(nf[0], nf[1], 0.5 + (i - 4) * 0.022, 0.05, 8.35, 8.85,
               mat="trim", trim=False, mullions=0)
    B.disc(nf[0], nf[1], 0.5, 0.72, 10.95, "accent", 0.09, ring=True)
    # south + west + east gable attic windows (pp.3,5)
    sf = ([3.1, -Y], [-7.19, -Y])
    for t in (0.42, 0.58):
        B.rect(sf[0], sf[1], t, 0.72, 8.5, 10.1)
    wf = ([-X, -5.9], [-X, 4.9])
    for t in (0.38, 0.5, 0.62):
        B.rect(wf[0], wf[1], t, 0.68, 8.45, 10.05)
    ef = ([X, 4.9], [X, -5.9])
    for t in (0.4, 0.52, 0.64):
        B.rect(ef[0], ef[1], t, 0.68, 8.45, 10.05)
    # --- NE tower, proud north+east ---
    tx0, tx1, ty0, ty1 = 2.3, 7.55, 3.3, 8.05
    B.box("roof", tx0, tx1, ty0, ty1, 0.0, 1.0)
    B.box("wall", tx0, tx1, ty0, ty1, 1.0, EAVE)
    B.box("trim", tx0, tx1, ty0, ty1, EAVE, 9.55)          # fish-scale story
    for h in (4.28, EAVE - 0.28, 9.28):
        B.box("trim", tx0 - 0.09, tx1 + 0.09, ty0 - 0.09, ty1 + 0.09, h, h + 0.22)
    onion(B, tx0 - 0.18, tx1 + 0.18, ty0 - 0.18, ty1 + 0.18, 9.55, TOWER_TOP)
    tn = ([tx0, ty1], [tx1, ty1]); te = ([tx1, ty1], [tx1, ty0])
    for t in (0.36, 0.64):
        B.rect(tn[0], tn[1], t, 0.85, 5.0, 7.05)
        B.rect(tn[0], tn[1], t, 0.8, 7.95, 9.15)
    B.arch(tn[0], tn[1], 0.5, 1.05, 1.75, 3.85, keystone=True)
    B.rect(te[0], te[1], 0.5, 0.8, 5.0, 7.05)
    B.rect(te[0], te[1], 0.5, 0.75, 7.95, 9.15)
    B.rect(te[0], te[1], 0.5, 0.8, 1.9, 3.8)
    # triangular onion dormers N + E with semi-circular light
    for a, b in (([tx0 + 0.7, ty1 - 0.55], [tx1 - 0.7, ty1 - 0.55]),
                 ([tx1 - 0.55, ty1 - 0.7], [tx1 - 0.55, ty0 + 0.7])):
        B.poly(a, b, 0.5, 1.05, [(-0.5, 9.95), (0.5, 9.95), (0, 10.85)], "trim", 0.62)
        B.disc(a, b, 0.5, 0.42, 10.22, "accent", 0.66)
    # --- north fenestration west of tower (p.1) ---
    for t in (0.11, 0.24):
        B.rect(N[0], N[1], t, 0.85, 5.0, 7.05)
        B.rect(N[0], N[1], t, 0.85, 1.9, 3.9)
    B.rect(N[0], N[1], 0.42, 1.9, 5.0, 7.05, mullions=2)   # wide triple
    B.door(N[0], N[1], 0.30, w=1.75, h0=1.05, h1=3.55, double=True, transom=True)
    B.rect(N[0], N[1], 0.52, 0.9, 1.9, 3.9)
    # --- north porch + entry gable canopy, curving to east porch ---
    B.box("roof", -6.9, 1.9, Y, 9.75, 0.0, 0.95)
    for x in (-6.55, -4.4, -0.6, 1.55):
        B.column(x, 9.45, 0.95, 3.95, r=0.11)
    B.hip(-6.9, 1.9, Y - 0.1, 9.85, 3.95, 4.75, inset=1.05, over=0.25)
    # entry gable: triangular pediment + flattened arch + spindle band
    eg = ([-4.55, 9.85], [-1.15, 9.85])
    B.poly(eg[0], eg[1], 0.5, 3.1, [(-0.5, 3.95), (0.5, 3.95), (0, 5.85)], "trim", 0.05)
    B.arch(eg[0], eg[1], 0.5, 1.75, 1.0, 3.7)
    for i in range(13):
        B.rect(eg[0], eg[1], 0.5 + (i - 6) * 0.028, 0.05, 3.95, 4.35,
               mat="accent", trim=False, mullions=0)
    B.steps(N[0], N[1], 0.30, w=2.2, top=0.95, n=5)
    # east porch strip to carriage entrance (text; p.3 right)
    B.box("roof", X, 8.85, 1.2, 7.7, 0.0, 0.85)
    for y in (1.7, 4.2, 6.7):
        B.column(8.55, y, 0.85, 3.8, r=0.11)
    B.hip(X - 0.1, 8.95, 1.1, 7.8, 3.8, 4.45, inset=0.8, over=0.22)
    # --- east bay + dining window + loggia (p.3) ---
    B.box("wall", X, 7.95, -2.0, 1.6, 1.0, EAVE)
    bf = ([7.95, 1.6], [7.95, -2.0])
    B.arch(bf[0], bf[1], 0.5, 1.85, 1.8, 4.15, keystone=True)
    B.rect(bf[0], bf[1], 0.5, 0.9, 5.0, 7.05)
    for t in (0.18, 0.82):
        B.rect(bf[0], bf[1], t, 0.7, 5.0, 7.05)
    # east loggia balcony above porch, fish-scale apron
    lf = ([X, 6.9], [X, 3.6])
    B.arch(lf[0], lf[1], 0.5, 2.3, 4.75, 7.35)
    B.box("trim", X, X + 0.55, 3.55, 6.95, 4.55, 4.8)
    B.rect(lf[0], lf[1], 0.5, 2.7, 4.35, 4.8, mat="trim", trim=False, mullions=0)
    for t in (0.22, 0.5, 0.78):
        n, L = B.outward(lf[0], lf[1])
        cx = lf[0][0] + (lf[1][0] - lf[0][0]) * t + n[0] * 0.42
        cy = lf[0][1] + (lf[1][1] - lf[0][1]) * t + n[1] * 0.42
        B.column(cx, cy, 4.8, 7.35, r=0.09)
    for t in (0.30, 0.52, 0.74):                            # east windows south
        B.rect(E[0], E[1], t, 0.85, 5.0, 7.05)
    B.arch(E[0], E[1], 0.68, 1.0, 1.85, 3.9)
    B.rect(E[0], E[1], 0.88, 0.85, 1.9, 3.85)
    # --- west loggia arcade + upper balcony (p.5) ---
    for t in (0.42, 0.55, 0.68):
        B.arch(W[0], W[1], t, 1.25, 1.05, 3.95)
    B.arch(W[0], W[1], 0.55, 2.45, 4.8, 7.3)
    B.rect(W[0], W[1], 0.55, 0.85, 5.1, 6.9)
    for _t in (0.47, 0.55, 0.63):
        _n, _L = B.outward(W[0], W[1])
        B.column(W[0][0] + (W[1][0] - W[0][0]) * _t + _n[0] * 0.4,
                 W[0][1] + (W[1][1] - W[0][1]) * _t + _n[1] * 0.4, 4.85, 7.3, r=0.09)
    B.rect(W[0], W[1], 0.55, 3.2, 4.35, 4.85, mat="trim", trim=False, mullions=0)
    for i in range(11):
        B.rect(W[0], W[1], 0.55 + (i - 5) * 0.018, 0.09, 4.45, 4.78,
               mat="accent", trim=False, mullions=0)
    for t in (0.16, 0.28, 0.82, 0.92):
        B.rect(W[0], W[1], t, 0.85, 5.0, 7.05)
        B.rect(W[0], W[1], t, 0.85, 1.9, 3.85)
    # --- south fenestration + SE screened rear porch (pp.3,5) ---
    for t in (0.22, 0.38, 0.62, 0.78):
        B.rect(S[0], S[1], t, 0.85, 5.0, 7.05)
    for t in (0.62, 0.78):
        B.rect(S[0], S[1], t, 0.85, 1.9, 3.85)
    B.box("roof", 1.8, 7.0, -9.35, -Y, 0.0, 0.8)
    for x in (2.1, 4.4, 6.7):
        B.box("wall", x - 0.22, x + 0.22, -9.35, -8.9, 0.8, 3.55)
    B.hip(1.7, 7.1, -9.5, -Y + 0.1, 3.55, 4.3, inset=0.9, over=0.22)
    pf = ([1.8, -9.35], [7.0, -9.35])
    B.strip(pf[0], pf[1], 2.85, 3.5, "trim", 0.03)          # lattice band
    B.strip(pf[0], pf[1], 0.85, 2.85, "accent", 0.0)        # screened panels
    B.door(S[0], S[1], 0.30, w=1.0, h0=0.85, h1=3.1, transom=False)
    # tall brick chimneys
    B.chimney(-2.05, 4.6, 9.5, 12.35, w=0.68, mat="wall")
    B.chimney(-2.05, -5.2, 9.5, 12.2, w=0.68, mat="wall")
    B.chimney(4.6, -0.5, 9.2, 11.95, w=0.65, mat="wall")
    return B

def main():
    B = build()
    write_model(REF, "Kleinschmidt, T. H., House", GERS, B,
                wall=[0.56, 0.30, 0.23, 1],       # red brick
                roof=[0.27, 0.25, 0.24, 1],       # dark shingle / stone base
                accent=[0.15, 0.19, 0.23, 1],
                eave=EAVE, total=TOWER_TOP,
                note="Manual model from nomination Section 7 + Photos pp.1,3,5,7; "
                     "brick eave 7.7m, gables 11.7m, onion tower 13.9m by photo "
                     "proportion (Overture height 6.07m below eave). Plain "
                     "rectangle footprint: tower/bay/porches built proud.",
                texture="brick")

if __name__ == "__main__":
    main()
