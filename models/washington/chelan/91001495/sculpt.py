#!/usr/bin/env python3
"""Ruby Theater (91001495), Chelan, Chelan County, Washington — individual manual sculpt.
Evidence: S7: 1.5 steep gable clipped drop porch dormer. Photo steep porch dormer.
Footprint: Overture 2026-12-16.0 GERS 23c3446b-c9db-47d4-87ce-6f89096a818d, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.0174259, 47.8402041]); local u axis 88.17 deg from east
(longest footprint edge), u [-15.83, 15.83], v [-4.38, 4.38]. Heights eave 5.4m total 8.8m from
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
 {'gersId':'23c3446b-c9db-47d4-87ce-6f89096a818d','version':1,
  'outline':[[-120.0174778,47.8403485],[-120.0174912,47.8400623],[-120.0173741,47.8400598],[-120.0173607,47.840346],[-120.0174778,47.8403485]]},
]
footprints.use(FOOTPRINTS)
REF = '91001495'; GERS = '23c3446b-c9db-47d4-87ce-6f89096a818d'; NAME = 'Ruby Theater'
ANCHOR = (-120.0174259, 47.8402041)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 88.17  # local u axis, degrees from east
FOOTPRINT = [(-3.87, 15.96), (-4.88, -15.68), (3.87, -15.96), (4.88, 15.68)]
R0 = (-14.25, 14.25, -3.33, 3.5)  # block 0 uv rect rooted in footprint bbox [-15.83, 15.83] x [-4.38, 4.38]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.4, ('gable_u', 8.4))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.38, 0.62, 0.84], 1.05, 0.95, 3.3, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.38, 0.62, 0.84], 1.05, 3.8, 5.7, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 0.95, 3.3, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 3.8, 5.7, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.porch(R0[1]-3.6,R0[1]+0.6,R0[2]-1.9,R0[2]+0.1,0.55,3.55,'S',[(R0[1]-3.2,R0[2]-1.6),(R0[1]+0.2,R0[2]-1.6)])  # corner porch
    s.dormer(R0[0]+3.2,(R0[2]+R0[3])/2-2.0,(0,-1),1.7,5.2,7.2,1.8,'gable')
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    s.chimney((R0[0]+R0[1])/2+1.5,(R0[2]+R0[3])/2,8.0,8.8,0.75)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.84, 0.8, 0.72, 1], roof=[0.38, 0.36, 0.34, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=5.4, total=8.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
