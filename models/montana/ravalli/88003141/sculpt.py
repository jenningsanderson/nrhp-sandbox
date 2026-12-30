#!/usr/bin/env python3
"""MANUAL bespoke: Popham Ranch (88003141), Corvallis -- matched building
only. Nomination is a 12-resource farmstead complex (9 contributing,
3 noncontributing); the Overture-matched footprint is ONE small building,
7.42x6.54m, ML height 2.27m, east of the main house cluster. Identity is
INFERRED, flagged: dimensions best fit Building #6 Garage (1935,
contributing) 'two bay, gable roofed garage, frame, drop siding with
corner boards, two overhead wooden panelled doors, 22x22ft' (6.7x6.7m).
Alternatives rejected on size/location: root cellar 14x16ft NE of second
house (separate footprint NW of house), laborer's residence 24x14ft at NE
corner (separate NE cluster), granary/first house/barns/machine shed all
far larger. All other contributing buildings (granary, first + second
houses, horse barn, root cellar, cow barn/shop, chicken house, laborer's
residence) are NOT modeled -- complex flagged.
Read Section 7 (all 12 resources) + viewed Photos PDF pp.1-28 (contact:
p.1 overview looking west, second residence pp.3,5,27, root cellar p.7,
first residence pp.9,11, third p.13, granary p.15, machine shed p.17,
garage/shop+machine p.19, horse barn p.21, laborer's p.25; captions even
pages). No photograph of Building #6 garage itself; all ranch buildings
'wood construction, painted white and clustered'. Door facade / gable
orientation not stated: doors placed on south (lane-facing) gable end,
ridge N-S, labelled inference. No side windows/doors stated, none invented.
Eave 2.55m (Overture ML 2.27m), ridge 4.15m by garage proportion.
Local: x east, y north. No generic generator, no photo textures.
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
 {'gersId':'4872de5f-e292-4f41-b440-141a7929b95f','version':2,
  'outline':[[-114.0921438,46.3458021],[-114.0922403,46.3458024],[-114.0922406,46.3457432],[-114.0921441,46.3457429],[-114.0921438,46.3458021]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "88003141", "4872de5f-e292-4f41-b440-141a7929b95f"
X0, X1, Y0, Y1 = -3.71, 3.71, -3.27, 3.27
EAVE, RIDGE = 2.55, 4.15

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    ctr = [0, 0]
    for a, b in [([X0, Y1], [X1, Y1]), ([X1, Y1], [X1, Y0]),
                 ([X1, Y0], [X0, Y0]), ([X0, Y0], [X0, Y1])]:
        B.wall(a, b, EAVE, "wall", 0, 0, ref=ctr)
        B.strip(a, b, 0.0, 0.32, "trim", 0.05, ref=ctr)      # concrete foundation
        B.strip(a, b, EAVE - 0.22, EAVE, "trim", 0.07, ref=ctr)  # eave/frieze board
    # corner boards (stated)
    for x, y in [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]:
        g.box("trim", [x, EAVE / 2, -y], [0.32, EAVE, 0.32])
    # gable roof, ridge N-S, asphalt shingle, overhang; white gable ends
    over = 0.38
    g.quad("roof", P([X1 + over, Y0 - over], EAVE), P([X1 + over, Y1 + over], EAVE),
           P([0, Y1 + over], RIDGE), P([0, Y0 - over], RIDGE), u=3, v=3)
    g.quad("roof", P([X0 - over, Y1 + over], EAVE), P([X0 - over, Y0 - over], EAVE),
           P([0, Y0 - over], RIDGE), P([0, Y1 + over], RIDGE), u=3, v=3)
    for y in (Y0, Y1):
        g.triangle("wall", P([X0, y], EAVE), P([X1, y], EAVE), P([0, y], RIDGE))
        # barge trim along gable slopes (thin boxes approximated by strips)
        B.strip([X0, y], [0, y], EAVE, EAVE + 0.12, "trim", 0.06, ref=ctr)
    g.box("roof", [0, RIDGE + 0.03, 0], [0.3, 0.12, (Y1 - Y0) + 0.8])  # ridge cap
    # two overhead wooden panelled doors, south gable end (inferred facade)
    south = ([X0, Y0], [X1, Y0])
    def ts(x): return (x - X0) / (X1 - X0)
    for cx in (-1.85, 1.85):
        B.rect(south[0], south[1], ts(cx), 2.85, 0.08, 2.38, "accent", 0.05, ref=ctr)
        B.rect(south[0], south[1], ts(cx), 2.65, 0.16, 2.30, "trim", 0.08, ref=ctr)
        for hh in (0.68, 1.20, 1.72):     # horizontal panel rails
            B.rect(south[0], south[1], ts(cx), 2.65, hh, hh + 0.10, "accent", 0.11, ref=ctr)
        for dx in (-0.45, 0.45):          # vertical panel stiles
            B.rect(south[0], south[1], ts(cx + dx), 0.10, 0.16, 2.30, "accent", 0.11, ref=ctr)
        B.rect(south[0], south[1], ts(cx), 0.5, 1.02, 1.14, "accent", 0.13, ref=ctr)  # handle
    # centre post between bays + header
    g.box("trim", [0, 1.25, -(Y0 - 0.08)], [0.34, 2.5, 0.16])
    B.strip(south[0], south[1], 2.38, 2.58, "trim", 0.09, ref=ctr)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Popham Ranch", GERS, B,
                [0.96, 0.95, 0.91, 1], [0.42, 0.41, 0.40, 1], [0.25, 0.24, 0.22, 1],
                EAVE, RIDGE,
                "Manual bespoke, matched building only of 12-resource Popham Ranch complex; "
                "identity inferred as Building #6 Garage 1935 (22x22ft two-bay gable garage, "
                "drop siding, corner boards, two overhead panelled doors) from footprint "
                "7.42x6.54m + location, flagged; other contributing buildings not modeled. "
                "Section 7 + Photos pp.1-28 viewed, no photo of garage itself. White wood, "
                "asphalt gable roof, eave 2.55m ridge 4.15m. No generator, no photo textures.",
                texture="clapboard")
