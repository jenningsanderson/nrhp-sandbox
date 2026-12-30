#!/usr/bin/env python3
"""Dexter House No. 2 (86001520), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: intersecting gambrels compound arch hoods brick, bay triple rounded, gothic transom front gambrel, ornate ridge chimney. Photo gambrel front bay porch. Mansard approx gambrel.
Footprint: Overture 2026-12-16.0 GERS f7c4c4aa-cb69-4002-99fd-c50916f881df, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9811093, 46.3242879]); local u axis 33.28 deg from east
(longest footprint edge), u [-5.64, 5.77], v [-5.39, 4.4]. Heights eave 5.6m total 8.6m from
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
 {'gersId':'f7c4c4aa-cb69-4002-99fd-c50916f881df','version':2,
  'outline':[[-117.9810541,46.3243238],[-117.9811178,46.3242948],[-117.9811422,46.3243204],[-117.981202,46.3242931],[-117.9811315,46.3242194],[-117.9810081,46.3242757],[-117.9810541,46.3243238]]},
]
footprints.use(FOOTPRINTS)
REF = '86001520'; GERS = 'f7c4c4aa-cb69-4002-99fd-c50916f881df'; NAME = 'Dexter House No. 2'
ANCHOR = (-117.9811093, 46.3242879)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 33.28  # local u axis, degrees from east
FOOTPRINT = [(4.24, 3.97), (-0.65, 0.77), (-2.53, 3.6), (-7.13, 0.58), (-1.71, -7.57), (7.78, -1.34)]
R0 = (-5.64, 5.77, -4.41, 3.91)  # block 0 uv rect rooted in footprint bbox [-5.64, 5.77] x [-5.39, 4.4]
R1 = (-2.22, 2.58, -5.39, -0.5)  # block 1 uv rect rooted in footprint bbox [-5.64, 5.77] x [-5.39, 4.4]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.6, ('mansard', 8.2, 2.2))
    s.block(*R1, 5.6, ('gable_v', 8.6))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 1.2, 4.2, 6.8, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.05, 0.9, 3.4, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.0, 4.0, 5.9, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.2, 'arch')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.2, 'arch')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.box((R0[0]+R0[1])/2-2.0,(R0[0]+R0[1])/2+2.0,R0[2]-1.1,R0[2]+0.1,0,3.6,'wall')  # projecting bay
    s.wins(s.fS((R0[0]+R0[1])/2-2.0,(R0[0]+R0[1])/2+2.0,R0[2]-1.1),[0.22,0.5,0.78],0.85,0.9,3.3,'arch')  # triple rounded windows
    s.porch(R0[1]-3.6,R0[1]+0.1,R0[2]-1.7,R0[2]+0.1,0.55,3.2,'S',[(R0[1]-3.2,R0[2]-1.4),(R0[1]-0.4,R0[2]-1.4)])
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.7)
    s.chimney((R0[0]+R0[1])/2,(R0[2]+R0[3])/2,7.8,8.6,0.85)  # ornate ridge chimney
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),5.05,5.6)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),5.05,5.6)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.56, 0.36, 0.3, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=5.6, total=8.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
