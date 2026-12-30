#!/usr/bin/env python3
"""Glendive Heat, Light and Power Co. Power Plant (87002511) — manual bespoke.
Evidence: inventory Physical Description + Photos pp.1 (NW, stack),3 (west),5 (south).
- "large, masonry power plant ... tall, tapered concrete stack"
- "power plant building (1914) has a flat roof, 4 front bays and 7 side bays"
- "sets on a 4-foot-high concrete foundation and is composed of a two-, and
  three-story section. The two-story, south section features a concrete top
  cornice and lower raking metal cornice"
- "brick pilasters with brick capitals defining the bays and separating
  recessed window panels ... corbelled brick along their tops and bottoms"
- "Large metal doors with multi-pane lights are located on street level"
- 1940 brick addition at northwestern corner; stack "217' in height overall",
  "divided into 8-foot-high horizontal sections", at rear of building.
Footprint 25.0x12.0m (7-bay long sides N/S, 4-bay ends); no Overture height.
3-story east section 10.8m, 2-story remainder 7.4m, stack 66.1m (217ft).
Gas regulator house/sheds/transformers excluded: matched plant only."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'f4115b12-cf63-48b1-a159-77ef7e9054a2','version':4,
  'outline':[[-104.717751,47.104763],[-104.717754,47.104868],[-104.718081,47.104864],[-104.718078,47.104759],[-104.717751,47.104763]]},
]
footprints.use(FOOTPRINTS, name='Glendive Heat, Light and Power Company Power Plant')
from _batch2_finish import finish, panels, gable_prism, hip_roof_bbox

b = B("87002511", wall=(0.71, 0.59, 0.47), roof=(0.35, 0.33, 0.31),
      trim=(0.85, 0.80, 0.70), accent=(0.30, 0.32, 0.34))
b.walls(1.2, mat="stone")                 # 4-ft concrete foundation
b.walls(7.4, h0=1.2)                      # two-story section, full footprint
b.flat_roof(7.4)                          # flat roof + parapet
# Three-story east section rising through flat roof (photo p.5, tall block east)
b.box("wall", 4.6, 1.1, 7.4, 10.8, 10.6, 11.5)
b.box("trim", 4.6, 1.1, 10.5, 10.8, 11.0, 11.9)    # concrete top cornice band
b.box("roof", 4.6, 1.1, 10.8, 11.0, 10.7, 11.6)    # flat roof cap (dark, photo p.5)
b.box("trim", -8.5, -4.85, 7.05, 7.45, 13.2, 0.45)  # south cornice band, 2-story section
b.box("trim", -14.95, 1.1, 7.05, 7.45, 0.45, 12.0)  # west cornice
b.box("wall", -12.6, 4.6, 0, 4.6, 4.6, 4.4)        # 1940 NW-corner brick addition
b.box("roof", -12.6, 4.6, 4.6, 4.85, 4.9, 4.7)
# Bay rhythm: 7 side bays N/S, 4 front/end bays; tall industrial sash, 2 rows
for e, n in ((3, 7), (1, 7), (2, 4), (0, 4)):
    panels(b, e, n, 1.7, 3.9, w=1.5, door_at=(n // 2 if e in (2, 3) else None))
    panels(b, e, n, 4.7, 6.7, w=1.5)
for x in (1.5, 4.6, 7.7):  # 3rd-story windows ONLY on east section faces
    for y in (-4.72, 6.92):
        b.box("trim", x, y, 8.1, 10.2, 1.7, 0.14); b.box("glass", x, y + (0.07 if y > 0 else -0.07), 8.2, 10.1, 1.5, 0.14)
# Pilaster strips between south bays
for i in range(8):
    x = -14.2 + i * 3.45
    b.box("accent", x, -4.85, 1.2, 7.4, 0.55, 0.3)
# Tapered concrete stack at rear (NE inside footprint), 217ft = 66.1m, 8ft bands
cx, cy, H, seg = 8.2, 6.4, 66.1, 18  # rear NE, base just behind footprint edge
for i in range(seg):
    a1, a2 = 2 * math.pi * i / seg, 2 * math.pi * (i + 1) / seg
    rb, rt = 2.3, 1.35
    p = lambda r, a, h: [cx + r * math.cos(a), h, -(cy + r * math.sin(a))]
    b.quad("stone", p(rb, a1, 0), p(rb, a2, 0), p(rt, a2, H), p(rt, a1, H))
    b.tri("stone", [cx, H, -cy], p(rt, a2, H), p(rt, a1, H))
for k in range(1, 27):                    # 8-FOOT horizontal sections (2.44m)
    h = k * 2.438
    r = 2.3 + (1.35 - 2.3) * h / H + 0.06
    for i in range(seg):
        a1, a2 = 2 * math.pi * i / seg, 2 * math.pi * (i + 1) / seg
        p = lambda rr, a, hh: [cx + rr * math.cos(a), hh, -(cy + rr * math.sin(a))]
        b.quad("trim", p(r, a1, h), p(r, a2, h), p(r, a2, h + 0.18), p(r, a1, h + 0.18))
finish(b, iterations=3, eave=7.4, total=66.1,
       height_source="nomination stack 217ft=66.1m; 2/3-story sections from photos "
                     "(no Overture height)",
       gaps=["Gas regulator house, sheds, transformers/switchyard excluded: plant only",
             "Decorative/corbelled brickwork and relief panels simplified to pilaster "
             "strips + cornice bands; MDU roof sign not modelled",
             "Stack base placed just behind NE footprint edge (rear of building per "
             "text); exact base position relative to footprint is approximate",
             "Interior turbine/boiler hall volume not differentiated"],
       mismatch="Plan fits 4x7-bay plant; stack (217ft) base modelled just behind "
                "NE footprint edge per text (rear of building), not inside plant.",
       quotes=["power plant building (1914) has a flat roof, 4 front bays and 7 side bays",
               "composed of a two-, and three-story section",
               "brick pilasters with brick capitals defining the bays",
               "tall, tapered concrete stack (1914) ... It is 217' in height overall"],
       photo_pages=[1, 3, 5],
       review_notes="Independent review 2026-12-24 (render3 az-35): FIXED floating 3rd-story panels (now east section only), stack bands 8m -> 8ft, stack base behind NE edge, dark flat roof cap. Stack 217ft=66.1m verified in glTF. Verdict fixed.")

# --- county-package candidate (2026-12-29 redo, 87002511 Glendive Heat, Light and Power Company Power Plant): this bespoke
# script's legacy finish writes models/montana/by-gers/f4115b12-cf63-48b1-a159-77ef7e9054a2/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/f4115b12-cf63-48b1-a159-77ef7e9054a2/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
