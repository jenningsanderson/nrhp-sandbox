#!/usr/bin/env python3
"""Wenatchee Carnegie Library (82004199), Wenatchee, Chelan County, Washington — individual manual sculpt.
Evidence: S7: 2 brick flat parapet paired windows center entry. Photo brick school flat.
Footprint: Overture 2026-12-16.0 GERS 5bf5daae-e1d5-40a2-89e6-508aff84b06b, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.3138163, 47.4233392]); local u axis 13.71 deg from east
(longest footprint edge), u [-8.61, 8.77], v [-9.94, 4.49]. Heights eave 6.4m total 7.6m from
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
 {'gersId':'5bf5daae-e1d5-40a2-89e6-508aff84b06b','version':2,
  'outline':[[-120.3139359,47.4233447],[-120.3138955,47.4232335],[-120.3136718,47.4232707],[-120.3137122,47.423382],[-120.3137842,47.42337],[-120.3137898,47.4233854],[-120.3138732,47.4233715],[-120.3138676,47.4233561],[-120.3139359,47.4233447]]},
]
footprints.use(FOOTPRINTS)
REF = '82004199'; GERS = '5bf5daae-e1d5-40a2-89e6-508aff84b06b'; NAME = 'Wenatchee Carnegie Library'
ANCHOR = (-120.3138163, 47.4233392)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 13.71  # local u axis, degrees from east
FOOTPRINT = [(-9.01, 0.6), (-5.97, -11.69), (10.88, -7.58), (7.84, 4.73), (2.42, 3.4), (1.99, 5.1), (-4.29, 3.57), (-3.87, 1.86)]
R0 = (-8.61, 8.77, -9.36, 3.91)  # block 0 uv rect rooted in footprint bbox [-8.61, 8.77] x [-9.94, 4.49]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.4, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.28, 0.44, 0.6, 0.76, 0.9], 1.35, 3.7, 5.9, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.28, 0.44, 0.6, 0.76, 0.9], 0.95, 1.0, 2.7, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.25, 0.55, 0.82], 1.3, 3.7, 5.9, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.25, 0.55, 0.82], 1.3, 3.7, 5.9, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.25, 0.55, 0.82], 1.3, 3.7, 5.9, 'rect')
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,2.0,0.35,3.1,True)
    s.steps(s.fS(R0[0],R0[1],R0[2]),0.5,3.6,0.35,3)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    s.box(R0[0]-0.22,R0[1]+0.22,R0[2]-0.22,R0[3]+0.22,6.4,7.05,'trim')
    s.band(s.fS(R0[0],R0[1],R0[2]),3.25,3.6)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),5.85,6.4)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),5.85,6.4)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.56, 0.38, 0.32, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=6.4, total=7.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
