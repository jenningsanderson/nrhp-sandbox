#!/usr/bin/env python3
"""Lucerne Guard Station (91000160), Lucerne, Chelan County, Washington — individual manual sculpt.
Evidence: S7: 2 frame side gable double sash center porch 2 chimneys. Photo white school porch gable.
Footprint: Overture 2026-12-16.0 GERS eda45cc5-afaf-4b12-a28f-480d3ed69f4e, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.5903339, 48.202117]); local u axis -28.95 deg from east
(longest footprint edge), u [-8.54, 7.54], v [-4.24, 6.23]. Heights eave 7.4m total 10.2m from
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
 {'gersId':'eda45cc5-afaf-4b12-a28f-480d3ed69f4e','version':3,
  'outline':[[-120.5902043,48.2021333],[-120.5903935,48.2022035],[-120.5904476,48.2021386],[-120.5903349,48.2020969],[-120.5903498,48.2020791],[-120.5902732,48.2020507],[-120.5902043,48.2021333]]},
]
footprints.use(FOOTPRINTS)
REF = '91000160'; GERS = 'eda45cc5-afaf-4b12-a28f-480d3ed69f4e'; NAME = 'Lucerne Guard Station'
ANCHOR = (-120.5903339, 48.202117)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -28.95  # local u axis, degrees from east
FOOTPRINT = [(9.61, 1.8), (-4.42, 9.56), (-8.44, 2.39), (-0.08, -2.22), (-1.18, -4.19), (4.5, -7.33)]
R0 = (-7.58, 6.58, -3.4, 5.39)  # block 0 uv rect rooted in footprint bbox [-8.54, 7.54] x [-4.24, 6.23]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 7.4, ('gable_u', 9.8))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.26, 0.4, 0.6, 0.74, 0.88], 1.05, 1.2, 3.6, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.26, 0.4, 0.6, 0.74, 0.88], 1.05, 4.3, 6.6, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.65], 1.0, 4.3, 6.6, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.6, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.2, 0.45, 0.7, 0.88], 1.0, 4.3, 6.6, 'rect')
    s.porch((R0[0]+R0[1])/2-2.2,(R0[0]+R0[1])/2+2.2,R0[2]-2.0,R0[2]+0.1,0.6,3.8,'S',[((R0[0]+R0[1])/2-1.8,R0[2]-1.7),((R0[0]+R0[1])/2+1.8,R0[2]-1.7)])  # entry porch
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.7,0.6,3.6,True)
    s.steps(s.fS(R0[0],R0[1],R0[2]-2.0),0.5,3.4,0.6,4)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.chimney(R0[0]+3.0,(R0[2]+R0[3])/2,9.2,10.2,0.75)
    s.chimney(R0[1]-3.0,(R0[2]+R0[3])/2,9.2,10.2,0.75)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.83, 0.76, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=7.4, total=10.2,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
