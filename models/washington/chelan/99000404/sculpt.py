#!/usr/bin/env python3
"""Lord, Richard Hinton, House (99000404), Chelan, Chelan County, Washington — individual manual sculpt.
Evidence: S7: 1.5 drop center porch log dormers stone end chimney center door. Photo stone chimney porch rustic.
Footprint: Overture 2026-12-16.0 GERS 63198117-35e8-4f38-918a-c9352fa6bd91, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.0175652, 47.8459055]); local u axis 87.99 deg from east
(longest footprint edge), u [-9.25, 9.25], v [-5.21, 5.21]. Heights eave 3.3m total 6.0m from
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
 {'gersId':'63198117-35e8-4f38-918a-c9352fa6bd91','version':2,
  'outline':[[-120.0176392,47.8458236],[-120.0174999,47.8458203],[-120.0174912,47.8459875],[-120.0176305,47.8459908],[-120.0176392,47.8458236]]},
]
footprints.use(FOOTPRINTS)
REF = '99000404'; GERS = '63198117-35e8-4f38-918a-c9352fa6bd91'; NAME = 'Lord, Richard Hinton, House'
ANCHOR = (-120.0175652, 47.8459055)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 87.99  # local u axis, degrees from east
FOOTPRINT = [(-5.53, -9.06), (4.88, -9.42), (5.53, 9.06), (-4.88, 9.42)]
R0 = (-8.51, 8.51, -4.17, 4.38)  # block 0 uv rect rooted in footprint bbox [-9.25, 9.25] x [-5.21, 5.21]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.3, ('gable_u', 5.8))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.36, 0.64, 0.84], 0.95, 1.15, 2.8, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.2, 0.45, 0.72, 0.88], 0.95, 1.15, 2.8, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.5], 0.85, 3.6, 4.9, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 0.9, 1.2, 2.75, 'rect')
    s.porch((R0[0]+R0[1])/2-1.9,(R0[0]+R0[1])/2+1.9,R0[2]-2.0,R0[2]+0.1,0.65,3.15,'S',[((R0[0]+R0[1])/2-1.5,R0[2]-1.7),((R0[0]+R0[1])/2+1.5,R0[2]-1.7)])  # rustic porch
    s.roof((R0[0]+R0[1])/2-1.9,(R0[0]+R0[1])/2+1.9,R0[2]-2.0,R0[2]+0.1,3.15,('gable_v',4.15))
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.05,0.65,2.85,False)
    s.chimney(R0[0]+0.75,(R0[2]+R0[3])/2,3.1,6.0,1.25)  # stone chimney
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.65)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.58, 0.44, 0.34, 1], roof=[0.42, 0.37, 0.3, 1],
                     accent=[0.86, 0.82, 0.74, 1], texture='clapboard', eave=3.3, total=6.0,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
