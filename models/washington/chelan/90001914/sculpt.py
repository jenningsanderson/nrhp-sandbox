#!/usr/bin/env python3
"""Sugarloaf Peak Lookout (90001914), Leavenworth, Chelan County, Washington — individual manual sculpt.
Evidence: S7: Craftsman 1.5 gable porch dormer brick chimney. Photo steep porch chimney.
Footprint: Overture 2026-12-16.0 GERS b64f2b91-93ee-48e6-bd93-f21dc45899b6, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.5279901, 47.7570077]); local u axis -30.65 deg from east
(longest footprint edge), u [-2.73, 2.69], v [-2.34, 2.35]. Heights eave 5.0m total 8.6m from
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
 {'gersId':'b64f2b91-93ee-48e6-bd93-f21dc45899b6','version':1,
  'outline':[[-120.5279434,47.7570134],[-120.5280044,47.7570382],[-120.5280374,47.7570021],[-120.5279754,47.7569772],[-120.5279434,47.7570134]]},
]
footprints.use(FOOTPRINTS)
REF = '90001914'; GERS = 'b64f2b91-93ee-48e6-bd93-f21dc45899b6'; NAME = 'Sugarloaf Peak Lookout'
ANCHOR = (-120.5279901, 47.7570077)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -30.65  # local u axis, degrees from east
FOOTPRINT = [(3.5, 0.63), (-1.07, 3.37), (-3.54, -0.62), (1.1, -3.37)]
R0 = (-2.3, 2.26, -1.68, 1.88)  # block 0 uv rect rooted in footprint bbox [-2.73, 2.69] x [-2.34, 2.35]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.0, ('gable_u', 8.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.38, 0.62, 0.84], 1.05, 0.95, 3.3, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.3, 0.7], 1.0, 3.8, 5.7, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 0.95, 3.3, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 0.95, 3.3, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.porch(R0[0]+0.3,R0[1]-0.3,R0[2]-2.0,R0[2]+0.1,0.55,3.55,'S',[(R0[0]+0.8,R0[2]-1.7),((R0[0]+R0[1])/2,R0[2]-1.7),(R0[1]-0.8,R0[2]-1.7)])
    s.dormer((R0[0]+R0[1])/2,(R0[2]+R0[3])/2-2.1,(0,-1),1.8,4.9,6.9,1.8,'gable')
    s.chimney(R0[1]-0.8,(R0[2]+R0[3])/2,5.6,8.6,1.0)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.83, 0.76, 1], roof=[0.38, 0.36, 0.34, 1],
                     accent=[0.56, 0.38, 0.3, 1], texture='clapboard', eave=5.0, total=8.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
