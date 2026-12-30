#!/usr/bin/env python3
"""Wilson Hotel (04001369), Anacortes, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 3 Romanesque L painted brick mural S E 5bay arch entry repeated. Photo streetscape brick hotel. Overture h rejected.
Footprint: Overture 2026-12-16.0 GERS e72b0154-f23a-4a54-844a-883ac25d73ff, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.6130304, 48.5156089]); local u axis -1.01 deg from east
(longest footprint edge), u [-22.32, 23.15], v [-14.29, 16.09]. Heights eave 11.2m total 12.4m from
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
 {'gersId':'e72b0154-f23a-4a54-844a-883ac25d73ff','version':2,
  'outline':[[-122.6133347,48.5155485],[-122.6131287,48.5155461],[-122.6131268,48.5156173],[-122.6130517,48.5156164],[-122.6130508,48.5156478],[-122.6129853,48.515647],[-122.6129841,48.5156948],[-122.6129593,48.5156945],[-122.6129639,48.5155232],[-122.6130386,48.5155241],[-122.6130398,48.5154797],[-122.61272,48.515476],[-122.6127127,48.5157507],[-122.6133292,48.5157579],[-122.6133347,48.5155485]]},
]
footprints.use(FOOTPRINTS)
REF = '04001369'; GERS = 'e72b0154-f23a-4a54-844a-883ac25d73ff'; NAME = 'Wilson Hotel'
ANCHOR = (-122.6130304, 48.5156089)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -1.01  # local u axis, degrees from east
FOOTPRINT = [(-22.44, -6.67), (-7.25, -6.94), (-7.11, 0.93), (-1.57, 0.83), (-1.5, 4.3), (3.33, 4.22), (3.41, 9.5), (5.24, 9.47), (4.9, -9.47), (-0.6, -9.37), (-0.69, -14.28), (22.89, -14.69), (23.43, 15.68), (-22.03, 16.48)]
R0 = (-20.05, 20.88, -12.77, 7.58)  # block 0 uv rect rooted in footprint bbox [-22.32, 23.15] x [-14.29, 16.09]
R1 = (-20.05, 2.69, 4.55, 15.48)  # block 1 uv rect rooted in footprint bbox [-22.32, 23.15] x [-14.29, 16.09]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 11.2, ('flat',))
    s.block(*R1, 11.2, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.14, 0.32, 0.5, 0.68, 0.86], 1.45, 4.2, 6.9, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.14, 0.32, 0.5, 0.68, 0.86], 1.45, 7.6, 10.4, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.14, 0.32, 0.68, 0.86], 1.7, 0.6, 3.6, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.35, 4.2, 6.9, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.35, 7.6, 10.4, 'rect')
    s.wins(s.fN(R1[0],R1[1],R1[3]), [0.25, 0.55, 0.82], 1.3, 7.6, 10.2, 'rect')
    s.door(s.fE(R0[1],R0[2],R0[3]),0.5,2.2,0.3,3.8,True)  # central arch entry
    s.opening(s.fE(R0[1],R0[2],R0[3]),0.5,1.9,7.6,10.6,'accent','arch')
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.box(R0[0]-0.22,R0[1]+0.22,R0[2]-0.22,R0[3]+0.22,11.2,11.9,'trim')
    s.band(s.fE(R0[1],R0[2],R0[3]),3.85,4.2)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),10.65,11.2)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),10.65,11.2)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.6, 0.42, 0.36, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=11.2, total=12.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
