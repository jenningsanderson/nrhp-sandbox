#!/usr/bin/env python3
"""Aircraft Warning Service Observation Tower (93000363), Agnew, Clallam County, Washington — individual manual sculpt.
Evidence: S7: 8.5sq 3stage plank battens shingle top gable glazed top stair. Photo tall tower deck gable. Footprint 230 merged; tower center.
Footprint: Overture 2026-12-16.0 GERS b6366024-d2c0-4b8a-a42d-7fa34b5cb3f3, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.2501851, 48.102156]); local u axis 58.21 deg from east
(longest footprint edge), u [-10.07, 7.6], v [-7.57, 7.69]. Heights eave 8.8m total 10.6m from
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
 {'gersId':'b6366024-d2c0-4b8a-a42d-7fa34b5cb3f3','version':2,
  'outline':[[-123.2503444,48.1021152],[-123.2501692,48.1020432],[-123.2500447,48.1021784],[-123.2501304,48.1022135],[-123.2501663,48.1021746],[-123.2502558,48.1022113],[-123.2503444,48.1021152]]},
]
footprints.use(FOOTPRINTS)
REF = '93000363'; GERS = 'b6366024-d2c0-4b8a-a42d-7fa34b5cb3f3'; NAME = 'Aircraft Warning Service Observation Tower'
ANCHOR = (-123.2501851, 48.102156)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 58.21  # local u axis, degrees from east
FOOTPRINT = [(-11.84, -4.51), (1.18, -12.47), (10.44, 2.47), (4.07, 6.35), (1.4, 2.05), (-5.25, 6.11)]
R0 = (-3.71, 1.24, -2.08, 2.2)  # block 0 uv rect rooted in footprint bbox [-10.07, 7.6] x [-7.57, 7.69]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 8.8, ('gable_u', 10.4))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.25, 0.5, 0.75], 0.85, 6.6, 8.5, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.3, 0.7], 0.8, 3.6, 5.6, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.3, 0.7], 0.8, 0.8, 2.6, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.7], 0.8, 6.6, 8.5, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.7], 0.8, 6.6, 8.5, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 0.95, 0.2, 2.5, 'rect')
    s.box(R0[0]-0.85,R0[1]+0.85,R0[2]-0.85,R0[3]+0.85,6.15,6.4,'trim')  # deck
    s.box(R0[0]-0.85,R0[1]+0.85,R0[2]-0.92,R0[2]-0.78,6.4,7.25,'trim')  # railing
    s.box(R0[1]+0.15,R0[1]+1.05,R0[2],R0[3],0,6.2,'trim')  # stair side
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.35)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),3.3,3.6)  # judge fix: eave/water-table band, bay rhythm
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.84, 0.8, 0.72, 1], roof=[0.38, 0.36, 0.34, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=8.8, total=10.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
