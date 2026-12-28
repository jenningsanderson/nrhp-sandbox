#!/usr/bin/env python3
"""MANUAL bespoke model: House of the Good Shepherd Historic District (93001448)
— the CONVENT, the building the matched Overture footprint (8.4x15.0m rect,
long axis N-S, GERS 2272e46d...) roots. District has 4 buildings; chapel
(adjoined NW), dormitory and church are separate footprints, NOT modeled
here (gap recorded). Identification: east long facade in Photos p.3
(caption p.4 'Convent and Chapel, view of East facade') shows central
1-story square bay flanked by wrap porches at both corners, mansard 2nd
story, hipped cap, chapel gable beyond NE corner — matching Section 7
convent text; church/chapel long axes are E-W, dormitory is irregular.
Evidence (Section 7): '1 1/2-story brick residence with Second Empire
influences... rectangular massing with projecting bays... open porches
wrap the corners on the main facade'; 'first story brick, brick-relieving
arches... rosettes above window heads, plain stone sills, field stone
foundation'; 'second story windows interrupt a mansard roof line... now
capped with a hipped roof... adorned projecting eaves'; north entry porch
'free-standing and engaged turned columns', paneled door w/ multi-color
glass border, infilled transom, 'pair of double-hung windows in projecting
bay, two windows on north elevation, second floor centered in bay above
porch'; east 'one-story square bay, pair of double-hung east, single each
side', SE side porch shed roof (mansard replaced), turned columns,
concrete deck/steps; west rear porch expanded, flat 1-story brick
addition, clapboard porch, 1-over-1 main, 2-over-2 & 6-over-1 upper.
Heights: Overture 4.82m = eave/mansard base; mansard to 6.55, hipped cap
to 7.51 (photo ratio, prior total). No photo textures.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model

REF, GERS = "93001448", "2272e46d-b8dc-4efd-9ae8-ed2338888052"
EAVE, MANS_TOP, TOTAL = 4.82, 6.55, 7.51

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    # field-stone foundation + brick first story, footprint walls
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        B.wall(a, b, 0.75, "roof", 0.0, 0.04)          # stone foundation band
        B.wall(a, b, EAVE, "wall", 0.75, 0.0)
        B.strip(a, b, EAVE - 0.28, EAVE, "trim", 0.14)  # eave trim
    # mansard second story (windows interrupt it) + hipped cap, projecting eaves
    B.mansard_rect(x0 - 0.18, x1 + 0.18, y0 - 0.18, y1 + 0.18, EAVE, MANS_TOP, 1.15)
    B.hip(x0 + 0.97, x1 - 0.97, y0 + 0.97, y1 - 0.97, MANS_TOP, TOTAL, 2.6, over=0.22)
    B.chimney(-1.5, 3.5, 6.2, 8.15, 0.75)  # brick chimney, photo p.3 left of ridge

    E = ([x1, y0], [x1, y1]); N = ([x1, y1], [x0, y1])
    W = ([x0, y1], [x0, y0]); S = ([x0, y0], [x1, y0])
    # mansard windows interrupting slope: tall, flush-ish, on slope base line
    for t in (0.18, 0.5, 0.82):
        B.rect(E[0], E[1], t, 0.95, EAVE + 0.12, MANS_TOP - 0.15)
        B.rect(W[0], W[1], t, 0.9, EAVE + 0.12, MANS_TOP - 0.15)
    B.rect(N[0], N[1], 0.5, 0.95, EAVE + 0.12, MANS_TOP - 0.15)  # centered in bay above porch
    B.rect(S[0], S[1], 0.5, 0.9, EAVE + 0.12, MANS_TOP - 0.15)

    # --- east facade: central 1-story square bay (pair east, single sides) ---
    bx1, by0, by1, bh = x1 + 1.45, -1.85, 1.85, 3.55
    B.box("wall", x1 - 0.1, bx1, by0, by1, 0, bh)
    B.mansard_rect(x1 - 0.25, bx1 + 0.18, by0 - 0.18, by1 + 0.18, bh, bh + 0.85, 0.85)
    B.rect([bx1, by0], [bx1, by1], 0.32, 0.95, 1.15, 3.0)
    B.rect([bx1, by0], [bx1, by1], 0.68, 0.95, 1.15, 3.0)
    B.rect([x1, by1], [bx1, by1], 0.55, 0.9, 1.15, 3.0)
    B.rect([bx1, by0], [x1, by0], 0.45, 0.9, 1.15, 3.0)
    B.strip([bx1, by0], [bx1, by1], bh - 0.22, bh, "trim", 0.1)

    # --- wrap porches NE (mansard-echo roof) + SE (shed roof), turned columns ---
    def porch(yc0, yc1, roof_h, mansard_roof):
        px = x1 + 1.9
        B.box("trim", x1, px, yc0, yc1, 0, 0.62)                    # concrete deck
        for yy in (yc0 + 0.25, (yc0 + yc1) / 2, yc1 - 0.25):
            B.column(px - 0.22, yy, 0.62, roof_h, 0.09)             # turned columns
            B.column(x1 + 0.28, yy, 0.62, roof_h, 0.11, square=True)  # engaged squared posts
        if mansard_roof:
            B.mansard_rect(x1 - 0.15, px + 0.15, yc0 - 0.12, yc1 + 0.12, roof_h, roof_h + 0.95, 0.8)
        else:
            B.roof_quad("roof", ([px + 0.18, yc0 - 0.12], roof_h), ([px + 0.18, yc1 + 0.12], roof_h),
                        ([x1 - 0.15, yc1 + 0.12], roof_h + 0.62), ([x1 - 0.15, yc0 - 0.12], roof_h + 0.62))
        B.steps(E[0], E[1], ((yc0 + yc1) / 2 - y0) / (y1 - y0), w=1.7, top=0.62, n=3)
    porch(4.55, y1 - 0.05, 3.35, True)    # NE main-entry porch
    # porch wraps north corner (text: porches wrap the corners)
    B.box("trim", 0.4, x1 + 1.9, y1, y1 + 1.85, 0, 0.62)
    for xx in (0.75, 2.6, 4.6): B.column(xx, y1 + 1.6, 0.62, 3.35, 0.09)
    B.mansard_rect(0.25, x1 + 2.05, y1 - 0.12, y1 + 2.0, 3.35, 4.3, 0.8)
    porch(y0 + 0.05, -4.55, 3.25, False)  # SE side porch, shed roof
    # doors under porches (paneled, glazed upper, infilled transom) + arched windows w/ rosettes
    B.door(E[0], E[1], 0.90, w=1.15, h0=0.62, h1=2.85)
    B.door(E[0], E[1], 0.10, w=1.1, h0=0.62, h1=2.85)
    for t in (0.24, 0.76):
        B.arch(E[0], E[1], t, 1.0, 1.25, 3.35, rosette=True)
    # north elevation: original entry + two windows, projecting bay pair
    B.door(N[0], N[1], 0.22, w=1.15, h0=0.62, h1=2.85)
    B.arch(N[0], N[1], 0.55, 1.0, 1.25, 3.35, rosette=True)
    B.arch(N[0], N[1], 0.84, 1.0, 1.25, 3.35, rosette=True)
    B.steps(N[0], N[1], 0.22, w=1.7, top=0.62, n=3)
    # south elevation windows
    B.arch(S[0], S[1], 0.35, 1.0, 1.25, 3.35, rosette=True)
    B.arch(S[0], S[1], 0.68, 1.0, 1.25, 3.35, rosette=True)
    # west rear: flat 1-story brick addition + clapboard porch, 1-over-1 windows
    B.box("wall", x0 - 1.7, x0 + 0.05, -4.6, 0.6, 0, 3.1)
    B.box("roof", x0 - 1.85, x0 + 0.1, -4.75, 0.75, 3.1, 3.28)
    B.rect([x0 - 1.7, 0.6], [x0 - 1.7, -4.6], 0.25, 0.95, 1.2, 2.7)
    B.rect([x0 - 1.7, 0.6], [x0 - 1.7, -4.6], 0.55, 0.95, 1.2, 2.7)
    B.door([x0 - 1.7, 0.6], [x0 - 1.7, -4.6], 0.85, w=1.05, h0=0.35, h1=2.55)
    for t in (0.16, 0.38, 0.78, 0.93):
        B.rect(W[0], W[1], t, 0.95, 1.25, 3.3)
    return B

if __name__ == "__main__":
    write_model(REF, "House of the Good Shepherd Historic District (Convent)", GERS, build(),
                [0.52, 0.30, 0.22, 1], [0.30, 0.29, 0.28, 1], [0.16, 0.20, 0.24, 1],
                EAVE, TOTAL,
                "Manual model, Convent only (district footprint match): Overture eave/mansard base 4.82m, mansard to 6.55m, hipped cap 7.51m by photo ratio. Chapel/dormitory/church separate footprints, not in this model.",
                texture="brick")
