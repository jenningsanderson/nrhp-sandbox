#!/usr/bin/env python3
"""MANUAL bespoke model: Dorsey Grocery and Residence (100000915), Helena.

Hand-sculpted from nomination Section 7 ONLY: Photos PDF fetched
2026-12-17 returned a 1,965-byte 'Unknown Asset' placeholder PNG
(NPS not digitized), so this is a TEXT-ONLY sculpt, labeled as such.
NOT the generic generator. No photo textures.
Evidence (Section 7, very detailed): two attached wood-frame buildings
moved/joined 1904 on NE corner of 8th Ave & N. Hoback; one-story
Western Commercial grocery faces SOUTH onto 8th Ave, front-gable roof
whose false-front corners were sawn off by 1975 leaving the triangular
gable; central recessed entry, original double doors (two large lights
over wood panel) with angled glazed sidelights, concrete step, flanked
by storefront display windows of eight fixed lights beneath four-light
full-width transoms; faux-brick red running-bond plastic panels veneer
bottom quarters of west and south grocery walls; aluminum siding over
original wood elsewhere; asphalt shingles; grocery west wall north end
has rear entry (modern one-light door, original one-light transom,
concrete steps) with single fixed window immediately south; grocery
east wall small high fixed window at north end. Two-story residence
attached to grocery rear faces WEST onto N. Hoback, cross-gabled roof,
irregular footprint, integral front (west) porch + one-story enclosed
north side porch, both shed roofs, square porch post with decorative
brackets, faux-brick porch knee wall, exposed rafter ends on enclosed
porch, two original interior brick chimneys (edge of south roof slope,
edge of east roof slope), 1/1 double-hung windows with decorative wood
shutters; west wall: enclosed entry under porch south end (door on its
north wall, small fixed light), window under porch, large paired
windows in front-gable bay first story, nine-light window in enclosed
porch west wall, two second-story windows (side-gable bay off-centre
north, front-gable bay centred); north wall enclosed porch window
(three six-light sashes, one replaced 1/1), east wall of porch
nine-light sash + entry door, north wall east of porch single windows
both floors (upper in gable end); east wall north-projecting gable
single fixed light first story off-centre south + 2/2 second story,
east-facing gable bay paired ground windows overlapping grocery/
residence junction, small fixed light north of them, two second-story
singles. Detached carriage-house/garage at north lot line is NOT in
the GERS footprint and is omitted (gap).
Footprint: Overture/OSM rectangle 9.18 x 24.65m (x E-W, y N-S) used
as-is; grocery/residence split at y=-1.0 is interpretation (grocery
11.3m, residence 13.3m incl. north porch strip). Heights: ML height
5.25m is a blended value; grocery eave 4.3/ridge 6.9, residence eave
5.7/ridge 8.6 by story count + text (inference, flagged).
Plan: x=east, y=north, footprint centroid origin; glTF [x,h,-y].
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = Path(__file__).resolve().parents[2]
REF, GERS = "100000915", "923f7d11-38ad-4454-9543-973d681a7a55"
X0, X1 = -4.59, 4.59
YG0, YSPLIT, YR1 = -12.33, -1.0, 12.33
G_EAVE, G_RIDGE = 4.3, 6.9
R_EAVE, R_RIDGE = 5.7, 8.6

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def box_walls(x0, x1, y0, y1, h0, h1, mat="wall"):
        ref = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref
    def gable_roof(x0, x1, y0, y1, eave, top, axis, over=0.35, gmat="wall"):
        x0 -= over; x1 += over; y0 -= over; y1 += over
        if axis == "y":  # ridge N-S, gables S/N
            rx = (x0 + x1) / 2
            g.quad("roof", P([x1, y0], eave), P([x1, y1], eave), P([rx, y1], top), P([rx, y0], top), u=4, v=2)
            g.quad("roof", P([x0, y1], eave), P([x0, y0], eave), P([rx, y0], top), P([rx, y1], top), u=4, v=2)
            for y in (y0 + over, y1 - over):
                g.triangle(gmat, P([x0 + over, y], eave), P([x1 - over, y], eave), P([rx, y], top))
        else:  # ridge E-W, gables W/E
            ry = (y0 + y1) / 2
            g.quad("roof", P([x0, y0], eave), P([x1, y0], eave), P([x1, ry], top), P([x0, ry], top), u=4, v=2)
            g.quad("roof", P([x1, y1], eave), P([x0, y1], eave), P([x0, ry], top), P([x1, ry], top), u=4, v=2)
            for x in (x0 + over, x1 - over):
                g.triangle(gmat, P([x, y0 + over], eave), P([x, y1 - over], eave), P([x, ry], top))
    def shutter_win(a, b, t, w, h0, h1, ref):
        B.window(a, b, t, w, h0, h1, ref=ref)
        n, L = B.outward(a, b, ref)
        for s in (-1, 1):
            B.rect(a, b, t + s * (w / 2 + 0.22) / L, 0.38, h0, h1, "accent", 0.06, ref)

    # ================= GROCERY (south, 1 story, front gable) =================
    refG = box_walls(X0, X1, YG0, YSPLIT, 0, G_EAVE)
    gable_roof(X0, X1, YG0, YSPLIT, G_EAVE, G_RIDGE, axis="y")
    # faux-brick bottom quarter, south + west walls (roof mat = red-brown)
    B.strip([X0, YG0], [X1, YG0], 0, 1.05, "roof", 0.05, refG)
    B.strip([X0, YSPLIT], [X0, YG0], 0, 1.05, "roof", 0.05, refG)
    south = ([X0, YG0], [X1, YG0])
    # storefront: display windows 8 fixed lights under 4-light transoms
    for t in (0.24, 0.76):
        B.window(south[0], south[1], t, 3.1, 0.75, 2.75, mullions=3, ref=refG)
        B.rect(south[0], south[1], t, 3.1, 1.72, 1.80, "trim", 0.09, refG)
        B.window(south[0], south[1], t, 3.1, 2.85, 3.55, mullions=3, ref=refG)
        B.rect(south[0], south[1], t, 3.2, 0.55, 0.75, "trim", 0.08, refG)
    # central recessed entry: dark reveal, angled sidelights, double doors
    B.rect(south[0], south[1], 0.5, 2.5, 0, 3.55, "accent", 0.04, refG)
    B.door(south[0], south[1], 0.5, w=1.7, h0=0.18, h1=2.75, ref=refG, transom_h=0.55)
    for s in (-1, 1):  # angled sidelight panels stepping back to doors
        xa, xb = s * 1.25, s * 0.92
        g.quad("accent", P([xa, YG0 - 0.06], 0.2), P([xb, YG0 + 0.55], 0.2),
               P([xb, YG0 + 0.55], 2.75), P([xa, YG0 - 0.06], 2.75), u=1, v=2)
    B.steps(south[0], south[1], 0.5, w=2.2, top=0.18, nsteps=1, ref=refG)
    # sign/frieze band under gable (former false front, corners sawn off)
    B.strip(south[0], south[1], 3.72, 4.28, "trim", 0.10, refG)
    # grocery west wall: rear entry at north end + fixed window south of it
    westG = ([X0, YSPLIT], [X0, YG0])
    B.door(westG[0], westG[1], 0.10, w=0.95, h0=0.35, h1=2.45, ref=refG, transom_h=0.5)
    B.steps(westG[0], westG[1], 0.10, w=1.3, top=0.35, nsteps=2, ref=refG)
    B.window(westG[0], westG[1], 0.30, 0.9, 1.2, 2.6, ref=refG)
    # grocery east wall: small high fixed window at north end
    B.window([X1, YG0], [X1, YSPLIT], 0.90, 0.8, 2.6, 3.5, ref=refG)

    # ================= RESIDENCE (north, 2 story, cross-gabled) =================
    # main block set east of integral west porch strip; north porch strip
    RX0, RY1 = -3.35, 10.75
    refR = box_walls(RX0, X1, YSPLIT, RY1, 0, R_EAVE)
    gable_roof(RX0, X1, YSPLIT, RY1, R_EAVE, R_RIDGE, axis="y")
    # cross gable facing west over south part of residence (front-gable bay)
    box_walls(X0 + 0.1, RX0, YSPLIT + 0.4, 5.6, 3.55, R_EAVE - 0.15)  # front-gable bay upper wall over porch
    gable_roof(X0 + 0.1, 1.6, YSPLIT + 0.4, 5.6, R_EAVE - 0.15, R_RIDGE - 0.45,
               axis="x", over=0.3)
    # east-facing gable bay roof over east wall mid-section
    gable_roof(0.6, X1, 1.8, 7.4, R_EAVE - 0.15, R_RIDGE - 0.7, axis="x", over=0.3)
    # two interior brick chimneys: south slope edge + east slope edge
    for (cx, cy) in ((-1.6, 0.6), (3.1, 6.2)):
        g.box("roof", [cx, R_RIDGE - 0.35, -cy], [0.62, 1.9, 0.62])
        g.box("trim", [cx, R_RIDGE + 0.62, -cy], [0.78, 0.14, 0.78])
    # --- integral front (west) porch, shed roof, faux-brick knee wall
    PY0, PY1 = YSPLIT + 0.2, 5.4
    refP = box_walls(X0, RX0, PY0, PY1, 0, 0.85, "roof")          # knee wall
    g.quad("roof", P([X0 - 0.3, PY0 - 0.25], 2.95), P([X0 - 0.3, PY1 + 0.25], 2.95),
           P([RX0 + 0.5, PY1 + 0.25], 3.75), P([RX0 + 0.5, PY0 - 0.25], 3.75), u=3, v=1)
    B.column([X0 + 0.22, PY1 - 0.22], 0.11, 0.85, 2.95)           # square post (NE)
    g.box("trim", [X0 + 0.22, 2.78, -(PY1 - 0.22)], [0.42, 0.16, 0.42])  # bracket cap
    B.column([X0 + 0.22, PY0 + 1.9], 0.11, 0.85, 2.95)
    # enclosed entry under porch south end: door on its north wall
    refE = box_walls(X0, RX0, PY0, PY0 + 1.75, 0.85, 2.9)
    B.door([X0, PY0 + 1.75], [RX0, PY0 + 1.75], 0.5, w=0.95, h0=0.9, h1=2.8, ref=refE)
    B.window([X0, PY0 + 1.75], [X0, PY0], 0.5, 0.6, 1.7, 2.5, ref=refE)  # small fixed
    # west wall of residence: window under porch, paired front-gable windows,
    # two second-story windows with shutters
    westR = ([RX0, RY1], [RX0, YSPLIT])
    shutter_win(westR[0], westR[1], 0.72, 0.95, 1.15, 2.75, refR)   # under porch
    for dt in (-0.045, 0.045):                                      # paired, front-gable bay
        shutter_win(westR[0], westR[1], 0.845 + dt, 0.85, 1.15, 2.85, refR)
    shutter_win(westR[0], westR[1], 0.80, 0.95, 3.85, 5.45, refR)   # 2nd, front-gable centred
    shutter_win(westR[0], westR[1], 0.30, 0.95, 3.85, 5.45, refR)   # 2nd, side-gable off-centre N
    shutter_win(westR[0], westR[1], 0.16, 0.95, 1.15, 2.75, refR)   # 1st north (inference)
    # --- enclosed north side porch (1 story, shed roof, exposed rafters)
    refN = box_walls(X0, 0.6, RY1, YR1, 0, 2.75)
    g.quad("roof", P([X0 - 0.3, YR1 + 0.3], 2.95), P([0.9, YR1 + 0.3], 2.95),
           P([0.9, RY1 - 0.4], 3.7), P([X0 - 0.3, RY1 - 0.4], 3.7), u=3, v=1)
    for i in range(7):  # exposed rafter ends along north eave
        g.box("trim", [X0 + 0.4 + i * 0.78, 2.86, -(YR1 + 0.28)], [0.11, 0.14, 0.5])
    northP = ([X0, YR1], [0.6, YR1])
    B.window(northP[0], northP[1], 0.62, 2.4, 1.05, 2.45, mullions=2, ref=refN)  # 3 six-lights
    B.window([X0, YR1], [X0, RY1], 0.5, 1.1, 1.05, 2.35, mullions=2, ref=refN)   # nine-light W
    B.window([0.6, RY1], [0.6, YR1], 0.78, 1.0, 1.1, 2.3, mullions=2, ref=refN)  # nine-light E
    B.door([0.6, RY1], [0.6, YR1], 0.30, w=0.9, h0=0.15, h1=2.3, ref=refN)       # porch entry
    # north wall east of porch: single windows both floors (upper in gable)
    B.window([0.6, RY1], [X1, RY1], 0.55, 0.95, 1.15, 2.75, ref=refR)
    B.window([0.6, RY1], [X1, RY1], 0.55, 0.9, 4.6, 6.1, ref=refR)
    # --- east wall: paired ground windows at junction, small fixed, 2nd singles,
    # north-projecting gable fixed light + 2/2 above
    eastR = ([X1, YSPLIT], [X1, RY1])
    for dt in (-0.035, 0.035):
        shutter_win(eastR[0], eastR[1], 0.10 + dt, 0.85, 1.15, 2.8, refR)
    B.window(eastR[0], eastR[1], 0.24, 0.7, 1.7, 2.6, ref=refR)     # small fixed
    shutter_win(eastR[0], eastR[1], 0.38, 0.95, 3.85, 5.45, refR)
    shutter_win(eastR[0], eastR[1], 0.60, 0.95, 3.85, 5.45, refR)
    B.window(eastR[0], eastR[1], 0.82, 0.8, 1.3, 2.5, ref=refR)     # N gable fixed, off-centre S
    shutter_win(eastR[0], eastR[1], 0.88, 0.9, 3.9, 5.5, refR)     # 2/2 above
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Dorsey Grocery and Residence", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF (not digitized)", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.78, 0.79, 0.76, 1],    # aluminum siding (tone inference, no photos)
             "roofColor": [0.42, 0.30, 0.24, 1],    # faux-brick red / brown asphalt / chimneys
             "accentColor": [0.14, 0.17, 0.20, 1],
             "eaveHeightM": R_EAVE, "totalHeightM": R_RIDGE + 0.7,
             "heightNote": "Manual TEXT-ONLY model (Photos PDF = NPS Unknown Asset placeholder); nomination S7 + Overture footprint 9.18x24.65m; heights by story count, ML 5.25m blended."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
