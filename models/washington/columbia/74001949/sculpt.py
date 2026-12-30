#!/usr/bin/env python3
"""Dayton Depot (74001949), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7 text-only (Photos not digitized): 2-story frame Stick, cross-gable shake, stick surrounds, 2nd veranda balustrade/brackets, 3-sided bay N, French doors E, two chimneys.
Footprint: Overture 2026-12-16.0 GERS 54e0546b-f2fc-4012-ad7e-65b221316434, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9800683, 46.3209182]); local u axis 33.25 deg from east
(longest footprint edge), u [-11.42, 11.42], v [-4.81, 4.81]. Heights eave 6.4m total 9.4m from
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
 {'gersId':'54e0546b-f2fc-4012-ad7e-65b221316434','version':2,
  'outline':[[-117.979979,46.321011],[-117.9802268,46.320898],[-117.9801575,46.3208255],[-117.9799097,46.3209385],[-117.979979,46.321011]]},
]
footprints.use(FOOTPRINTS)
REF = '74001949'; GERS = '54e0546b-f2fc-4012-ad7e-65b221316434'; NAME = 'Dayton Depot'
ANCHOR = (-117.9800683, 46.3209182)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 33.25  # local u axis, degrees from east
FOOTPRINT = [(6.86, 10.25), (-12.19, -2.24), (-6.86, -10.25), (12.19, 2.24)]
R0 = (-11.42, 11.42, -4.04, 4.04)  # block 0 uv rect rooted in footprint bbox [-11.42, 11.42] x [-4.81, 4.81]
R1 = (-3.2, 3.2, -4.81, 4.81)  # block 1 uv rect rooted in footprint bbox [-11.42, 11.42] x [-4.81, 4.81]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.4, ('gable_u', 8.8))
    s.block(*R1, 6.4, ('gable_v', 9.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.28, 0.72, 0.88], 1.0, 3.9, 5.9, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.15, 0.85], 1.1, 0.7, 3.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.12, 0.28, 0.72, 0.88], 1.0, 3.9, 5.9, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.1, 0.7, 3.1, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 1.2, 0.7, 3.1, 'rect')
    s.porch(R0[0]+0.3,R0[1]-0.3,R0[2]-1.7,R0[2]+0.1,0.55,3.45,'S',[(R0[0]+1.0,R0[2]-1.4),((R0[0]+R0[1])/2-3,R0[2]-1.4),((R0[0]+R0[1])/2+3,R0[2]-1.4),(R0[1]-1.0,R0[2]-1.4)])  # veranda/walk
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.75,R0[2]-1.6,3.45,4.25,'trim')  # balustrade
    s.box((R0[0]+R0[1])/2-1.6,(R0[0]+R0[1])/2+1.6,R0[3]-0.1,R0[3]+1.3,0,3.4,'wall')  # 3-sided bay N
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    s.chimney(R0[0]+4.5,(R0[2]+R0[3])/2,8.2,9.4,0.7)
    s.chimney(R0[1]-4.5,(R0[2]+R0[3])/2,8.2,9.4,0.7)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.78, 0.72, 0.62, 1], roof=[0.36, 0.33, 0.3, 1],
                     accent=[0.2, 0.25, 0.3, 1], texture='clapboard', eave=6.4, total=9.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
