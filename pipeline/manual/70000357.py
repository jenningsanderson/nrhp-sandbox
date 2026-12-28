#!/usr/bin/env python3
# 70000357 Former Montana Executive Mansion (Chessman Mansion), 6th & Ewing --
# HELD, evidence-form model only. MANUAL bespoke sculpt, Lewis & Clark test
# group A. Evidence read/viewed: nomination description + Photos (Mar 1970,
# front/west, north side/front). Three-story pressed brick/terra cotta/stone
# Victorian mansion, Cass Gilbert 1884-85, offset roof with turrets/cupolas/
# chimneys, wraparound porch, gabled dormer, arched north opening, stone
# foundation, two-story brick carriage house also stands.
# HOLD REASON: queue candidate GERS 95eeca2a-095b-43b9-9284-6133eba8870c
# (22.6 m, score 26.2, tier X, alreadyMatched=true) is a 10.5x6.2 m rotated
# rectangle, area 65 m2, already finished in the county index as Kluge House
# 70000358 -- duplicate claim / wrong building. It cannot be the 3-story
# 20-room mansion. Do NOT sculpt as sited on that footprint, do NOT publish
# to models-by-gers. This script builds an evidence-form model at nominal
# inferred scale (~14x12 m, dimensions not in nomination) to the held dir,
# labelled held in glTF extras, pending rematch to the true mansion footprint.
import sys
sys.path.insert(0, 'pipeline/manual')
from _lewis_clark_a_builder import B, finish, ROOT
from _oregon_tranche1_helpers import panels, hip_prism, gable_prism, rect, dormer

REF = '70000357'
b = B(REF, wall=(0.52, 0.32, 0.26), roof=(0.30, 0.28, 0.30),
      trim=(0.82, 0.76, 0.66), accent=(0.16, 0.20, 0.24))
b.colors['brick'] = (0.48, 0.29, 0.23)
b.colors['stone'] = (0.58, 0.55, 0.50)
b.colors['door'] = (0.28, 0.18, 0.12)
b.held_extras = {"nrhpRef": REF, "held": True,
                 "heldReason": "candidate 95eeca2a is Kluge House 70000358, already matched; evidence-form only, not sited",
                 "overtureBuildingId": None}
# nominal evidence-form plan (NOT candidate footprint)
b.pts = rect(0, 0, 14.0, 12.0); b.cx, b.cy = 0.0, 0.0
EAVE, TOTAL = 9.3, 14.3  # render1 fix: steeper offset roof
b.walls(EAVE, mat='wall')
b.walls(1.1, 0.0, 'stone', rect(0, 0, 14.25, 12.25))
hip_prism(b, 0, 0, 14.0, 12.0, EAVE, TOTAL, ridge_frac=0.42)
# wraparound porch: west + south slabs, columns, flat roof at 3.4
for (cx, cy, sx, sy) in [(-8.1, 0, 2.2, 12.4), (0, -7.1, 16.4, 2.2)]:
    b.box('stone', cx, cy, 0, 0.55, sx, sy)
    b.box('roof', cx, cy, 3.30, 3.52, sx+0.15, sy+0.15)
for y in (-5.6, -2.8, 0, 2.8, 5.6):
    b.box('trim', -9.0, y, 0.55, 3.25, 0.28, 0.28)
for x in (-7.6, -3.8, 0, 3.8, 7.6):
    b.box('trim', x, -8.0, 0.55, 3.25, 0.28, 0.28)
# fenestration: 3 stories, west front + south + north arched opening
for edge, count in [(3, 3), (0, 4), (2, 4), (1, 3)]:
    panels(b, edge, count, 1.25, 2.95, w=1.05, door_at=(1 if edge == 3 else None))
    panels(b, edge, count, 4.35, 6.05, w=1.05)
    panels(b, edge, count, 7.35, 8.85, w=0.95)
panels(b, 2, 1, 0.6, 3.6, w=2.2, arch=True)   # large north arch (photo 2)
# gabled dormer west roof + chimneys + small turret/cupola
b.box('wall', -6.9, 0, 9.3, 11.6, 1.6, 2.6)  # render1 fix: front gabled dormer
gable_prism(b, -6.9, 0, 1.9, 3.0, 11.6, 13.1, axis='x')
b.box('glass', -7.78, 0, 9.9, 11.3, 0.16, 1.3)
b.box('brick', 3.5, 2.5, TOTAL-1.2, TOTAL+1.3, 0.95, 0.95)
b.box('brick', -2.5, -3.0, TOTAL-1.6, TOTAL+1.0, 0.95, 0.95)
b.box('wall', 6.2, 5.2, 0, 10.6, 2.6, 2.6)    # corner turret
hip_prism(b, 6.2, 5.2, 2.9, 2.9, 10.6, 13.0, ridge_frac=0.05)

out = ROOT / 'conflation/lewis-clark-test/held' / f'{REF}.gltf'
finish(b, out, sys.argv[1] if len(sys.argv) > 1 else f'{REF}-render2.png',
       az=float(sys.argv[2]) if len(sys.argv) > 2 else 315)
