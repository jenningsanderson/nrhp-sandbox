#!/usr/bin/env python3
"""Thronson, J. A., House (86001532), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: all-brick square steep gable-on-hip, 2-story pedimented pavilion two facades horseshoe arches, dentil belt, dormer. Photo brick cube pavilion arch steep roof.
Footprint: Overture 2026-12-16.0 GERS 1c8bc309-f5da-4453-a7bb-0c24dffc4bc6, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9731397, 46.3179748]); local u axis -56.57 deg from east
(longest footprint edge), u [-4.58, 7.68], v [-5.51, 5.8]. Heights eave 6.2m total 9.4m from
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
 {'gersId':'1c8bc309-f5da-4453-a7bb-0c24dffc4bc6','version':4,
  'outline':[[-117.9732324,46.317982],[-117.973145,46.3178899],[-117.9730217,46.3179458],[-117.9730987,46.3180268],[-117.9731651,46.3179967],[-117.9731755,46.3180077],[-117.9732324,46.317982]]},
]
footprints.use(FOOTPRINTS)
REF = '86001532'; GERS = '1c8bc309-f5da-4453-a7bb-0c24dffc4bc6'; NAME = 'Thronson, J. A., House'
ANCHOR = (-117.9731397, 46.3179748)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -56.57  # local u axis, degrees from east
FOOTPRINT = [(-7.12, 0.79), (-0.4, -9.39), (9.07, -3.21), (3.15, 5.75), (-1.95, 2.42), (-2.75, 3.63)]
R0 = (-3.97, 7.07, -4.61, 5.23)  # block 0 uv rect rooted in footprint bbox [-4.58, 7.68] x [-5.51, 5.8]
R1 = (-0.41, 3.51, -5.51, 0.71)  # block 1 uv rect rooted in footprint bbox [-4.58, 7.68] x [-5.51, 5.8]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.2, ('hip', 9.0, 2.8))
    s.block(*R1, 6.2, ('gable_v', 8.6))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 1.5, 0.5, 3.6, 'arch')
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 1.35, 4.0, 6.0, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.84], 1.05, 0.9, 3.4, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.84], 1.0, 4.0, 5.9, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.3, 'arch')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 4.0, 5.9, 'arch')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.box(R0[1]-0.1,R0[1]+1.5,(R0[2]+R0[3])/2-2.0,(R0[2]+R0[3])/2+2.0,0,6.2,'wall')  # 2-story pavilion side
    s.roof(R0[1]-0.1,R0[1]+1.5,(R0[2]+R0[3])/2-2.0,(R0[2]+R0[3])/2+2.0,6.2,('gable_u',8.2))
    s.opening(s.fE(R0[1]+1.5,(R0[2]+R0[3])/2-2.0,(R0[2]+R0[3])/2+2.0),0.5,1.4,0.5,3.5,'accent','arch')  # horseshoe arch
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.65)
    s.band(s.fS(R0[0],R0[1],R0[2]),3.55,3.85)  # dentil belt
    s.chimney((R0[0]+R0[1])/2,(R0[2]+R0[3])/2,8.6,9.4,0.8)
    s.dormer((R0[0]+R0[1])/2,(R0[2]+R0[3])/2+2.0,(0,1),1.5,6.0,7.8,1.5,'gable')
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),5.65,6.2)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),5.65,6.2)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.56, 0.36, 0.3, 1], roof=[0.38, 0.36, 0.34, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=6.2, total=9.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
