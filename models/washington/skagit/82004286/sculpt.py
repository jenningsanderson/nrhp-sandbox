#!/usr/bin/env python3
"""Burlington Carnegie Library (82004286), Burlington, Skagit County, Washington — individual manual sculpt.
Evidence: S7: hip 1+basement stucco brick spandrel central gable entry trios. Photo stucco Carnegie arched entry hip.
Footprint: Overture 2026-12-16.0 GERS 2c0dbefd-8f7e-40ad-8430-380ddd036a40, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.3229757, 48.4756772]); local u axis -0.97 deg from east
(longest footprint edge), u [-7.07, 7.07], v [-4.56, 4.56]. Heights eave 5.4m total 7.6m from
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
 {'gersId':'2c0dbefd-8f7e-40ad-8430-380ddd036a40','version':2,
  'outline':[[-122.3230725,48.4756371],[-122.3228809,48.4756349],[-122.3228788,48.4757174],[-122.3230704,48.4757195],[-122.3230725,48.4756371]]},
]
footprints.use(FOOTPRINTS)
REF = '82004286'; GERS = '2c0dbefd-8f7e-40ad-8430-380ddd036a40'; NAME = 'Burlington Carnegie Library'
ANCHOR = (-122.3229757, 48.4756772)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -0.97  # local u axis, degrees from east
FOOTPRINT = [(-7.15, -4.44), (6.99, -4.68), (7.15, 4.44), (-6.99, 4.67)]
R0 = (-7.07, 7.07, -4.1, 4.1)  # block 0 uv rect rooted in footprint bbox [-7.07, 7.07] x [-4.56, 4.56]
R1 = (-1.7, 1.7, -4.56, -0.91)  # block 1 uv rect rooted in footprint bbox [-7.07, 7.07] x [-4.56, 4.56]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.4, ('hip', 7.4, 2.8))
    s.block(*R1, 4.2, ('gable_v', 5.8))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.24, 0.34, 0.66, 0.76, 0.86], 0.95, 2.7, 4.9, 'rect')
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 1.3, 1.2, 3.9, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.6], 1.0, 2.7, 4.9, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.3, 0.6], 1.0, 2.7, 4.9, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.6], 1.0, 2.7, 4.9, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.2, 0.8], 1.0, 0.5, 1.9, 'rect')
    s.steps(s.fS(R1[0],R1[1],R1[2]),0.5,2.6,1.2,5)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,1.15)
    s.band(s.fS(R0[0],R0[1],R0[2]),2.25,2.6)  # brick spandrel
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),4.85,5.4)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),4.85,5.4)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.84, 0.8, 0.72, 1], roof=[0.38, 0.36, 0.34, 1],
                     accent=[0.55, 0.32, 0.26, 1], texture='ashlar', eave=5.4, total=7.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
