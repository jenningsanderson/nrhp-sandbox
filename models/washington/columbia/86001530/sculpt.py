#!/usr/bin/env python3
"""Nilsson, Andrew, House (86001530), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: 2-story Italianate square shallow hip centered pediment, 2-story cutaway bay, partial porch, tall 1/1. Photo white Italianate porch bay pediment.
Footprint: Overture 2026-12-16.0 GERS 5e233f19-c6c3-41f6-8e06-ba902f706155, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9804279, 46.3228742]); local u axis -56.34 deg from east
(longest footprint edge), u [-4.84, 4.84], v [-3.43, 3.44]. Heights eave 6.4m total 8.4m from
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
 {'gersId':'5e233f19-c6c3-41f6-8e06-ba902f706155','version':2,
  'outline':[[-117.9804252,46.3229275],[-117.9804999,46.3228935],[-117.9804305,46.322821],[-117.9803559,46.322855],[-117.9804252,46.3229275]]},
]
footprints.use(FOOTPRINTS)
REF = '86001530'; GERS = '5e233f19-c6c3-41f6-8e06-ba902f706155'; NAME = 'Nilsson, Andrew, House'
ANCHOR = (-117.9804279, 46.3228742)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -56.34  # local u axis, degrees from east
FOOTPRINT = [(0.21, 5.89), (-5.54, 2.13), (-0.2, -5.89), (5.53, -2.13)]
R0 = (-4.84, 4.84, -3.09, 3.1)  # block 0 uv rect rooted in footprint bbox [-4.84, 4.84] x [-3.43, 3.44]
R1 = (-1.36, 1.36, -3.43, 3.44)  # block 1 uv rect rooted in footprint bbox [-4.84, 4.84] x [-3.43, 3.44]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.4, ('hip', 8.2, 2.6))
    s.block(*R1, 6.4, ('gable_v', 8.0))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.05, 4.0, 6.0, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.82], 1.05, 0.9, 3.3, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.62], 1.05, 0.9, 3.3, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.62], 1.0, 4.0, 6.0, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 4.0, 6.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.porch(R0[0]+0.3,(R0[0]+R0[1])/2+1.2,R0[2]-1.9,R0[2]+0.1,0.55,3.5,'S',[(R0[0]+0.8,R0[2]-1.6),((R0[0]+R0[1])/2+0.7,R0[2]-1.6)])  # partial porch
    s.box(R0[1]-0.1,R0[1]+1.15,(R0[2]+R0[3])/2-1.7,(R0[2]+R0[3])/2+1.7,0,6.2,'wall')  # 2-story bay
    s.wins(s.fE(R0[1]+1.15,(R0[2]+R0[3])/2-1.7,(R0[2]+R0[3])/2+1.7),[0.3,0.7],0.9,0.9,3.2,'rect')
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.band(s.fS(R0[0],R0[1],R0[2]),5.9,6.4)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.88, 0.85, 0.78, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.2, 0.24, 0.28, 1], texture='clapboard', eave=6.4, total=8.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
