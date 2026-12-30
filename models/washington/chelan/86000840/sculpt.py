#!/usr/bin/env python3
"""Leavenworth Ranger Station (86000840), Leavenworth, Chelan County, Washington — individual manual sculpt.
Evidence: S7: Office 2084 1-story gable shake exposed eaves porch. Photo white office porch. Footprint complex point 69m; office core.
Footprint: Overture 2026-12-16.0 GERS 6f2a2439-2a18-4173-a65d-bd6c18a755bc, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.6575915, 47.5987537]); local u axis -85.1 deg from east
(longest footprint edge), u [-13.09, 14.49], v [-19.46, 17.65]. Heights eave 3.6m total 5.6m from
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
 {'gersId':'6f2a2439-2a18-4173-a65d-bd6c18a755bc','version':2,
  'outline':[[-120.6574407,47.5988814],[-120.6574924,47.5988542],[-120.6575079,47.5988677],[-120.6575847,47.5988273],[-120.6575691,47.5988139],[-120.6576114,47.5987917],[-120.657627,47.5988051],[-120.6576766,47.598779],[-120.6576611,47.5987656],[-120.6577309,47.5987289],[-120.6578476,47.5987222],[-120.6578333,47.5986083],[-120.6577059,47.5986155],[-120.6577134,47.5986754],[-120.6576859,47.5986899],[-120.6576535,47.5986619],[-120.6575837,47.5986985],[-120.6575674,47.5986844],[-120.6575177,47.5987105],[-120.657534,47.5987246],[-120.6574688,47.5987589],[-120.6575011,47.5987869],[-120.6574711,47.5988027],[-120.6574387,47.5987747],[-120.6573632,47.5988143],[-120.6574407,47.5988814]]},
]
footprints.use(FOOTPRINTS)
REF = '86000840'; GERS = '6f2a2439-2a18-4173-a65d-bd6c18a755bc'; NAME = 'Leavenworth Ranger Station'
ANCHOR = (-120.6575915, 47.5987537)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -85.1  # local u axis, degrees from east
FOOTPRINT = [(11.32, 14.11), (7.44, 11.1), (6.27, 12.6), (0.51, 8.13), (1.68, 6.65), (-1.49, 4.2), (-2.67, 5.68), (-6.39, 2.79), (-5.23, 1.31), (-10.47, -2.75), (-19.23, -3.49), (-18.15, -16.08), (-8.59, -15.28), (-9.15, -8.66), (-7.09, -7.06), (-4.66, -10.15), (0.58, -6.11), (1.81, -7.66), (5.54, -4.78), (4.32, -3.22), (9.21, 0.57), (6.78, 3.67), (9.04, 5.41), (11.47, 2.32), (17.14, 6.69)]
R0 = (-8.13, 9.53, -8.33, 9.49)  # block 0 uv rect rooted in footprint bbox [-13.09, 14.49] x [-19.46, 17.65]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.6, ('gable_u', 5.4))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.38, 0.62, 0.82], 1.15, 1.25, 3.1, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.22, 0.5, 0.78], 1.1, 1.25, 3.1, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.5], 1.0, 1.3, 3.0, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 1.0, 3.8, 4.9, 'rect')
    s.porch(R0[0]+0.2,R0[1]-0.2,R0[2]-1.9,R0[2]+0.1,0.55,3.35,'S',[(R0[0]+0.7,R0[2]-1.6),((R0[0]+R0[1])/2,R0[2]-1.6),(R0[1]-0.7,R0[2]-1.6)])  # porch
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.15,0.55,2.95,False)
    s.chimney(R0[1]-1.8,(R0[2]+R0[3])/2,4.8,5.6,0.75)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.83, 0.76, 1], roof=[0.38, 0.35, 0.3, 1],
                     accent=[0.24, 0.28, 0.32, 1], texture='clapboard', eave=3.6, total=5.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
