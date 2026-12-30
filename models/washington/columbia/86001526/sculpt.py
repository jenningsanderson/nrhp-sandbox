#!/usr/bin/env python3
"""Kelley, Mancel, House (86001526), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: ell 1.5 end gable +1 side gable, decorative shingle, drop siding, central bay, partial porch. Photo gable front bay porch wing.
Footprint: Overture 2026-12-16.0 GERS dc9366ea-dac3-426c-9303-b5e8c60fc89f, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9623246, 46.3099349]); local u axis 24.2 deg from east
(longest footprint edge), u [-11.9, 6.64], v [-5.49, 6.39]. Heights eave 5.0m total 8.2m from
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
 {'gersId':'dc9366ea-dac3-426c-9303-b5e8c60fc89f','version':4,
  'outline':[[-117.962241,46.3099521],[-117.9622802,46.3100121],[-117.9624998,46.3099435],[-117.9624358,46.3098457],[-117.9622332,46.309909],[-117.9622579,46.3099468],[-117.962241,46.3099521]]},
]
footprints.use(FOOTPRINTS)
REF = '86001526'; GERS = 'dc9366ea-dac3-426c-9303-b5e8c60fc89f'; NAME = 'Kelley, Mancel, House'
ANCHOR = (-117.9623246, 46.3099349)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 24.2  # local u axis, degrees from east
FOOTPRINT = [(6.43, 1.9), (3.42, 8.54), (-13.47, 0.95), (-8.55, -9.86), (7.03, -2.86), (5.13, 1.32)]
R0 = (-3.56, 6.64, -4.3, 5.8)  # block 0 uv rect rooted in footprint bbox [-11.9, 6.64] x [-5.49, 6.39]
R1 = (-11.9, -0.41, -2.52, 5.2)  # block 1 uv rect rooted in footprint bbox [-11.9, 6.64] x [-5.49, 6.39]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.0, ('gable_v', 8.0))
    s.block(*R1, 3.6, ('gable_u', 5.6))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.3, 0.7], 1.0, 3.7, 5.6, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.5], 1.25, 0.8, 3.1, 'rect')
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.35, 0.7], 1.0, 0.9, 2.9, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.2, 'rect')
    s.box((R0[0]+R0[1])/2-1.5,(R0[0]+R0[1])/2+1.5,R0[2]-1.0,R0[2]+0.1,0,3.4,'wall')  # central bay
    s.wins(s.fS((R0[0]+R0[1])/2-1.5,(R0[0]+R0[1])/2+1.5,R0[2]-1.0),[0.25,0.5,0.75],0.8,0.9,3.0,'rect')
    s.porch(R1[0]+0.3,R1[1]-0.3,R1[2]-1.8,R1[2]+0.1,0.5,3.1,'S',[(R1[0]+0.8,R1[2]-1.5),(R1[1]-0.8,R1[2]-1.5)])  # porch wing
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    s.chimney((R0[0]+R0[1])/2,(R0[2]+R0[3])/2,7.4,8.2,0.75)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.85, 0.81, 0.73, 1], roof=[0.37, 0.35, 0.33, 1],
                     accent=[0.21, 0.25, 0.29, 1], texture='clapboard', eave=5.0, total=8.2,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
