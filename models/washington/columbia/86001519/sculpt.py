#!/usr/bin/env python3
"""Dexter House No. 1 (86001519), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: Downingesque steep cross gables, Gothic windows brick labels, porch flattened Gothic arches, bay 3 flat-arch, Dexter brick addition. Photo: dark brick twin front gables porch.
Footprint: Overture 2026-12-16.0 GERS 9215aa8c-1e76-49f1-a30a-5dc320de43da, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9724705, 46.318352]); local u axis -61.71 deg from east
(longest footprint edge), u [-8.88, 8.88], v [-4.18, 4.18]. Heights eave 5.4m total 9.0m from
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
 {'gersId':'9215aa8c-1e76-49f1-a30a-5dc320de43da','version':4,
  'outline':[[-117.9725732,46.3184048],[-117.9724639,46.3182636],[-117.9723679,46.3182991],[-117.9724772,46.3184403],[-117.9725732,46.3184048]]},
]
footprints.use(FOOTPRINTS)
REF = '86001519'; GERS = '9215aa8c-1e76-49f1-a30a-5dc320de43da'; NAME = 'Dexter House No. 1'
ANCHOR = (-117.9724705, 46.318352)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -61.71  # local u axis, degrees from east
FOOTPRINT = [(-7.89, 5.84), (0.51, -9.77), (7.89, -5.84), (-0.51, 9.77)]
R0 = (-7.99, 7.99, -2.93, 3.34)  # block 0 uv rect rooted in footprint bbox [-8.88, 8.88] x [-4.18, 4.18]
R1 = (0.89, 7.99, -4.18, 0.42)  # block 1 uv rect rooted in footprint bbox [-8.88, 8.88] x [-4.18, 4.18]
R2 = (-7.99, -1.78, -4.18, 0.0)  # block 2 uv rect rooted in footprint bbox [-8.88, 8.88] x [-4.18, 4.18]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.4, ('gable_u', 8.4))
    s.block(*R1, 5.4, ('gable_v', 8.8))
    s.block(*R2, 4.6, ('gable_v', 7.4))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 1.15, 3.8, 6.4, 'arch')
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.28, 0.72], 1.25, 0.8, 3.2, 'arch')
    s.wins(s.fS(R2[0],R2[1],R2[2]), [0.5], 1.1, 3.4, 5.8, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.45], 1.05, 3.8, 6.0, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.6], 1.0, 1.0, 3.0, 'rect')
    s.porch(R1[0]-0.2,R1[1]+0.1,R1[2]-1.8,R1[2]+0.1,0.5,3.3,'S',[(R1[0]+0.3,R1[2]-1.5),((R1[0]+R1[1])/2,R1[2]-1.5),(R1[1]-0.3,R1[2]-1.5)])  # porch Gothic arches
    s.door(s.fS(R1[0],R1[1],R1[2]),0.5,1.2,0.5,2.9,False)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.chimney((R0[0]+R0[1])/2,(R0[2]+R0[3])/2,8.0,9.0,0.75)
    s.chimney(R0[0]+2.5,(R0[2]+R0[3])/2,7.2,8.4,0.7)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),4.85,5.4)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),4.85,5.4)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.52, 0.34, 0.28, 1], roof=[0.34, 0.32, 0.3, 1],
                     accent=[0.82, 0.78, 0.7, 1], texture='brick', eave=5.4, total=9.0,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
