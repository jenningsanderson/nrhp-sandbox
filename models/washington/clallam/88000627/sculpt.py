#!/usr/bin/env python3
"""Dungeness School (88000627), Dungeness, Clallam County, Washington — individual manual sculpt.
Evidence: S7: 2 frame drop L orig+wing gable porch banks 6/6 belfry. Photo white school belfry banks.
Footprint: Overture 2026-12-16.0 GERS 8c21eaa8-9dd9-43d9-8d45-e942f0506585, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.1284223, 48.142735]); local u axis 88.96 deg from east
(longest footprint edge), u [-8.07, 7.9], v [-11.67, 7.37]. Heights eave 7.0m total 11.8m from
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
 {'gersId':'8c21eaa8-9dd9-43d9-8d45-e942f0506585','version':4,
  'outline':[[-123.1284246,48.1427911],[-123.12852,48.1427923],[-123.128523,48.1426817],[-123.1284779,48.1426811],[-123.1284785,48.1426627],[-123.1282673,48.1426601],[-123.1282633,48.1428044],[-123.1284241,48.1428064],[-123.1284246,48.1427911]]},
]
footprints.use(FOOTPRINTS)
REF = '88000627'; GERS = '8c21eaa8-9dd9-43d9-8d45-e942f0506585'; NAME = 'Dungeness School'
ANCHOR = (-123.1284223, 48.142735)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 88.96  # local u axis, degrees from east
FOOTPRINT = [(-0.17, 6.2), (-7.25, 6.34), (-7.48, -5.89), (-4.13, -5.96), (-4.17, -7.99), (11.52, -8.28), (11.81, 7.67), (-0.13, 7.9)]
R0 = (-5.2, 7.58, -6.34, 6.99)  # block 0 uv rect rooted in footprint bbox [-8.07, 7.9] x [-11.67, 7.37]
R1 = (-7.75, 0.71, -11.29, 0.13)  # block 1 uv rect rooted in footprint bbox [-8.07, 7.9] x [-11.67, 7.37]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 7.0, ('gable_v', 9.6))
    s.block(*R1, 7.0, ('gable_u', 9.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.33, 0.5, 0.67, 0.84], 1.15, 1.1, 3.4, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.33, 0.5, 0.67, 0.84], 1.15, 4.1, 6.5, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.2, 0.45, 0.7, 0.88], 1.1, 4.1, 6.5, 'rect')
    s.wins(s.fW(R1[0],R1[2],R1[3]), [0.25, 0.55, 0.82], 1.1, 1.1, 3.4, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.16, 0.33, 0.5, 0.67, 0.84], 1.15, 4.1, 6.5, 'rect')
    s.box((R0[0]+R0[1])/2-1.15,(R0[0]+R0[1])/2+1.15,(R0[2]+R0[3])/2-1.15,(R0[2]+R0[3])/2+1.15,9.35,10.85,'wall')  # belfry
    s.roof((R0[0]+R0[1])/2-1.35,(R0[0]+R0[1])/2+1.35,(R0[2]+R0[3])/2-1.35,(R0[2]+R0[3])/2+1.35,10.85,('pyramid',11.8))
    s.porch((R0[0]+R0[1])/2-2.0,(R0[0]+R0[1])/2+2.0,R0[2]-2.0,R0[2]+0.1,0.65,3.7,'S',[((R0[0]+R0[1])/2-1.6,R0[2]-1.7),((R0[0]+R0[1])/2+1.6,R0[2]-1.7)])  # entry porch
    s.roof((R0[0]+R0[1])/2-2.0,(R0[0]+R0[1])/2+2.0,R0[2]-2.0,R0[2]+0.1,3.7,('gable_v',4.7))
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.65)
    s.band(s.fS(R0[0],R0[1],R0[2]),3.65,3.95)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.83, 0.76, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=7.0, total=11.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
