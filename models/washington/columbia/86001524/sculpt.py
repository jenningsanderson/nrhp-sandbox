#!/usr/bin/env python3
"""Weinhard, Jacob, House (86001524), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: late Queen Anne broad gables returns shingle upper full porch round columns recessed balcony modillions. Photo shingled gable wraparound porch balcony dormers.
Footprint: Overture 2026-12-16.0 GERS dea0a14c-863e-4d0e-bf64-39ac5dfa3492, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9971992, 46.3211518]); local u axis 9.71 deg from east
(longest footprint edge), u [-11.18, 6.92], v [-9.22, 5.73]. Heights eave 6.0m total 9.8m from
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
 {'gersId':'dea0a14c-863e-4d0e-bf64-39ac5dfa3492','version':4,
  'outline':[[-117.9971572,46.3212093],[-117.9973551,46.3211858],[-117.997322,46.3210526],[-117.9970901,46.3210802],[-117.9971184,46.3211935],[-117.9971522,46.3211895],[-117.9971572,46.3212093]]},
]
footprints.use(FOOTPRINTS)
REF = '86001524'; GERS = 'dea0a14c-863e-4d0e-bf64-39ac5dfa3492'; NAME = 'Weinhard, Jacob, House'
ANCHOR = (-117.9971992, 46.3211518)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 9.71  # local u axis, degrees from east
FOOTPRINT = [(3.23, 6.35), (-11.99, 3.76), (-9.44, -10.97), (8.38, -7.92), (6.21, 4.61), (3.61, 4.17)]
R0 = (-9.73, 5.47, -6.98, 4.98)  # block 0 uv rect rooted in footprint bbox [-11.18, 6.92] x [-9.22, 5.73]
R1 = (-5.75, 1.49, -9.22, -1.0)  # block 1 uv rect rooted in footprint bbox [-11.18, 6.92] x [-9.22, 5.73]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.0, ('gable_u', 9.4))
    s.block(*R1, 6.0, ('gable_v', 9.0))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.35, 0.65], 1.05, 4.0, 6.0, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.1, 0.9, 3.3, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.0, 4.0, 5.9, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.2, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 3.9, 5.9, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.porch(R0[0]+0.2,R0[1]-0.2,R0[2]-2.1,R0[2]+0.1,0.6,3.6,'S',[(R0[0]+0.8,R0[2]-1.8),((R0[0]+R0[1])/2,R0[2]-1.8),(R0[1]-0.8,R0[2]-1.8)])  # full porch round columns
    s.box((R0[0]+R0[1])/2-2.2,(R0[0]+R0[1])/2+2.2,R0[2]-1.9,R0[2]-0.2,3.6,3.85,'trim')  # balcony deck
    s.dormer(R0[0]+3.4,(R0[2]+R0[3])/2-2.0,(0,-1),1.7,5.8,7.8,1.7,'gable')
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.7)
    s.chimney((R0[0]+R0[1])/2+3,(R0[2]+R0[3])/2,9.0,9.8,0.85)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.84, 0.8, 0.72, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=6.0, total=9.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
