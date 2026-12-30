#!/usr/bin/env python3
"""Dodger Point Fire Lookout (07000736), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: 15sq clapboard shake gable stone 5win/elev NW door shutters. Photo white cabin shutter stone.
Footprint: Overture 2026-12-16.0 GERS 4ea0e0b2-17ed-4b95-8363-de75cd646114, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.5098394, 47.8740655]); local u axis 1.17 deg from east
(longest footprint edge), u [-2.43, 2.48], v [-2.34, 2.44]. Heights eave 3.3m total 5.1m from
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
 {'gersId':'4ea0e0b2-17ed-4b95-8363-de75cd646114','version':1,
  'outline':[[-123.5098082,47.8740862],[-123.5098726,47.8740871],[-123.5098712,47.8740439],[-123.5098055,47.8740448],[-123.5098082,47.8740862]]},
]
footprints.use(FOOTPRINTS)
REF = '07000736'; GERS = '4ea0e0b2-17ed-4b95-8363-de75cd646114'; NAME = 'Dodger Point Fire Lookout'
ANCHOR = (-123.5098394, 47.8740655)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 1.17  # local u axis, degrees from east
FOOTPRINT = [(2.33, 2.29), (-2.48, 2.39), (-2.38, -2.39), (2.53, -2.29)]
R0 = (-2.23, 2.28, -2.15, 2.25)  # block 0 uv rect rooted in footprint bbox [-2.43, 2.48] x [-2.34, 2.44]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.3, ('gable_u', 5.0))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.13, 0.31, 0.5, 0.69, 0.87], 0.72, 1.15, 3.2, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.13, 0.31, 0.5, 0.69, 0.87], 0.72, 1.15, 3.2, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.13, 0.31, 0.5, 0.69, 0.87], 0.72, 1.15, 3.2, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.2, 0.5, 0.8], 0.78, 1.15, 3.2, 'rect')
    s.door(s.fW(R0[0],R0[2],R0[3]),0.86,0.95,0.35,2.75,False)
    s.box(R0[0]-0.12,R0[1]+0.12,R0[2]-0.28,R0[2]-0.12,2.15,3.35,'trim')  # shutter band
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.45)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),2.9,3.2)  # judge fix: eave/water-table band, bay rhythm
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.83, 0.76, 1], roof=[0.42, 0.37, 0.29, 1],
                     accent=[0.2, 0.25, 0.3, 1], texture='clapboard', eave=3.3, total=5.1,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
