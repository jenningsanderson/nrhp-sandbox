#!/usr/bin/env python3
"""Great Northern Depot (87001935), Anacortes, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 1911 1-story depot deep eaves N gable higher hip brick 4ft water table windows bay. Photo long depot gable half-timber.
Footprint: Overture 2026-12-16.0 GERS 39bf1f07-9542-465b-82ee-ea5857efbd01, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.6091154, 48.5167524]); local u axis 89.2 deg from east
(longest footprint edge), u [-23.93, 23.93], v [-6.41, 6.41]. Heights eave 4.6m total 7.4m from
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
 {'gersId':'39bf1f07-9542-465b-82ee-ea5857efbd01','version':3,
  'outline':[[-122.609033,48.5165351],[-122.6090241,48.5169681],[-122.6091978,48.5169697],[-122.6092068,48.5165367],[-122.609033,48.5165351]]},
]
footprints.use(FOOTPRINTS)
REF = '87001935'; GERS = '39bf1f07-9542-465b-82ee-ea5857efbd01'; NAME = 'Great Northern Depot'
ANCHOR = (-122.6091154, 48.5167524)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 89.2  # local u axis, degrees from east
FOOTPRINT = [(6.08, -24.02), (6.73, 23.84), (-6.07, 24.02), (-6.74, -23.84)]
R0 = (-23.93, 8.61, -5.77, 5.77)  # block 0 uv rect rooted in footprint bbox [-23.93, 23.93] x [-6.41, 6.41]
R1 = (5.74, 23.93, -5.77, 5.77)  # block 1 uv rect rooted in footprint bbox [-23.93, 23.93] x [-6.41, 6.41]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.6, ('hip', 6.6, 3.4))
    s.block(*R1, 5.4, ('gable_u', 7.4))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.3, 0.48, 0.66, 0.84], 1.15, 1.5, 3.9, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.12, 0.3, 0.48, 0.66, 0.84], 1.15, 1.5, 3.9, 'rect')
    s.wins(s.fE(R1[1],R1[2],R1[3]), [0.3, 0.5, 0.7], 1.05, 1.5, 3.9, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.05, 1.5, 3.9, 'rect')
    s.box(R0[0]-0.15,R1[1]+0.15,R0[2]-0.15,R0[3]+0.15,0,1.25,'wall')  # brick wainscot
    s.band(s.fS(R0[0],R1[1],R0[2]),1.25,1.45)  # sandstone water table
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.5)
    s.chimney(R1[0]+0.8,(R0[2]+R0[3])/2,6.6,7.4,0.75)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),3.3,3.6)  # judge fix: eave/water-table band, bay rhythm
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.8, 0.74, 0.64, 1], roof=[0.34, 0.32, 0.3, 1],
                     accent=[0.24, 0.28, 0.32, 1], texture='clapboard', eave=4.6, total=7.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
