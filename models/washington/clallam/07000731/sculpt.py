#!/usr/bin/env python3
"""Humes Ranch Cabin (Boundary Increase) (07000731), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: 15x18 log stone intersecting gables hip porch addition. Photo long log shake porch.
Footprint: Overture 2026-12-16.0 GERS 610d79fd-23cd-40b5-a925-7e9350ad5c22, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.5467116, 47.9495978]); local u axis -14.99 deg from east
(longest footprint edge), u [-5.2, 6.14], v [-2.42, 3.62]. Heights eave 2.9m total 4.9m from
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
 {'gersId':'610d79fd-23cd-40b5-a925-7e9350ad5c22','version':1,
  'outline':[[-123.5466195,47.9496151],[-123.5467662,47.9496416],[-123.5467874,47.9495889],[-123.546744,47.949581],[-123.5466408,47.9495623],[-123.5466195,47.9496151]]},
]
footprints.use(FOOTPRINTS)
REF = '07000731'; GERS = '610d79fd-23cd-40b5-a925-7e9350ad5c22'; NAME = 'Humes Ranch Cabin (Boundary Increase)'
ANCHOR = (-123.5467116, 47.9495978)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -14.99  # local u axis, degrees from east
FOOTPRINT = [(6.87, 1.91), (-4.07, 4.84), (-5.65, -0.98), (-2.42, -1.85), (5.28, -3.92)]
R0 = (-4.63, 2.51, -1.94, 3.14)  # block 0 uv rect rooted in footprint bbox [-5.2, 6.14] x [-2.42, 3.62]
R1 = (1.83, 5.91, -1.33, 2.53)  # block 1 uv rect rooted in footprint bbox [-5.2, 6.14] x [-2.42, 3.62]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 2.9, ('gable_u', 4.7))
    s.block(*R1, 2.7, ('gable_u', 4.3))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.28, 0.72], 0.85, 1.15, 2.45, 'rect')
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 0.85, 1.1, 2.35, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 0.8, 1.15, 2.4, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.35, 0.7], 0.8, 1.15, 2.4, 'rect')
    s.porch(R0[0]+0.2,R1[1]-0.2,R0[2]-1.75,R0[2]+0.1,0.4,2.75,'S',[(R0[0]+0.7,R0[2]-1.45),((R0[0]+R1[1])/2,R0[2]-1.45),(R1[1]-0.7,R0[2]-1.45)])  # porch log posts
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,0.95,0.4,2.45,False)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.4)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.48, 0.38, 0.28, 1], roof=[0.44, 0.38, 0.3, 1],
                     accent=[0.2, 0.24, 0.28, 1], texture='stone', eave=2.9, total=4.9,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
