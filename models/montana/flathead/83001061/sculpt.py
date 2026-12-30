#!/usr/bin/env python3
"""MANUAL bespoke: Hornet Lookout (83001061), D-1 Forest Service lookout 1922-23.
Read S7 + Photos pp.1,3,5,7,9,11,13,15 (captions even pp.; p.1 aerial looking
west, p.3 looking northwest, p.9 exterior, rest interior).
Evidence: 14x14ft single-room log cabin, roof-mounted 6x6ft cupola, native
rock foundation, 8-10in saddle-notched logs, shingled framed gable ends,
shake roof on log rafters, large windows all sides with heavy wooden
shutters, single door on east elevation, cement chinking w/ quarter-round
saplings. Photo p.3: east gable w/ shuttered window + door right, south wall
bank of tall windows, stone foundation, cupola shingled w/ shuttered windows.
FOOTPRINT FLAG: Overture/OSM polygon 6.1x5.2m vs nominated 14x14ft (4.27m)
square - polygon evidently includes eaves/shadow margin. Model is evidence
4.27m square centred on footprint centroid, ridge E-W (door in east gable).
Heights by photo proportion: eave 2.7m, cabin peak 4.1m, cupola eave 5.2m,
total 6.0m (manifest area-default 6.74m not used as surveyed)."""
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
 {'gersId':'93283ba1-a4b4-445a-afd1-2f0db2948b09','version':1,
  'outline':[[-114.5129954,48.8796819],[-114.513076,48.87968],[-114.5130736,48.8796346],[-114.512993,48.8796364],[-114.5129954,48.8796819]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001061", "93283ba1-a4b4-445a-afd1-2f0db2948b09"
H = 2.135  # half of 14ft
EAVE, PEAK = 2.7, 4.1
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # native rock foundation, slightly proud
    B.box("roof", -H-0.18, H+0.18, -H-0.18, H+0.18, 0, 0.45)
    faces = {"east": ([H,-H],[H,H]), "north": ([H,H],[-H,H]),
             "west": ([-H,H],[-H,-H]), "south": ([-H,-H],[H,-H])}
    for a, bb in faces.values():
        B.wall(a, bb, EAVE, "wall", 0.35, 0)
        # log courses: pale chinking strips between 8-10in logs
        h = 0.62
        while h < EAVE - 0.1:
            B.strip(a, bb, h, h+0.045, "trim", 0.025); h += 0.27
    # saddle-notched corner log ends, alternating
    for cx, cy in [(H,H),(H,-H),(-H,H),(-H,-H)]:
        for i in range(8):
            hh = 0.55 + i*0.27
            if i % 2: B.box("wall", cx-0.34, cx+0.34, cy-0.13, cy+0.13, hh, hh+0.2)
            else:     B.box("wall", cx-0.13, cx+0.13, cy-0.34, cy+0.34, hh, hh+0.2)
    # shake gable roof, ridge E-W, wide eaves; shingled gable ends (trim mat)
    B.gable(-H, H, -H, H, EAVE, PEAK, axis="x", mat="roof", over=0.42, gable_mat="trim")
    # ridgepole log ends
    for sx in (-1, 1):
        g.cylinder("wall", [sx*(H+0.45), PEAK-0.08, 0], 0.09, 0.12, segments=8)
    def shutter_window(a, bb, t, w=1.5, h0=1.05, h1=2.35, fill="trim"):
        # heavy wooden shutter panel (closed, as photographed) w/ frame + battens
        B.rect(a, bb, t, w+0.18, h0-0.07, h1+0.07, mat="trim", trim=False, mullions=0)
        B.rect(a, bb, t, w, h0, h1, mat=fill, trim=False, mullions=0)
        for hh in (h0+0.18, (h0+h1)/2, h1-0.18):
            B.rect(a, bb, t, w, hh-0.03, hh+0.03, mat="wall", trim=False, mullions=0)
        B.rect(a, bb, t, 0.07, h0, h1, mat="wall", trim=False, mullions=0)
    e, n, w_, s = faces["east"], faces["north"], faces["west"], faces["south"]
    # east gable elevation: shuttered window left (north), door right (south) per p.3
    shutter_window(e[0], e[1], 0.30, w=1.45)
    B.door(e[0], e[1], 0.78, w=0.92, h0=0.45, h1=2.42, transom=False)
    B.steps(e[0], e[1], 0.78, w=1.3, top=0.45, n=2)
    # west gable: centred shuttered window
    shutter_window(w_[0], w_[1], 0.5, w=1.45)
    # south/north: bank of large windows (interior photos) w/ shutters folded sides
    for a, bb in (s, n):
        B.rect(a, bb, 0.5, 2.55, 1.05, 2.35, mullions=3)
        B.rect(a, bb, 0.32, 0.85, 1.05, 2.35, mat="trim", trim=False, mullions=0)
        for t in (0.08, 0.92):
            B.rect(a, bb, t, 0.55, 1.0, 2.4, mat="accent", trim=False, mullions=0)
    # cupola 6x6ft centred on ridge, framed/shingled, shuttered windows all sides
    C = 0.915; CB, CE, CP = 3.55, 5.2, 6.0
    cfaces = {"east": ([C,-C],[C,C]), "north": ([C,C],[-C,C]),
              "west": ([-C,C],[-C,-C]), "south": ([-C,-C],[C,-C])}
    for a, bb in cfaces.values():
        B.wall(a, bb, CE, "trim", CB, 0)
        shutter_window(a, bb, 0.5, w=1.15, h0=4.05, h1=5.02, fill="accent")
    # shingled skirt where cupola meets cabin roof
    B.box("roof", -C-0.22, C+0.22, -C-0.22, C+0.22, 3.42, 3.62)
    B.gable(-C, C, -C, C, CE, CP, axis="x", mat="roof", over=0.3, gable_mat="trim")
    # stove pipe through cabin roof slope (interior stove; pipe visible p.9)
    g.cylinder("accent", [-1.35, 3.55, 0.75], 0.07, 0.85, segments=8)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Hornet Lookout", GERS, B,
      [0.42,0.30,0.20,1],[0.38,0.34,0.30,1],[0.30,0.24,0.18,1], EAVE, 6.0,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13,15 viewed. 14x14ft log cabin (evidence dims), saddle-notched corners, chinking strips, shingled gables, shake roof, 6x6ft cupola, shuttered windows, east door, rock foundation. Eave 2.7m total 6.0m by photo proportion. Overture polygon 6.1x5.2m oversized vs 4.27m cabin - flagged. No generator, no photo textures.",
      texture="clapboard")
