#!/usr/bin/env python3
"""MANUAL bespoke: Other C. Wamsley House (88001285), Hamilton, 1909.
Read nomination text (Hamilton MRA inventory #11) + Photos p.1 viewed,
caption p.2 'VIEW - EAST / NE'. Evidence: large two-story wood-frame
OCTAGONAL plan on rubble stone foundation; wraparound front porch, hip
roof, Doric columns on concrete cut-stone pillars, square-spindle
handrail, wood decking; front door oval glass lite; asbestos siding
wavy bottom 10in exposure; windows pairs of 6/1 double-hung or triples,
wide trim w/ cornice moldings; boxed second-story soffit; small shed
dormer above door from attic; second-story triangular two-window bay
projecting at 90 degrees above main entry (Prairie feature); one-story
infilled former porch at back. Photo p.1 (from E/NE): porch wraps E, NE,
SE facets and returns N/S; stone piers + white spindle railing + lattice
skirt; paired windows NE facet both floors; tall centre window in the
triangular bay; low-pitched octagonal hip roof, small shed dormer with
3 small lights near ridge on east slope. Neighbour house at left not modeled.
Footprint: OSM octagon 13.2x13.3m incl. porch (fits evidence); body inset
~1.9m for porch depth. Heights: Overture ML 3.81m is porch-roof reading,
rejected for a 2-story house; eave 6.4m / ridge 8.35m by text+photo proportion.
Principal facade EAST (caption view east/NE; 200 N. 5th St frontage).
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
 {'gersId':'7f7138f9-0b66-4de1-98eb-4b999138a400','version':2,
  'outline':[[-114.1615293,46.2481023],[-114.1615924,46.2480447],[-114.1615898,46.2480238],[-114.1615243,46.2479878],[-114.1614907,46.2479878],[-114.1614629,46.2480116],[-114.1614554,46.2480122],[-114.1614217,46.2480412],[-114.1614234,46.2480808],[-114.1614688,46.2481081],[-114.1615293,46.2481023]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001285", "7f7138f9-0b66-4de1-98eb-4b999138a400"
EAVE, TOTAL = 6.4, 8.35

def octagon(cx, cy, apothem):
    """Regular octagon, flat faces on cardinal directions, CCW from east face south end."""
    a = apothem; f = a * math.tan(math.pi / 8)  # half facet width
    return [[cx + a, cy - f], [cx + a, cy + f], [cx + f, cy + a], [cx - f, cy + a],
            [cx - a, cy + f], [cx - a, cy - f], [cx - f, cy - a], [cx + f, cy - a]]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0.0, 0.0)
    body = octagon(-0.2, 0.0, 4.55)          # 9.1m flat-to-flat, facet 3.77m
    porch = octagon(-0.2, 0.0, 6.35)         # porch outer line, ~footprint
    # facets: 0=E 1=NE 2=N 3=NW 4=W 5=SW 6=S 7=SE
    def facet(poly, i): return poly[i], poly[(i + 1) % 8]
    # stone foundation + body walls, asbestos siding (clapboard texture)
    for i in range(8):
        a, bb = facet(body, i)
        B.wall(a, bb, 0.55, "trim", 0, 0.06)               # rubble stone base
        B.wall(a, bb, EAVE, "wall", 0.4, 0)
        B.strip(a, bb, EAVE - 0.32, EAVE, "trim", 0.14)   # boxed soffit/fascia
        B.strip(a, bb, 3.35, 3.52, "trim", 0.05)          # floor band
    # octagonal hip roof: eave ring (overhang) to small flat top
    eave_ring = octagon(-0.2, 0.0, 5.05); top_ring = octagon(-0.2, 0.0, 1.55)
    for i in range(8):
        a, bb = facet(eave_ring, i); c, d = facet(top_ring, i)
        B.roof_quad("roof", (a, EAVE), (bb, EAVE), (d, TOTAL), (c, TOTAL))
    for i in range(8):  # flat cap
        a, bb = facet(top_ring, i)
        g.triangle("roof", P([-0.2, 0.0], TOTAL), P(a, TOTAL), P(bb, TOTAL), normal=[0, 1, 0])
    # windows: paired 6/1 double-hung per facet, both floors (text)
    for i in range(8):
        a, bb = facet(body, i)
        if i == 0:
            continue  # east: door + triangular bay below
        for t in (0.32, 0.68):
            B.rect(a, bb, t, 0.78, 1.05, 2.75, mullions=0)
            B.rect(a, bb, t, 0.78, 4.05, 5.75, mullions=0)
    # east ground: oval-lite front door centre, flanking narrow windows
    a, bb = facet(body, 0)
    B.door(a, bb, 0.5, w=1.05, h0=0.55, h1=2.75, transom=False)
    B.disc(a, bb, 0.5, 0.42, 2.25, "trim", 0.10)          # oval lite
    for t in (0.14, 0.86):
        B.rect(a, bb, t, 0.6, 1.05, 2.75, mullions=0)
    # triangular 90-degree bay, 2nd story east, above door (Prairie feature):
    # pointed bay projecting 0.85m, two window faces meeting at apex
    apex = [4.35 + 0.85, 0.0]; bl = [4.35, -1.05]; br = [4.35, 1.05]
    for seg in [(bl, apex), (apex, br)]:
        B.wall(seg[0], seg[1], 6.05, "wall", 3.55, 0)
        B.strip(seg[0], seg[1], 3.45, 3.62, "trim", 0.08)
        B.rect(seg[0], seg[1], 0.52, 0.95, 4.0, 5.8, mullions=0)
    g.triangle("roof", P(bl, 6.05), P(br, 6.05), P(apex, 6.05), normal=[0, 1, 0])
    # small shed dormer on east roof slope above door, 3 small lights (photo)
    dx = 2.55  # dormer front plane x, on slope below ridge
    dface = ([dx, -0.95], [dx, 0.95])
    B.wall(dface[0], dface[1], 8.55, "wall", 7.35, 0)
    for t in (0.22, 0.5, 0.78):
        B.rect(dface[0], dface[1], t, 0.42, 7.7, 8.35, mullions=0)
    for sy in (-0.95, 0.95):  # cheeks
        B.roof_quad("wall", ([dx, sy], 7.35), ([0.9, sy], 8.45), ([0.9, sy], 8.62), ([dx, sy], 8.55))
    B.roof_quad("roof", ([dx + 0.25, -1.1], 8.62), ([dx + 0.25, 1.1], 8.62),
                ([0.75, 1.1], 8.78), ([0.75, -1.1], 8.78))  # shed cap
    # wraparound porch: E, NE, SE facets + returns on N, S (photo)
    porch_facets = [0, 1, 2, 6, 7]
    for i in porch_facets:
        a, bb = facet(porch, i)
        # deck + lattice skirt
        ba, bbb = facet(body, i)
        B.roof_quad("trim", (a, 0.62), (bb, 0.62), (bbb, 0.62), (ba, 0.62))
        B.wall(a, bb, 0.62, "trim", 0.05, -0.05)
        # hip porch roof: outer eave 3.25 to body wall 3.85
        oa = [a[0] + (a[0] + 0.2) * 0.045, a[1] * 1.045]; ob = [bb[0] + (bb[0] + 0.2) * 0.045, bb[1] * 1.045]
        B.roof_quad("roof", (oa, 3.22), (ob, 3.22), (bbb, 3.66), (ba, 3.66))
        B.strip(a, bb, 3.02, 3.24, "trim", 0.10)          # porch fascia
        # spindle railing: top/bottom rails + spindles (gap at east steps)
        B.strip(a, bb, 1.42, 1.52, "trim", -0.02)
        B.strip(a, bb, 0.68, 0.76, "trim", -0.02)
        n = 16
        for k in range(n + 1):
            t = k / n
            if i == 0 and 0.36 < t < 0.64:
                continue  # entry opening
            x = a[0] + (bb[0] - a[0]) * t; y = a[1] + (bb[1] - a[1]) * t
            g.box("trim", [x, 1.09, -y], [0.045, 0.72, 0.045])
    # stone piers + Doric columns at porch corners / facet divisions
    pier_pts = [porch[i] for i in (0, 1, 2, 3, 6, 7)] + [[6.15, 0.0]]
    for x, y in pier_pts:
        if abs(y) < 0.01:  # flanking steps, offset pair instead
            for yy in (-1.15, 1.15):
                g.box("trim", [x, 0.55, -yy], [0.55, 1.1, 0.55])
                B.column(x, yy, 1.1, 3.05, r=0.13)
            continue
        g.box("trim", [x, 0.55, -y], [0.58, 1.1, 0.58])   # cut-stone pillar
        B.column(x, y, 1.1, 3.05, r=0.13)                  # Doric column
    # entry steps east
    a, bb = facet(porch, 0)
    B.steps(a, bb, 0.5, w=2.0, top=0.62, n=3)
    # one-story infilled rear porch (west), shorter, paired windows, stoop
    B.box("wall", -6.55, -4.55, -1.9, 1.9, 0.3, 2.85)
    B.hip(-6.55, -4.55, -1.9, 1.9, 2.85, 3.55, 0.9, over=0.18)
    west = ([-6.55, 1.9], [-6.55, -1.9])
    for t in (0.35, 0.65):
        B.rect(west[0], west[1], t, 0.75, 1.0, 2.4, mullions=0)
    B.steps(west[0], west[1], 0.5, w=1.4, top=0.45, n=3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Wamsley, Other C., House", GERS, B,
        [0.81, 0.79, 0.72, 1], [0.34, 0.32, 0.30, 1], [0.16, 0.19, 0.22, 1],
        EAVE, 8.8,
        "Manual bespoke from nomination text + Photos p.1 viewed (caption p.2 view east/NE). "
        "2-story octagonal wood-frame house, asbestos siding, wraparound hip-roof porch on Doric "
        "columns over cut-stone piers, spindle railing, triangular 2nd-story bay above east door, "
        "small shed dormer on east slope, octagonal hip roof, 1-story infilled rear porch west. "
        "Eave 6.4m/ridge 8.35m by text+photo; Overture ML height 3.81m rejected (porch-roof reading). "
        "Footprint octagon incl porch fits. No generator, no photo textures.",
        texture="clapboard")
