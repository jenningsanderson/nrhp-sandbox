#!/usr/bin/env python3
"""Bethsaida Swedish Evangelical Lutheran Church Parsonage (90001863), La Conner, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 2-story 32x26 granite hip wing L sunroom drop siding 2 chimneys paired. Photo 2-story porch hip dormer lattice.
Footprint: Overture 2026-12-16.0 GERS c6f4ac83-c2d3-4728-8600-e106562d4d02, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.4435247, 48.3912533]); local u axis -89.88 deg from east
(longest footprint edge), u [-6.61, 6.53], v [-8.01, 8.32]. Heights eave 6.4m total 8.8m from
nomination stories/photo proportion/Overture height where compatible (see README gaps).
No generic generator: massing, roof, bays and features below are this building's specification;
pipeline/sculpt_lib.py supplies primitives only. Run with no arguments -> candidate.gltf."""
import sys
from pathlib import Path
_REPO = next(q for q in Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline', _REPO / 'pipeline/manual'):
    if str(_p) not in sys.path: sys.path.insert(0, str(_p))
from sculpt_lib import FaceSculptor, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'c6f4ac83-c2d3-4728-8600-e106562d4d02','version':2,
  'outline':[[-122.4435591,48.3912717],[-122.4436331,48.3912716],[-122.4436329,48.3912244],[-122.443598,48.3912244],[-122.4435979,48.3911941],[-122.4435219,48.3911942],[-122.443522,48.3912163],[-122.443412,48.3912165],[-122.443412,48.3912202],[-122.4434123,48.3913063],[-122.4434124,48.3913132],[-122.4435365,48.391313],[-122.4435364,48.3912899],[-122.4435592,48.3912899],[-122.4435591,48.3912717]]},
]
footprints.use(FOOTPRINTS)
REF = '90001863'; GERS = 'c6f4ac83-c2d3-4728-8600-e106562d4d02'; NAME = 'Bethsaida Swedish Evangelical Lutheran Church Parsonage'
ANCHOR = (-122.4435247, 48.3912533)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -89.88  # local u axis, degrees from east
FOOTPRINT = [(-2.54, 2.04), (-8.01, 2.03), (-8.0, -3.19), (-5.42, -3.19), (-5.41, -6.54), (0.21, -6.53), (0.2, -4.09), (8.33, -4.06), (8.33, -3.65), (8.31, 5.86), (8.3, 6.63), (-0.87, 6.6), (-0.87, 4.05), (-2.55, 4.05)]
R0 = (-5.03, 4.95, -3.93, 7.99)  # block 0 uv rect rooted in footprint bbox [-6.61, 6.53] x [-8.01, 8.32]
R1 = (-0.7, 5.87, -8.01, -0.66)  # block 1 uv rect rooted in footprint bbox [-6.61, 6.53] x [-8.01, 8.32]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.4, ('hip', 8.6, 2.6))
    s.block(*R1, 3.4, ('hip', 4.6, 1.5))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.28, 0.5, 0.72], 1.0, 3.9, 5.9, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.28, 0.72], 1.05, 0.9, 3.2, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 3.9, 5.9, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 0.9, 3.2, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.porch(R0[0]+0.2,R0[1]-0.2,R0[2]-2.0,R0[2]+0.1,0.7,3.6,'S',[(R0[0]+0.7,R0[2]-1.7),((R0[0]+R0[1])/2,R0[2]-1.7),(R0[1]-0.7,R0[2]-1.7)])  # 2-story porch
    s.box(R0[0]+0.2,R0[1]-0.2,R0[2]-2.05,R0[2]-1.9,3.6,4.45,'trim')  # balcony rail
    s.box(R0[0]+0.2,R0[1]-0.2,R0[2]-2.0,R0[2]+0.1,3.45,3.65,'trim')
    s.dormer((R0[0]+R0[1])/2,(R0[2]+R0[3])/2-2.0,(0,-1),1.8,6.2,7.9,1.8,'hip')
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.75)
    s.chimney(R0[0]+2.2,(R0[2]+R0[3])/2,8.0,8.8,0.75)
    s.chimney(R0[1]-2.2,(R0[2]+R0[3])/2,8.0,8.8,0.75)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.82, 0.74, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.2, 0.24, 0.28, 1], texture='clapboard', eave=6.4, total=8.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
