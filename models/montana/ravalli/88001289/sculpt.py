#!/usr/bin/env python3
"""MANUAL bespoke model: Drinkenberg's, F. H., First Home (88001289), Hamilton.

Hand-sculpted from nomination description + Photos PDF p.1 viewed
(single photo, view toward N-NW from SE; cache-first), NOT the generic
generator. No photo textures.
Evidence: c.1895 1.5-story Queen Anne brick cottage (common bond) on
random rubble stone foundation; basically square plan with varied
projecting bays; octagonal turret on SE corner with steep tent/
pyramidal roof in decorative shingles, tall windows each level with
stained-glass surrounds / multi-pane lites above on upper turret;
square bay projecting east toward N. 2nd St.; bays/hips/dormers steep
12/12 roofs, asphalt shingles; broad frieze + horizontal soffit wraps
house, sculptured moulded fascia; very tall narrow double-hung windows
with flattened arches, concrete sills, doorways similar; small shed
dormer projecting south, double-hung windows in gable dormer; gable
ends imbricated shingles; south entry toward Franklin St. with five
concrete risers, pipe rail, fiberglass shed cover; sculptured relief
panel wood door faces 2nd St. (east), doorway into bay near 2nd St.
infilled; wraparound porch REMOVED in 1940s (joist ends in brick) --
not rebuilt. Photo p.1: south gable left with imbricated gable + tall
window, shed dormer band centre-left, chimney behind turret, turret
dominant centre, east square bay right with its own gable and door.
Footprint: detailed OSM polygon (26 pts, 15.7x16.9m) used as massing
guide: main block x[-6.5,5.2] y[-6.6,4.6], turret arc SE centred
~(5.6,-4.9), east bay x[5.2,8.35] y[-0.9,4.35], NW rear wing
x[-7.25,-1.7] y[4.6,8.55], south entry projection x[-0.95,1.8]
y[-8.25,-6.5]. Decomposition of the polygon into these volumes and
roof topology (cross-gables) is interpretation of text+photo.
Heights: ML height 6.21m; eave 4.7 (tall ground windows + frieze),
main ridge 8.3 (12/12), turret tent apex 11.4 (photo proportion;
generic total was 12.13).
Plan: x=east, y=north, footprint centroid origin; glTF [x,h,-y].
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'55d0ee0d-c878-4a40-8e19-aeae83a58583','version':2,
  'outline':[[-114.1583992,46.2536161],[-114.1583931,46.2535637],[-114.1583439,46.2535664],[-114.158342,46.2535503],[-114.158306,46.2535524],[-114.1583082,46.253571],[-114.1582784,46.2535727],[-114.1582646,46.2535661],[-114.1582442,46.2535659],[-114.1582338,46.2535746],[-114.1582324,46.2535863],[-114.1582413,46.2535984],[-114.1582532,46.2536013],[-114.1582627,46.2536005],[-114.1582503,46.2536165],[-114.1582206,46.253618],[-114.1582256,46.2536647],[-114.1583194,46.2536599],[-114.1583198,46.2536641],[-114.1583236,46.2536688],[-114.1583294,46.2536714],[-114.1583393,46.2536705],[-114.1583474,46.2536678],[-114.1583515,46.2537032],[-114.1584242,46.2536992],[-114.1584144,46.2536152],[-114.1583992,46.2536161]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "88001289", "55d0ee0d-c878-4a40-8e19-aeae83a58583"
EAVE, RIDGE, TURRET_TOP = 4.7, 8.3, 11.4

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def box_walls(x0, x1, y0, y1, h0, h1, mat="wall"):
        ref = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref
    def gable_roof(x0, x1, y0, y1, eave, top, axis, over=0.42, gmat="roof"):
        # gmat=trim: imbricated-shingle gable ends read lighter than brick
        x0 -= over; x1 += over; y0 -= over; y1 += over
        if axis == "y":
            rx = (x0 + x1) / 2
            g.quad("roof", P([x1, y0], eave), P([x1, y1], eave), P([rx, y1], top), P([rx, y0], top), u=4, v=2)
            g.quad("roof", P([x0, y1], eave), P([x0, y0], eave), P([rx, y0], top), P([rx, y1], top), u=4, v=2)
            for y in (y0 + over, y1 - over):
                g.triangle(gmat, P([x0 + over, y], eave), P([x1 - over, y], eave), P([rx, y], top))
        else:
            ry = (y0 + y1) / 2
            g.quad("roof", P([x0, y0], eave), P([x1, y0], eave), P([x1, ry], top), P([x0, ry], top), u=4, v=2)
            g.quad("roof", P([x1, y1], eave), P([x0, y1], eave), P([x0, ry], top), P([x1, ry], top), u=4, v=2)
            for x in (x0 + over, x1 - over):
                g.triangle(gmat, P([x, y0 + over], eave), P([x, y1 - over], eave), P([x, ry], top))
    def tall_win(a, b, t, ref, w=0.85, h0=1.05, h1=3.45):
        # tall narrow 1/1 with flattened arch: arch window, shallow crown
        B.arch(a, b, t, w, h0, h1, mat="accent", ref=ref, mullion=True)
        B.rect(a, b, t, w, (h0 + h1) / 2 + 0.45, (h0 + h1) / 2 + 0.53, "trim", 0.09, ref)

    # ================= main block + stone foundation + frieze =================
    MX0, MX1, MY0, MY1 = -6.5, 5.2, -6.6, 4.6
    box_walls(MX0, MX1, MY0, MY1, 0, 0.75, "roof")                    # rubble stone
    refM = box_walls(MX0, MX1, MY0, MY1, 0.75, EAVE)
    for a, b in [([MX0, MY0], [MX1, MY0]), ([MX1, MY0], [MX1, MY1]),
                 ([MX1, MY1], [MX0, MY1]), ([MX0, MY1], [MX0, MY0])]:
        B.strip(a, b, EAVE - 0.42, EAVE, "trim", 0.16, refM)          # broad frieze/soffit
    # cross-gabled steep roof: main ridge E-W + south gable wing (photo left)
    gable_roof(MX0, MX1, MY0, MY1, EAVE, RIDGE, axis="x")
    gable_roof(MX0, -1.1, MY0, 1.2, EAVE, RIDGE - 0.25, axis="y")
    # chimney behind turret (photo centre)
    g.box("wall", [0.4, RIDGE - 0.2, 1.0], [0.62, 1.9, 0.62])
    g.box("trim", [0.4, RIDGE + 0.78, 1.0], [0.78, 0.14, 0.78])
    # shed dormer projecting south (photo centre-left band of 3 windows)
    refD = box_walls(-0.7, 2.3, -5.05, -2.6, 5.05, 6.75)
    g.quad("roof", P([-0.95, -5.35], 6.75), P([2.55, -5.35], 6.75),
           P([2.55, -2.3], 7.55), P([-0.95, -2.3], 7.55), u=3, v=1)
    for t in (0.22, 0.5, 0.78):
        B.window([-0.7, -5.05], [2.3, -5.05], t, 0.72, 5.35, 6.6, ref=refD)
    # gable dormer on north slope (inference from text, unseen in photo)
    refD2 = box_walls(-0.2, 1.5, 2.6, 4.35, 5.15, 6.6)
    gable_roof(-0.2, 1.5, 2.6, 4.35, 6.6, 7.5, axis="y", over=0.22, gmat="roof")
    B.window([-0.2, 4.35], [1.5, 4.35], 0.5, 0.8, 5.45, 6.5, ref=refD2)
    # main fenestration
    south = ([MX0, MY0], [MX1, MY0])
    tall_win(south[0], south[1], 0.16, refM)                          # under S gable
    tall_win(south[0], south[1], 0.34, refM)
    B.window(south[0], south[1], 0.25, 0.8, 5.6, 7.0, ref=refM)       # S gable window
    west = ([MX0, MY1], [MX0, MY0])
    for t in (0.30, 0.62):
        tall_win(west[0], west[1], t, refM)
    north = ([MX1, MY1], [MX0, MY1])
    for t in (0.18, 0.42):
        tall_win(north[0], north[1], t, refM)

    # ================= octagonal SE turret, tent roof =================
    TC, TR = (5.55, -4.85), 2.02
    oct_pts = [[TC[0] + TR * math.cos(math.radians(22.5 + 45 * i)),
                TC[1] + TR * math.sin(math.radians(22.5 + 45 * i))] for i in range(8)]
    for i in range(8):
        a, b = oct_pts[i], oct_pts[(i + 1) % 8]
        B.wall(a, b, 0.75, "roof", 0.0, 0.0, list(TC))                # stone base
        B.wall(a, b, 5.85, "wall", 0.75, 0.0, list(TC))
        B.strip(a, b, 5.45, 5.85, "trim", 0.14, list(TC))             # frieze ring
        # tall window each exposed facet, both levels (upper stained-glass)
        ang = math.radians(45 * i)
        if math.cos(ang) > -0.75 and math.sin(ang) < 0.75:            # skip NW facets in block
            tall_win(a, b, 0.5, list(TC), w=0.78, h0=1.05, h1=3.5)
            B.arch(a, b, 0.5, 0.78, 4.05, 5.55, mat="accent", ref=list(TC), mullion=True)
            B.rect(a, b, 0.5, 0.78, 5.05, 5.13, "trim", 0.09, list(TC))  # multi-pane lite band
    # tent roof: 8 triangular facets to apex + eave flare ring
    for i in range(8):
        a, b = oct_pts[i], oct_pts[(i + 1) % 8]
        def flare(p):
            return [TC[0] + (p[0] - TC[0]) * 1.13, TC[1] + (p[1] - TC[1]) * 1.13]
        g.triangle("roof", P(flare(a), 5.85), P(flare(b), 5.85), P(list(TC), TURRET_TOP))
    g.box("trim", [TC[0], TURRET_TOP + 0.08, -TC[1]], [0.16, 0.3, 0.16])  # finial stub

    # ================= east square bay toward N. 2nd St. =================
    BX0, BX1, BY0, BY1 = 5.0, 8.35, -0.9, 4.35
    box_walls(BX0, BX1, BY0, BY1, 0, 0.75, "roof")
    refB = box_walls(BX0, BX1, BY0, BY1, 0.75, EAVE - 0.25)
    for a, b in [([BX0, BY0], [BX1, BY0]), ([BX1, BY0], [BX1, BY1]), ([BX1, BY1], [BX0, BY1])]:
        B.strip(a, b, EAVE - 0.67, EAVE - 0.25, "trim", 0.16, refB)
    gable_roof(BX0 - 0.6, BX1, BY0, BY1, EAVE - 0.25, RIDGE - 0.85, axis="x")
    B.window([BX1, BY0], [BX1, BY1], 0.5, 0.8, 5.35, 6.6, ref=refB)   # E gable window
    # relief-panel wood door faces 2nd St. (east) + infilled bay doorway panel
    B.door([BX1, BY0], [BX1, BY1], 0.30, w=1.0, h0=0.8, h1=3.15, ref=refB, transom_h=0.45)
    B.steps([BX1, BY0], [BX1, BY1], 0.30, w=1.4, top=0.8, nsteps=4, ref=refB)
    B.rect([BX1, BY0], [BX1, BY1], 0.72, 0.95, 0.85, 3.1, "wall", 0.06, refB)  # infilled
    tall_win([BX0, BY0], [BX1, BY0], 0.62, refB)                      # south face (photo door bay)
    tall_win([BX1, BY1], [BX0, BY1], 0.5, refB)                       # north face

    # ================= NW rear wing =================
    WX0, WX1, WY0, WY1 = -7.25, -1.7, 4.55, 8.55
    box_walls(WX0, WX1, WY0, WY1, 0, 0.65, "roof")
    refW = box_walls(WX0, WX1, WY0, WY1, 0.65, 3.95)
    gable_roof(WX0, WX1, WY0, WY1, 3.95, 6.9, axis="y")
    B.window([WX0, WY1], [WX1, WY1], 0.5, 0.85, 4.5, 5.9, ref=refW)   # N gable window
    tall_win([WX0, WY1], [WX1, WY1], 0.30, refW, h1=3.2)
    for t in (0.35, 0.7):
        tall_win([WX0, WY1], [WX0, WY0], t, refW, h1=3.2)
    B.door([WX1, WY0], [WX1, WY1], 0.5, w=0.95, h0=0.55, h1=2.75, ref=refW)

    # ================= south entry (Franklin St.) =================
    EX0, EX1, EY0, EY1 = -0.95, 1.8, -8.25, -6.5
    refE = box_walls(EX0, EX1, EY0, EY1, 0, 2.95)
    g.quad("trim", P([EX0 - 0.18, EY0 - 0.22], 3.02), P([EX1 + 0.18, EY0 - 0.22], 3.02),
           P([EX1 + 0.18, EY1 + 0.3], 3.42), P([EX0 - 0.18, EY1 + 0.3], 3.42), u=2, v=1)  # fiberglass shed cover
    B.door([EX0, EY0], [EX1, EY0], 0.5, w=1.0, h0=0.85, h1=2.85, ref=refE)
    B.steps([EX0, EY0], [EX1, EY0], 0.5, w=1.6, top=0.85, nsteps=5, ref=refE)  # five risers
    tall_win([EX1, EY0], [EX1, EY1], 0.5, refE, w=0.7, h0=1.2, h1=2.7)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("brick")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Drinkenberg's, F. H., First Home", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.52, 0.32, 0.24, 1],    # brick (B&W photo; tone inference)
             "roofColor": [0.34, 0.32, 0.30, 1],    # asphalt shingle / stone foundation
             "accentColor": [0.15, 0.19, 0.23, 1],
             "eaveHeightM": EAVE, "totalHeightM": TURRET_TOP + 0.23,
             "heightNote": "Manual model from nomination description+photo p.1; Overture footprint decomposition, eave 4.7/ridge 8.3/turret 11.4m by 12/12 pitch + photo proportion (ML height 6.21m)."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
