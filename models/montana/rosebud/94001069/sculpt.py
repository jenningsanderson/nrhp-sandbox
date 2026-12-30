#!/usr/bin/env python3
"""MANUAL bespoke model: Wiley, Clark & Greening Bank (94001069), Main St,
Ingomar. Read Section 7 narrative (continuation pp.1-2) from
.cache-nrhp-text/94001069.txt and viewed Photos PDF all 12 pp. (p.1 east
elevation bank at left, p.3 south+east corner with Jersey Lilly sign, p.5
south elevation, p.7 interior, pp.9/11 rear outhouses - not resources).
Cache-first, no NPS fetch.
Evidence: tall-ceilinged one-story rectangular brick, partial basement;
southern 25x30 ft (1914) + north addition = 50x30 ft total (15.2x9.1 m);
cream Hebron brick primary, darker tan/clay brick cornice, string course and
wainscot to sill height with projecting sloped rowlock; flat roof concealed
behind parapet flaring with six courses corbeled brick; in-plane soldier
courses above all openings; long string course + projecting rowlock above
east windows/door; south elevation three symmetrical windows+transoms; east
five windows + entrance door near SE corner, pattern from south
door-wide-narrow, narrow-wide-narrow, all monumental height (narrow with
transoms); west rear wall red common brick; north wall abuts J.A. Bookman
store; concrete substructure; vernacular board-and-batten porch added along
south+east elevations (shed roof on posts, deck), modern hanging sign.
FOOTPRINT MISMATCH (flagged, major): matched OSM polygon is 23.4x~7.5 m
long east-west, which cannot be the 15.2 (N-S) x 9.1 (E-W) ft-dimensioned
bank alone - it appears to merge the bank with the adjacent east-west row /
Bookman store. Model sculpts the true 15.2x9.1 m bank anchored at the
footprint's SE corner (entry corner), extending north beyond the polygon;
exact position is inference. Height: parapet 5.4 m inferred (tall ceiling,
photo porch/parapet ratio; no Overture height). No photo textures, sign
panel only (no lettering).
Palette: wall=cream brick, roof=tan/red brick trim, trim=cream wood,
accent=dark glass/porch roof.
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
 {'gersId':'56b80823-d467-43b8-b581-78cde6bc14eb','version':1,
  'outline':[[-107.3738553,46.5775051],[-107.3738603,46.5775723],[-107.3741606,46.5775618],[-107.3741572,46.577516],[-107.3740854,46.5775185],[-107.3740838,46.5774971],[-107.3738553,46.5775051]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "94001069", "56b80823-d467-43b8-b581-78cde6bc14eb"
PARAPET = 5.4
# true bank dims anchored SE corner of footprint (11.0,-3.4)
X0, X1, Y0, Y1 = 1.9, 11.0, -3.4, 11.8
REFC = ((X0+X1)/2, (Y0+Y1)/2)

class B(Builder):
    def monumental(self, a, b, t, w, ref=REFC, transom=True):
        """Tall wood-framed opening, soldier course above (tan brick band)."""
        self.window(a, b, t, w, 1.15, 3.95, mullions=0, transom=transom, ref=ref)
        self.rect(a, b, t, w+0.3, 4.02, 4.3, "roof", 0.1, ref)  # soldier course

def build():
    pts, _ = footprint(GERS)
    b = B(pts)
    south = ((X0, Y0), (X1, Y0)); east = ((X1, Y0), (X1, Y1))
    north = ((X1, Y1), (X0, Y1)); west = ((X0, Y1), (X0, Y0))
    for a, bb in (south, east, north, west):
        b.wall(a, bb, PARAPET, "wall", 0.0, 0.0, REFC)
        # tan wainscot to sill height + projecting rowlock cap
        b.strip(a, bb, 0.0, 1.08, "roof", 0.07, REFC)
        b.strip(a, bb, 1.08, 1.22, "roof", 0.13, REFC)
        # corbeled parapet: six courses flaring outward (stepped strips)
        for i in range(3):
            b.strip(a, bb, PARAPET-0.62+i*0.2, PARAPET-0.42+i*0.2, "wall",
                    0.08+i*0.07, REFC)
        b.strip(a, bb, PARAPET-0.04, PARAPET+0.08, "roof", 0.3, REFC)
    # west rear wall red common brick (overlay in tan/red mat)
    b.wall(west[0], west[1], PARAPET-0.62, "roof", 1.22, 0.045, REFC)
    b.box_at(REFC, [X1-X0-0.5, 0.16, Y1-Y0-0.5], PARAPET-0.35, "accent")  # flat roof
    # string course + rowlock above east openings; same band south
    for a, bb in (east, south):
        b.strip(a, bb, 4.42, 4.62, "roof", 0.1, REFC)
        b.strip(a, bb, 4.62, 4.76, "roof", 0.16, REFC)
    # south: three symmetrical monumental windows with transoms
    for t in (0.22, 0.5, 0.78):
        b.monumental(south[0], south[1], t, 1.55)
    # east from south: entry door, wide, narrow, narrow, wide, narrow
    b.door(east[0], east[1], 0.09, w=1.15, h0=0.35, h1=3.35, ref=REFC, transom_h=0.6)
    b.rect(east[0], east[1], 0.09, 1.45, 4.02, 4.3, "roof", 0.1, REFC)
    for t, w in [(0.27, 1.85), (0.44, 0.95), (0.60, 0.95), (0.76, 1.85), (0.92, 0.95)]:
        b.monumental(east[0], east[1], t, w)
    # west rear: two small windows + basement openings; north party wall plain
    for t in (0.35, 0.7):
        b.window(west[0], west[1], t, 0.95, 2.2, 3.8, ref=REFC)
        b.window(west[0], west[1], t, 0.85, 0.3, 0.95, ref=REFC)
    b.window(south[0], south[1], 0.5, 0.85, 0.3, 0.95, ref=REFC)

    # --- vernacular porch wrapping south + east: deck, posts, shed roof ---
    # south porch
    b.box_at(((X0+X1)/2, Y0-1.15), [X1-X0+0.6, 0.32, 2.3], 0.18, "roof")
    b.box_at((X1+1.15, (Y0+Y1)/2), [2.3, 0.32, Y1-Y0+0.6], 0.18, "roof")
    for x in (X0+0.25, 4.2, 6.45, 8.7, X1+2.05):
        b.column((x, Y0-2.15), 0.11, 0.3, 2.9, "accent")
    for y in (Y0+0.25, 0.6, 3.6, 6.6, 9.6, Y1-0.25):
        b.column((X1+2.15, y), 0.11, 0.3, 2.9, "accent")
    # sloped shed roofs (accent = weathered boards/metal in photo)
    b.g.quad("accent", P([X0-0.3, Y0+0.15], 3.62), P([X1+2.45, Y0+0.15], 3.62),
             P([X1+2.45, Y0-2.45], 2.9), P([X0-0.3, Y0-2.45], 2.9), u=4, v=1)
    b.g.quad("accent", P([X1+0.15, Y1+0.3], 3.62), P([X1+0.15, Y0-0.3], 3.62),
             P([X1+2.45, Y0-0.3], 2.9), P([X1+2.45, Y1+0.3], 2.9), u=4, v=1)
    # board-and-batten skirt hint at porch ends
    b.box_at((X0+0.1, Y0-1.15), [0.12, 1.5, 2.2], 1.05, "accent")
    # hanging sign panel at SE corner (Jersey Lilly; lettering not modeled)
    b.column((X1+2.3, Y0-2.3), 0.09, 0.0, 5.1, "accent")
    b.box_at((X1+1.35, Y0-2.3), [2.0, 0.09, 0.09], 5.0, "accent")
    b.box_at((X1+1.35, Y0-2.3), [1.85, 0.95, 0.09], 4.42, "accent")
    b.box_at((X1+1.35, Y0-2.36), [1.6, 0.72, 0.05], 4.42, "trim")
    return b

def main():
    b = build()
    write_model(REF, "Wiley, Clark & Greening Bank", GERS, b,
                [0.82, 0.74, 0.58, 1], [0.62, 0.44, 0.30, 1], [0.36, 0.33, 0.30, 1],
                PARAPET, PARAPET+0.1,
                "Manual model from nomination Section 7 + photos; footprint mismatch flagged "
                "(OSM 23.4x7.5m E-W merges adjacent row), true 15.2x9.1m bank anchored at "
                "footprint SE corner, parapet 5.4m inferred.",
                texture="brick")

if __name__ == "__main__":
    main()
