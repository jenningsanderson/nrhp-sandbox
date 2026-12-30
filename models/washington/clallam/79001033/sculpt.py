#!/usr/bin/env python3
"""Rosemary Inn (79001033), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: lodge 110x45 1.5 shingle medium gable porches veranda stone fireplace 76win. Photo entrance arch. Footprint merged cabins; lodge sub-rect.
Footprint: Overture 2026-12-16.0 GERS db01d072-f24c-475c-b95d-973dbef26cf8, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.7940383, 48.0595026]); local u axis -0.1 deg from east
(longest footprint edge), u [-19.18, 14.33], v [-16.26, 13.2]. Heights eave 4.6m total 8.0m from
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
 {'gersId':'db01d072-f24c-475c-b95d-973dbef26cf8','version':2,
  'outline':[[-123.794031,48.0593555],[-123.793916,48.0593554],[-123.7939157,48.0594962],[-123.7938457,48.0594962],[-123.7938455,48.0595503],[-123.7939231,48.0595504],[-123.7939229,48.0596218],[-123.7942958,48.0596222],[-123.794296,48.0595406],[-123.7941625,48.0595405],[-123.7941626,48.059521],[-123.7941426,48.059521],[-123.7941426,48.0595037],[-123.7940723,48.0595036],[-123.7940722,48.0595204],[-123.7940214,48.0595203],[-123.7940215,48.0594715],[-123.7939727,48.0594714],[-123.7939728,48.0594445],[-123.7940308,48.0594446],[-123.794031,48.0593555]]},
]
footprints.use(FOOTPRINTS)
REF = '79001033'; GERS = 'db01d072-f24c-475c-b95d-973dbef26cf8'; NAME = 'Rosemary Inn'
ANCHOR = (-123.7940383, 48.0595026)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -0.1  # local u axis, degrees from east
FOOTPRINT = [(0.54, -16.26), (9.1, -16.27), (9.12, -0.7), (14.33, -0.7), (14.34, 5.28), (8.57, 5.29), (8.58, 13.18), (-19.16, 13.23), (-19.17, 4.21), (-9.24, 4.19), (-9.25, 2.04), (-7.76, 2.04), (-7.76, 0.13), (-2.53, 0.12), (-2.52, 1.97), (1.26, 1.96), (1.25, -3.43), (4.88, -3.44), (4.87, -6.42), (0.56, -6.41)]
R0 = (-17.84, 12.99, -6.24, 4.95)  # block 0 uv rect rooted in footprint bbox [-19.18, 14.33] x [-16.26, 13.2]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.6, ('gable_u', 7.6))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.08, 0.18, 0.28, 0.38, 0.48, 0.58, 0.68, 0.78, 0.88], 1.15, 1.15, 3.5, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.13, 0.33, 0.53, 0.73, 0.9], 1.05, 4.0, 5.6, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.15, 0.35, 0.55, 0.75, 0.9], 1.1, 1.15, 3.5, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.porch((R0[0]+R0[1])/2-3.4,(R0[0]+R0[1])/2+3.4,R0[2]-2.2,R0[2]+0.1,0.55,3.7,'S',[((R0[0]+R0[1])/2-3.0,R0[2]-1.9),((R0[0]+R0[1])/2,R0[2]-1.9),((R0[0]+R0[1])/2+3.0,R0[2]-1.9)])  # veranda
    s.chimney((R0[0]+R0[1])/2,(R0[2]+R0[3])/2,7.0,8.0,1.25)  # stone fireplace
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.62, 0.52, 0.4, 1], roof=[0.42, 0.37, 0.29, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=4.6, total=8.0,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
