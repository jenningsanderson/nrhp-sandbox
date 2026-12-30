#!/usr/bin/env python3
"""Wenatchee Fire Station #1 (04000953), Wenatchee, Chelan County, Washington — individual manual sculpt.
Evidence: S7: 2 brick commercial flat parapet storefront paired upper. Photo brick corner storefront.
Footprint: Overture 2026-12-16.0 GERS 93b233f3-8d4b-46a5-b0a7-8d693ad6c995, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.3123234, 47.4213467]); local u axis 28.43 deg from east
(longest footprint edge), u [-8.96, 16.86], v [-9.91, 7.43]. Heights eave 8.2m total 9.4m from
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
 {'gersId':'93b233f3-8d4b-46a5-b0a7-8d693ad6c995','version':2,
  'outline':[[-120.312431,47.4213325],[-120.3124437,47.4213278],[-120.3123645,47.4212295],[-120.3120638,47.4213404],[-120.3121746,47.421478],[-120.3124627,47.4213717],[-120.312431,47.4213325]]},
]
footprints.use(FOOTPRINTS)
REF = '04000953'; GERS = '93b233f3-8d4b-46a5-b0a7-8d693ad6c995'; NAME = 'Wenatchee Fire Station #1'
ANCHOR = (-120.3123234, 47.4213467)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 28.43  # local u axis, degrees from east
FOOTPRINT = [(-8.11, -1.56), (-9.06, -2.08), (-3.1, -12.95), (19.55, -0.69), (11.21, 14.52), (-10.49, 2.77)]
R0 = (-8.96, 16.86, -9.91, 7.43)  # block 0 uv rect rooted in footprint bbox [-8.96, 16.86] x [-9.91, 7.43]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 8.2, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.4, 1.2, 4.0, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.4, 4.8, 7.6, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.18, 0.4, 0.62, 0.84], 1.35, 4.8, 7.6, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.18, 0.4, 0.62, 0.84], 1.35, 1.2, 4.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.25, 0.55, 0.82], 1.3, 4.8, 7.4, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.3, 0.65], 1.3, 4.8, 7.4, 'rect')
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,2.2,0.35,3.9,True)
    s.box((R0[0]+R0[1])/2-2.6,(R0[0]+R0[1])/2+2.6,R0[2]-1.1,R0[2]+0.1,3.9,4.25,'trim')  # canopy
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.box(R0[0]-0.25,R0[1]+0.25,R0[2]-0.25,R0[3]+0.25,8.2,8.9,'trim')
    s.band(s.fS(R0[0],R0[1],R0[2]),4.35,4.75)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),7.65,8.2)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),7.65,8.2)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.6, 0.42, 0.36, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=8.2, total=9.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
