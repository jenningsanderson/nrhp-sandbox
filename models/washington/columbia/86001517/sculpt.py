#!/usr/bin/env python3
"""Brining, John, House (86001517), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: cutaway bay pediment return, open balcony spindle/horseshoe arch, partial porch curved brackets, half-round window, double door. Photo: 2-story, arched upper, porch right balcony left.
Footprint: Overture 2026-12-16.0 GERS 0103dec9-d566-463d-b7f8-9383ff6b9b05, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9830175, 46.3227257]); local u axis 35.08 deg from east
(longest footprint edge), u [-9.1, 11.98], v [-7.33, 5.19]. Heights eave 6.0m total 8.8m from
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
 {'gersId':'0103dec9-d566-463d-b7f8-9383ff6b9b05','version':2,
  'outline':[[-117.9830801,46.3227437],[-117.9831496,46.3227132],[-117.9831078,46.3226758],[-117.9830992,46.3226799],[-117.9830489,46.3226294],[-117.9828352,46.3227338],[-117.9828761,46.3227713],[-117.9829374,46.3227419],[-117.982956,46.3227592],[-117.9829991,46.3227389],[-117.9830343,46.3227721],[-117.9830865,46.3227494],[-117.9830801,46.3227437]]},
]
footprints.use(FOOTPRINTS)
REF = '86001517'; GERS = '0103dec9-d566-463d-b7f8-9383ff6b9b05'; NAME = 'Brining, John, House'
ANCHOR = (-117.9830175, 46.3227257)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 35.08  # local u axis, degrees from east
FOOTPRINT = [(-4.81, 1.99), (-10.15, -1.38), (-6.94, -5.52), (-6.28, -5.06), (-2.41, -10.65), (14.02, 0.89), (10.87, 5.04), (6.16, 1.79), (4.73, 3.7), (1.42, 1.46), (-1.29, 5.13), (-5.3, 2.62)]
R0 = (-5.31, 8.19, -4.2, 5.19)  # block 0 uv rect rooted in footprint bbox [-9.1, 11.98] x [-7.33, 5.19]
R1 = (2.49, 11.98, -7.33, -0.44)  # block 1 uv rect rooted in footprint bbox [-9.1, 11.98] x [-7.33, 5.19]
R2 = (-8.05, -1.72, -3.57, 2.06)  # block 2 uv rect rooted in footprint bbox [-9.1, 11.98] x [-7.33, 5.19]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.0, ('hip', 8.4, 2.6))
    s.block(*R1, 3.4, ('hip', 4.4, 1.6))
    s.block(*R2, 6.0, ('gable_v', 8.0))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.2, 0.45, 0.75], 1.0, 3.6, 5.6, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.25, 0.6], 1.05, 0.8, 3.0, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.0, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 3.8, 5.6, 'rect')
    s.wins(s.fW(R2[0],R2[2],R2[3]), [0.5], 1.1, 3.6, 5.8, 'arch')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.2, 'rect')
    s.porch(R0[0]+3.5,R1[1]-0.3,R1[2]-0.1,R1[3]+0.4,0.5,3.3,'S',[(R0[0]+4.0,R1[2]+0.2),(R0[0]+7.0,R1[2]+0.2),(R1[1]-0.6,R1[2]+0.2)])  # partial porch curved brackets
    s.box(R2[0]-0.2,R2[1]+0.2,R2[2]-0.9,R2[2]+0.1,3.35,3.55,'trim')  # balcony deck
    s.box(R2[0]-0.2,R2[1]+0.2,R2[2]-0.95,R2[2]-0.8,3.55,4.35,'trim')  # balcony balustrade
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.7)
    s.chimney((R0[0]+R0[1])/2+2,(R0[2]+R0[3])/2,7.6,8.8,0.75)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.82, 0.74, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.2, 0.24, 0.28, 1], texture='clapboard', eave=6.0, total=8.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
