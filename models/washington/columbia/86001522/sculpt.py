#!/usr/bin/env python3
"""Flintner, Frank, House (86001522), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: massive 1.5-story side gable, two end gable dormers, shingle/vergeboards, centered recessed porch, elliptical windows, balcony. Photo broad gable dormer inset porch. Exact address, point 63m.
Footprint: Overture 2026-12-16.0 GERS c0b69cf0-686f-4b13-8dbd-e25441353190, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9734239, 46.3211175]); local u axis -51.35 deg from east
(longest footprint edge), u [-8.67, 8.67], v [-6.42, 6.42]. Heights eave 4.8m total 8.8m from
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
 {'gersId':'c0b69cf0-686f-4b13-8dbd-e25441353190','version':4,
  'outline':[[-117.9734284,46.3212144],[-117.9735596,46.3211424],[-117.9734193,46.3210205],[-117.9732882,46.3210925],[-117.9734284,46.3212144]]},
]
footprints.use(FOOTPRINTS)
REF = '86001522'; GERS = 'c0b69cf0-686f-4b13-8dbd-e25441353190'; NAME = 'Flintner, Frank, House'
ANCHOR = (-117.9734239, 46.3211175)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -51.35  # local u axis, degrees from east
FOOTPRINT = [(-0.35, 10.72), (-10.43, 2.76), (0.35, -10.72), (10.43, -2.76)]
R0 = (-8.67, 8.67, -5.39, 5.78)  # block 0 uv rect rooted in footprint bbox [-8.67, 8.67] x [-6.42, 6.42]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.8, ('gable_u', 8.4))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.84], 1.35, 0.9, 3.1, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.5], 1.15, 0.4, 2.9, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.0, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.0, 3.0, 'rect')
    s.dormer(R0[0]+3.2,(R0[2]+R0[3])/2-2.2,(0,-1),2.6,4.6,7.0,2.0,'gable')  # end gable dormer
    s.dormer(R0[1]-3.2,(R0[2]+R0[3])/2-2.2,(0,-1),2.6,4.6,7.0,2.0,'gable')
    s.porch((R0[0]+R0[1])/2-2.6,(R0[0]+R0[1])/2+2.6,R0[2]-1.9,R0[2]+0.1,0.5,3.3,'S',[((R0[0]+R0[1])/2-2.2,R0[2]-1.6),((R0[0]+R0[1])/2+2.2,R0[2]-1.6)])  # centered recessed porch
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    s.chimney((R0[0]+R0[1])/2+3,(R0[2]+R0[3])/2,7.8,8.8,0.75)
    s.opening(s.fE(R0[1],R0[2],R0[3]),0.5,1.0,4.6,5.6,'accent','disc')  # round gable window
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.84, 0.8, 0.72, 1], roof=[0.38, 0.36, 0.34, 1],
                     accent=[0.2, 0.24, 0.28, 1], texture='clapboard', eave=4.8, total=8.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
