#!/usr/bin/env python3
"""Hidden Lake Peak Lookout (87001184), Marblemount, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 14x14 lookout gable cedar band five sash shutters. Photo tiny cabin rock.
Footprint: Overture 2026-12-16.0 GERS f0e86f81-35d1-4a2a-aea3-a7dd740ef4d2, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-121.2051666, 48.4954502]); local u axis 19.65 deg from east
(longest footprint edge), u [-2.85, 2.85], v [-2.39, 2.39]. Heights eave 3.4m total 5.2m from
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
 {'gersId':'f0e86f81-35d1-4a2a-aea3-a7dd740ef4d2','version':1,
  'outline':[[-121.2051414,48.4954792],[-121.205214,48.4954619],[-121.2051919,48.4954213],[-121.2051193,48.4954386],[-121.2051414,48.4954792]]},
]
footprints.use(FOOTPRINTS)
REF = '87001184'; GERS = 'f0e86f81-35d1-4a2a-aea3-a7dd740ef4d2'; NAME = 'Hidden Lake Peak Lookout'
ANCHOR = (-121.2051666, 48.4954502)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 19.65  # local u axis, degrees from east
FOOTPRINT = [(1.86, 3.2), (-3.49, 1.29), (-1.86, -3.2), (3.49, -1.29)]
R0 = (-2.51, 2.51, -2.1, 2.1)  # block 0 uv rect rooted in footprint bbox [-2.85, 2.85] x [-2.39, 2.39]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.4, ('gable_u', 5.0))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.32, 0.5, 0.68, 0.86], 0.78, 1.55, 3.15, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.14, 0.32, 0.5, 0.68, 0.86], 0.78, 1.55, 3.15, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.16, 0.36, 0.56, 0.76, 0.92], 0.72, 1.55, 3.15, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 1.0, 0.25, 2.5, 'rect')
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.15,R0[2]-0.95,0.95,1.12,'trim')  # catwalk
    s.box(R0[0]+0.3,R0[1]-0.3,R0[3]+0.95,R0[3]+1.15,0.95,1.12,'trim')
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.45)
    s.chimney((R0[0]+R0[1])/2,(R0[2]+R0[3])/2,4.6,5.2,0.5)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),3.0,3.3)  # judge fix: eave/water-table band, bay rhythm
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.72, 0.66, 0.56, 1], roof=[0.42, 0.36, 0.28, 1],
                     accent=[0.18, 0.24, 0.3, 1], texture='clapboard', eave=3.4, total=5.2,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
