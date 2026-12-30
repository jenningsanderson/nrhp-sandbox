#!/usr/bin/env python3
"""Sekiu School (91000539), Sekiu, Clallam County, Washington — individual manual sculpt.
Evidence: S7: Craftsman cruciform front bay wings raised basement clapboard cross-gable casements porch truss. Photo porch stair gable wings.
Footprint: Overture 2026-12-16.0 GERS a8fd4cbd-9b43-472b-ad0d-71651a1389a9, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-124.3020862, 48.2630596]); local u axis 1.51 deg from east
(longest footprint edge), u [-11.43, 10.04], v [-11.08, 9.33]. Heights eave 4.3m total 7.0m from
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
 {'gersId':'a8fd4cbd-9b43-472b-ad0d-71651a1389a9','version':2,
  'outline':[[-124.3020276,48.2629978],[-124.3019483,48.2629992],[-124.3019525,48.2631052],[-124.3020275,48.2631039],[-124.3020291,48.263145],[-124.3021872,48.2631423],[-124.3021853,48.2630933],[-124.3022416,48.2630923],[-124.3022364,48.2629567],[-124.3020261,48.2629604],[-124.3020276,48.2629978]]},
]
footprints.use(FOOTPRINTS)
REF = '91000539'; GERS = 'a8fd4cbd-9b43-472b-ad0d-71651a1389a9'; NAME = 'Sekiu School'
ANCHOR = (-124.3020862, 48.2630596)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 1.51  # local u axis, degrees from east
FOOTPRINT = [(4.34, -6.83), (10.22, -6.68), (9.91, 5.04), (4.35, 4.9), (4.23, 9.44), (-7.49, 9.14), (-7.35, 3.72), (-11.52, 3.61), (-11.13, -11.38), (4.45, -10.97)]
R0 = (-9.71, 8.32, -4.96, 4.84)  # block 0 uv rect rooted in footprint bbox [-11.43, 10.04] x [-11.08, 9.33]
R1 = (-3.7, 3.17, -10.26, 8.92)  # block 1 uv rect rooted in footprint bbox [-11.43, 10.04] x [-11.08, 9.33]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.3, ('gable_u', 6.7))
    s.block(*R1, 4.3, ('gable_v', 6.9))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.28, 0.72], 1.3, 1.7, 3.9, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.22, 0.45, 0.68, 0.88], 1.25, 1.7, 3.9, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.22, 0.45, 0.68, 0.88], 1.25, 1.7, 3.9, 'rect')
    s.wins(s.fN(R1[0],R1[1],R1[3]), [0.35, 0.65], 1.1, 1.8, 3.8, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.1, 0.35, 1.35, 'rect')
    s.porch(R1[0]-0.5,R1[1]+0.5,R1[2]-2.6,R1[2]+0.1,1.45,4.55,'S',[(R1[0]-0.1,R1[2]-2.25),((R1[0]+R1[1])/2,R1[2]-2.25),(R1[1]+0.1,R1[2]-2.25)])  # open porch truss brick piers
    s.roof(R1[0]-0.6,R1[1]+0.6,R1[2]-2.7,R1[2]+0.2,4.55,('gable_v',6.1))
    s.door(s.fS(R1[0],R1[1],R1[2]),0.5,1.7,1.45,3.85,True)
    s.steps(s.fS(R1[0],R1[1],R1[2]-2.6),0.5,3.8,1.45,6)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,1.45)  # raised basement
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.83, 0.76, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.56, 0.38, 0.3, 1], texture='clapboard', eave=4.3, total=7.0,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
