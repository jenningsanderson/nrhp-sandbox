#!/usr/bin/env python3
"""Israel, Grover J., House (86001525), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: 2.5-story shingle/clapboard flared steep hip front gable cutaway bay, gambrel dormers, wraparound porch. Photo hip dormer porch front gable.
Footprint: Overture 2026-12-16.0 GERS 28eff408-580e-4c14-ac02-08fed0970f0c, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9724, 46.3209669]); local u axis 38.32 deg from east
(longest footprint edge), u [-8.78, 8.78], v [-5.4, 5.41]. Heights eave 6.2m total 9.6m from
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
 {'gersId':'28eff408-580e-4c14-ac02-08fed0970f0c','version':4,
  'outline':[[-117.9724454,46.3208797],[-117.9722668,46.3209778],[-117.9723546,46.321054],[-117.9725332,46.320956],[-117.9724454,46.3208797]]},
]
footprints.use(FOOTPRINTS)
REF = '86001525'; GERS = '28eff408-580e-4c14-ac02-08fed0970f0c'; NAME = 'Israel, Grover J., House'
ANCHOR = (-117.9724, 46.3209669)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 38.32  # local u axis, degrees from east
FOOTPRINT = [(-3.49, -9.64), (10.24, 1.21), (3.49, 9.63), (-10.24, -1.2)]
R0 = (-7.38, 7.38, -4.1, 4.87)  # block 0 uv rect rooted in footprint bbox [-8.78, 8.78] x [-5.4, 5.41]
R1 = (0.88, 7.9, -5.4, 0.0)  # block 1 uv rect rooted in footprint bbox [-8.78, 8.78] x [-5.4, 5.41]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.2, ('hip', 9.2, 3.0))
    s.block(*R1, 6.2, ('gable_v', 8.8))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.35, 0.65], 1.0, 3.9, 5.9, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.2, 0.45], 1.05, 0.9, 3.2, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.2, 0.45], 1.0, 3.9, 5.9, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.2, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 3.9, 5.9, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.porch(R0[0]+0.2,R0[1]-0.2,R0[2]-2.0,R0[2]+0.1,0.55,3.5,'S',[(R0[0]+0.7,R0[2]-1.7),((R0[0]+R0[1])/2,R0[2]-1.7),(R0[1]-0.7,R0[2]-1.7)])  # wraparound porch
    s.porch(R0[1]-0.1,R0[1]+1.9,R0[2],R0[2]+5.5,0.55,3.5,'E',[(R0[1]+1.6,R0[2]+0.5),(R0[1]+1.6,R0[2]+5.0)])
    s.dormer(R0[0]+3.0,(R0[2]+R0[3])/2,(-1,0),1.5,6.0,7.8,1.5,'gable')  # gambrel dormer approx
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.chimney((R0[0]+R0[1])/2-2,(R0[2]+R0[3])/2,8.6,9.6,0.8)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.83, 0.76, 1], roof=[0.34, 0.32, 0.3, 1],
                     accent=[0.2, 0.25, 0.3, 1], texture='clapboard', eave=6.2, total=9.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
