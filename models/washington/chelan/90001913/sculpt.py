#!/usr/bin/env python3
"""Tyee Mountain Lookout (90001913), Entait, Chelan County, Washington — individual manual sculpt.
Evidence: S7: 1.5 gable partial porch dormer. Photo steep porch dormer.
Footprint: Overture 2026-12-16.0 GERS ada99daa-e9ae-4092-8c49-d75f7b07f346, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.4714395, 47.8642263]); local u axis 2.91 deg from east
(longest footprint edge), u [-3.06, 3.06], v [-3.03, 3.03]. Heights eave 5.2m total 8.8m from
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
 {'gersId':'ada99daa-e9ae-4092-8c49-d75f7b07f346','version':1,
  'outline':[[-120.4714009,47.8642551],[-120.4714825,47.8642523],[-120.4714782,47.8641976],[-120.4713966,47.8642004],[-120.4714009,47.8642551]]},
]
footprints.use(FOOTPRINTS)
REF = '90001913'; GERS = 'ada99daa-e9ae-4092-8c49-d75f7b07f346'; NAME = 'Tyee Mountain Lookout'
ANCHOR = (-120.4714395, 47.8642263)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 2.91  # local u axis, degrees from east
FOOTPRINT = [(2.89, 3.18), (-3.21, 2.87), (-2.89, -3.18), (3.21, -2.87)]
R0 = (-2.57, 2.57, -2.18, 2.42)  # block 0 uv rect rooted in footprint bbox [-3.06, 3.06] x [-3.03, 3.03]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.2, ('gable_u', 8.4))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.38, 0.62, 0.84], 1.05, 0.95, 3.4, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.3, 0.7], 1.0, 3.9, 5.8, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 0.95, 3.4, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 0.95, 3.4, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.5, 'rect')
    s.porch(R0[0]+0.3,(R0[0]+R0[1])/2+1.0,R0[2]-2.0,R0[2]+0.1,0.55,3.6,'S',[(R0[0]+0.8,R0[2]-1.7),((R0[0]+R0[1])/2+0.6,R0[2]-1.7)])  # partial porch
    s.dormer((R0[0]+R0[1])/2-2.2,(R0[2]+R0[3])/2-2.1,(0,-1),1.7,5.1,7.1,1.8,'gable')
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    s.chimney((R0[0]+R0[1])/2+2.4,(R0[2]+R0[3])/2,8.0,8.8,0.75)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.84, 0.8, 0.72, 1], roof=[0.38, 0.36, 0.34, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=5.2, total=8.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
