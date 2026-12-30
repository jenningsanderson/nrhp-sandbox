#!/usr/bin/env python3
"""MANUAL bespoke model: Arvon Block (91001446), 114-116 First Ave. S.,
Great Falls. Read Section 7 + continuation pp.1-2 from cache
.cache-nrhp-text/91001446.txt and viewed Photos PDF all 12 pp.
(p.1 NW corner, p.3 NE corner, p.5 SW, p.7 SE, p.9 north face entire,
p.11 north detail zoomed).
FOOTPRINT MISMATCH (flagged, major): matched Overture/OSM polygon is
79.6 x 46.4 m -- a whole downtown block incl. neighbours (Ryan
Mercantile west, Lighting Center east in photos). The Arvon itself is
rectangular masonry, eastern hotel portion 30 x 100 ft (9.1 x 30.5 m)
three full stories, western livery-stable portion two stories over
basement, false parapet to third-story level unifying the north
facade, continuous cornice. Model therefore sculpts a 24 m wide x
30.5 m deep Arvon block anchored to the footprint's north street edge
(y=21.1) and centred near the NRHP point, NOT the whole polygon;
exact E-W position within the block is inference. North facade red
brick common bond, other walls rubble stone; segmentally-arched
1-over-1 upper windows, rusticated sandstone sills/bases, brick
pilasters defining east/central/west bays, metal cornice with paired
shamrock/bracket motif + large bracket units over pilasters, painted
ARVON BLOCK sign centre parapet (panel only, no photo texture/text
geometry beyond panel). Ground north: east storefront recessed entry,
iron columns + I-beam, kick panels; hotel pair glass doors + square
transom under segmental arch; central office front (1969 metal
paneling, small casement); wide segmental stable doorway (roll-up
door); west office 4-pane window + paneled door. East rubble wall
steps down to rear, 3 chimney bases, filled 3rd-story openings;
south rubble/concrete, infilled windows, rear stable doorway infilled,
fire escape; SW corner red brick. Heights: Overture ML 6.71 m is a
block average, not used; parapet 11.2 m from 3-story massing + photo
proportions (labeled inference).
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'b381096d-4db2-477f-8344-ba883f79effa','version':2,
  'outline':[[-111.304858,47.503685],[-111.304401,47.503682],[-111.304394,47.504095],[-111.305447,47.504102],[-111.305452,47.503762],[-111.304857,47.503758],[-111.304858,47.503685]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "91001446", "b381096d-4db2-477f-8344-ba883f79effa"
PARAPET = 11.2
X0, X1, Y0, Y1 = -12.0, 12.0, -9.4, 21.1   # Arvon sub-block in footprint
XE = 2.86                                  # east hotel 30 ft wide

class B(Builder):
    def face(self, a, b, h0, h1, mat, ref=(0, 5)):
        self.wall(a, b, h1, mat, h0, 0.0, ref)
    def fire_escape(self, a, b, t, ref):
        n, L = self.outward(a, b, ref)
        cx = a[0] + (b[0] - a[0]) * t; cy = a[1] + (b[1] - a[1]) * t
        yaw = math.atan2(-(b[1] - a[1]) / L, (b[0] - a[0]) / L)
        for h in (4.55, 7.85):
            self.g.box("accent", [cx + n[0] * 0.55, h, -(cy + n[1] * 0.55)], [2.6, 0.09, 1.1], yaw=yaw)
            self.rect(a, b, t, 2.6, h + 0.85, h + 0.95, "accent", 1.08, ref)
        for i in range(7):  # stair flight between platforms
            tt = t + (i - 3) * 0.32 / L
            self.rect(a, b, tt, 0.3, 4.7 + i * 0.45, 4.82 + i * 0.45, "accent", 0.55, ref)

def build():
    pts, _ = footprint(GERS)
    b = B(pts); ref = (0.0, 5.0)
    # masses: east 3-story, central/west 2-story (roof behind parapet)
    # north red-brick facade full width to parapet (false parapet west)
    b.face((X0, Y1), (X1, Y1), 0, PARAPET, "wall", ref)
    # rubble stone side/rear walls
    b.face((X1, Y1), (X1, Y0), 0, 10.6, "roof", ref)          # east
    b.face((X1, Y0), (XE, Y0), 0, 10.6, "roof", ref)          # south-east 3st
    b.face((XE, Y0), (X0, Y0), 0, 8.7, "roof", ref)           # south-west 2st
    b.face((X0, Y0), (X0, Y1), 0, 8.7, "roof", ref)           # west (abuts neighbour)
    b.face((X0, Y1), (X0, Y1 - 0.1), 8.7, PARAPET, "wall", ref)
    # flat roofs behind parapet
    b.box_at(((XE + X1) / 2, (Y0 + Y1) / 2), [X1 - XE, 0.18, Y1 - Y0], 10.55, "roof")
    b.box_at(((X0 + XE) / 2, (Y0 + Y1) / 2), [XE - X0, 0.18, Y1 - Y0], 8.65, "roof")
    # parapet cap + metal cornice + brackets over pilasters (north)
    north = ((X0, Y1), (X1, Y1))
    b.strip(north[0], north[1], PARAPET - 0.55, PARAPET - 0.28, "trim", 0.16, ref)
    b.strip(north[0], north[1], PARAPET - 0.28, PARAPET, "accent", 0.22, ref)
    b.dentils(north[0], north[1], PARAPET - 0.85, ref, spacing=0.85)
    for x in (X0 + 0.4, -4.6, XE, X1 - 0.4):
        t = (x - X0) / (X1 - X0)
        b.pilaster(north[0], north[1], t, 0.75, 0.0, PARAPET - 0.55, "wall", 0.15, ref)
        b.rect(north[0], north[1], t, 0.85, 0.0, 0.85, "trim", 0.2, ref)  # rusticated base
        b.box_at((x, Y1 + 0.18), [0.7, 0.55, 0.4], PARAPET - 0.75, "trim")  # bracket unit
    # ARVON BLOCK sign panel, centre parapet (photo p.11)
    b.rect(north[0], north[1], 0.47, 3.6, 9.35, 10.2, "accent", 0.1, ref)
    b.rect(north[0], north[1], 0.47, 3.35, 9.45, 10.1, "trim", 0.12, ref)
    b.rect(north[0], north[1], 0.47, 3.1, 9.55, 10.0, "accent", 0.14, ref)
    # upper windows north: east 3 x 2 floors; central/west 4 tall (p.9)
    for x in (5.2, 7.6, 10.0):
        t = (x - X0) / (X1 - X0)
        b.arch(north[0], north[1], t, 1.05, 5.0, 7.2, ref=ref)
        b.arch(north[0], north[1], t, 1.05, 8.3, 10.3, ref=ref)
    for x in (-9.6, -6.9, -3.4, -0.2):
        t = (x - X0) / (X1 - X0)
        b.arch(north[0], north[1], t, 1.05, 5.5, 8.2, ref=ref)
    # ground north, east storefront: big windows, recessed entry, iron columns
    for x in (6.0, 10.2):
        b.window(north[0], north[1], (x - X0) / 24, 2.7, 1.0, 3.55, mullions=1, ref=ref)
        b.rect(north[0], north[1], (x - X0) / 24, 2.7, 0.25, 0.95, "accent", 0.09, ref)  # kick panel
    b.door(north[0], north[1], (8.1 - X0) / 24, w=1.5, h0=0.15, h1=2.9, ref=ref, transom_h=0.65)
    for x in (4.35, 11.55):
        b.column((x, Y1 + 0.22), 0.11, 0.15, 3.85, "accent")
    b.strip((XE, Y1), (X1, Y1), 3.85, 4.15, "accent", 0.18, ref)  # iron I-beam, east storefront only
    # hotel entrance pair glass doors + square transom, segmental arch
    b.arch(north[0], north[1], (3.35 - X0) / 24, 1.7, 0.15, 4.05, mat="accent", ref=ref)
    # central office front: 1969 metal paneling + small casement + door
    b.rect(north[0], north[1], (-1.9 - X0) / 24, 4.6, 0.15, 4.0, "trim", 0.06, ref)
    b.window(north[0], north[1], (-3.1 - X0) / 24, 0.9, 1.5, 2.6, ref=ref)
    b.door(north[0], north[1], (-0.9 - X0) / 24, w=0.95, h0=0.15, h1=2.7, ref=ref)
    # stable doorway segmental arch, roll-up door
    b.arch(north[0], north[1], (-6.2 - X0) / 24, 3.3, 0.1, 4.15, mat="accent", ref=ref)
    for i in range(5):
        b.rect(north[0], north[1], (-6.2 - X0) / 24, 3.1, 0.7 + i * 0.68, 0.78 + i * 0.68, "trim", 0.1, ref)
    # west office front: 4-pane window + paneled door
    b.window(north[0], north[1], (-10.1 - X0) / 24, 1.9, 1.15, 3.5, mullions=1, ref=ref)
    b.door(north[0], north[1], (-8.35 - X0) / 24, w=1.0, h0=0.15, h1=2.85, ref=ref, transom_h=0.45)
    b.fire_escape(north[0], north[1], (7.6 - X0) / 24, ref)  # photo p.9 north fire escape
    # east rubble wall: filled 3rd-story openings + chimney bases
    east = ((X1, Y1), (X1, Y0))
    for t in (0.25, 0.5, 0.75):
        b.rect(east[0], east[1], t, 1.0, 8.2, 10.2, "trim", 0.06, ref)
        b.box_at((X1 - 0.35, Y1 - t * (Y1 - Y0)), [0.7, 0.8, 0.7], 10.95, "roof")
    for t in (0.35, 0.65):
        b.window(east[0], east[1], t, 0.95, 5.0, 7.3, ref=ref)
    # south: infilled windows, rear stable door infilled, fire escape east
    south = ((X1, Y0), (X0, Y0))
    for x in (9.5, 6.5, 3.8):
        b.rect(south[0], south[1], (X1 - x) / 24, 1.0, 8.1, 10.1, "trim", 0.06, ref)
        b.window(south[0], south[1], (X1 - x) / 24, 1.0, 4.9, 7.2, ref=ref)
    for x in (-2.0, -6.0, -9.5):
        b.rect(south[0], south[1], (X1 - x) / 24, 1.0, 5.2, 7.6, "trim", 0.06, ref)
    b.rect(south[0], south[1], (X1 + 6.2) / 24, 3.0, 0.1, 3.6, "trim", 0.06, ref)  # infilled stable door
    b.fire_escape(south[0], south[1], (X1 - 6.5) / 24, ref)
    # west wall plain + SW red-brick corner windows
    west = ((X0, Y0), (X0, Y1))
    b.face((X0 - 0.02, Y0), (X0 - 0.02, Y0 + 6.0), 0, 8.7, "wall", ref)
    for t in (0.1, 0.22):
        b.window(west[0], west[1], t, 0.9, 4.9, 7.2, ref=ref)
    return b

def main():
    b = build()
    write_model(REF, "Arvon Block", GERS, b,
                [0.55, 0.30, 0.24, 1], [0.56, 0.51, 0.45, 1], [0.18, 0.20, 0.22, 1],
                PARAPET, PARAPET,
                "Manual model from nomination Section 7 + photos; footprint is whole block (mismatch flagged), "
                "Arvon sub-block 24x30.5m anchored to north edge, parapet 11.2m inferred, ML height 6.71m not used.",
                texture="brick")

if __name__ == "__main__":
    main()
