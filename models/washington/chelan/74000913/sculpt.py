#!/usr/bin/env python3
"""Stehekin School (74000913), Stehekin, Chelan County, Washington — individual manual sculpt.
Evidence: S7: 2 brick gable schoolhouse arch entry paired upper. Photo brick gable arch.
Footprint: Overture 2026-12-16.0 GERS 7995faeb-c141-4f03-b8b4-fc57c603e336, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.6977533, 48.3409423]); local u axis 60.89 deg from east
(longest footprint edge), u [-6.76, 6.76], v [-2.74, 2.74]. Heights eave 7.2m total 10.6m from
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
 {'gersId':'7995faeb-c141-4f03-b8b4-fc57c603e336','version':1,
  'outline':[[-120.6977652,48.3408771],[-120.6976765,48.3409836],[-120.6977413,48.3410075],[-120.69783,48.3409009],[-120.6977652,48.3408771]]},
]
footprints.use(FOOTPRINTS)
REF = '74000913'; GERS = '7995faeb-c141-4f03-b8b4-fc57c603e336'; NAME = 'Stehekin School'
ANCHOR = (-120.6977533, 48.3409423)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 60.89  # local u axis, degrees from east
FOOTPRINT = [(-0.88, -7.2), (5.68, 4.57), (0.88, 7.21), (-5.68, -4.57)]
R0 = (-5.95, 5.95, -2.3, 2.3)  # block 0 uv rect rooted in footprint bbox [-6.76, 6.76] x [-2.74, 2.74]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 7.2, ('gable_u', 10.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.15, 4.0, 6.5, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.7, 0.86], 1.6, 0.7, 3.4, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.5], 1.7, 4.0, 7.0, 'arch')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.1, 4.0, 6.5, 'arch')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.25, 0.55, 0.82], 1.1, 4.0, 6.5, 'arch')
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,2.0,0.35,3.5,True)
    s.box(R0[0]-0.2,R0[1]+0.2,R0[2]-0.2,R0[3]+0.2,7.2,7.75,'trim')
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.band(s.fS(R0[0],R0[1],R0[2]),3.65,4.0)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),6.65,7.2)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),6.65,7.2)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.58, 0.4, 0.34, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=7.2, total=10.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
