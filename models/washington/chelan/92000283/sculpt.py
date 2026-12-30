#!/usr/bin/env python3
"""St. Andrews Episcopal Church (92000283), Chelan, Chelan County, Washington — individual manual sculpt.
Evidence: S7: 1.5 steep cross dormer porch brick piers chimney. Photo steep wide dormer porch brick.
Footprint: Overture 2026-12-16.0 GERS 7b08bfa4-ebc9-43f9-a3e9-bca1dbfd1e0b, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.0184294, 47.8396813]); local u axis 88.22 deg from east
(longest footprint edge), u [-7.77, 8.01], v [-7.74, 4.63]. Heights eave 4.2m total 8.6m from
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
 {'gersId':'7b08bfa4-ebc9-43f9-a3e9-bca1dbfd1e0b','version':1,
  'outline':[[-120.018329,47.839609],[-120.0183225,47.8397516],[-120.0184563,47.8397544],[-120.0184581,47.8397148],[-120.0184897,47.8397155],[-120.0184944,47.8396124],[-120.0184558,47.8396116],[-120.018329,47.839609]]},
]
footprints.use(FOOTPRINTS)
REF = '92000283'; GERS = '7b08bfa4-ebc9-43f9-a3e9-bca1dbfd1e0b'; NAME = 'St. Andrews Episcopal Church'
ANCHOR = (-120.0184294, 47.8396813)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 88.22  # local u axis, degrees from east
FOOTPRINT = [(7.5, -8.0), (7.99, 7.77), (-2.01, 8.08), (-2.14, 3.7), (-4.51, 3.78), (-4.86, -7.62), (-1.97, -7.71)]
R0 = (-6.19, 6.43, -5.88, 3.64)  # block 0 uv rect rooted in footprint bbox [-7.77, 8.01] x [-7.74, 4.63]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.2, ('gable_u', 8.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.5, 0.82], 1.15, 1.1, 3.5, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.62], 1.1, 1.1, 3.5, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.1, 1.1, 3.5, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.1, 1.3, 3.5, 'rect')
    s.porch(R0[0]+0.2,R0[1]-0.2,R0[2]-2.1,R0[2]+0.1,0.55,3.75,'S',[(R0[0]+0.7,R0[2]-1.8),((R0[0]+R0[1])/2,R0[2]-1.8),(R0[1]-0.7,R0[2]-1.8)])  # full porch brick piers
    s.dormer((R0[0]+R0[1])/2,(R0[2]+R0[3])/2-2.3,(0,-1),3.4,4.0,6.4,2.2,'shed')  # wide shed dormer
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.2,0.55,3.15,False)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    s.chimney(R0[1]-1.0,(R0[2]+R0[3])/2,6.2,8.6,1.05)  # brick chimney
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.83, 0.76, 1], roof=[0.38, 0.36, 0.34, 1],
                     accent=[0.56, 0.38, 0.3, 1], texture='clapboard', eave=4.2, total=8.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
