#!/usr/bin/env python3
"""Naval Lodge Elks Building (86000956), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: 5 concrete brick Renaissance tripartite storefront mezzanine S8bay E4 semicircular top lintels. Photo brick corner arched E.
Footprint: Overture 2026-12-16.0 GERS 2aafb56f-62ba-416c-a7fa-b84b6563ea05, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.4318155, 48.118585]); local u axis -31.03 deg from east
(longest footprint edge), u [-15.64, 15.63], v [-14.3, 14.41]. Heights eave 17.8m total 19.0m from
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
 {'gersId':'2aafb56f-62ba-416c-a7fa-b84b6563ea05','version':2,
  'outline':[[-123.432095,48.1185471],[-123.4317363,48.1184021],[-123.4315353,48.1186238],[-123.4318953,48.118767],[-123.432095,48.1185471]]},
]
footprints.use(FOOTPRINTS)
REF = '86000956'; GERS = '2aafb56f-62ba-416c-a7fa-b84b6563ea05'; NAME = 'Naval Lodge Elks Building'
ANCHOR = (-123.4318155, 48.118585)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -31.03  # local u axis, degrees from east
FOOTPRINT = [(-20.77, -4.19), (5.88, -20.22), (20.82, 4.29), (-5.93, 20.12)]
R0 = (-15.64, 15.63, -14.3, 14.41)  # block 0 uv rect rooted in footprint bbox [-15.64, 15.63] x [-14.3, 14.41]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 17.8, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.1, 0.22, 0.34, 0.46, 0.58, 0.7, 0.82, 0.92], 1.55, 6.4, 10.2, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.1, 0.22, 0.34, 0.46, 0.58, 0.7, 0.82, 0.92], 1.55, 11.0, 14.8, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.7, 0.86], 2.7, 0.6, 4.6, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.5, 0.7, 0.86], 1.5, 15.6, 17.2, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.2, 0.42, 0.64, 0.86], 1.9, 6.4, 14.6, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.2, 0.5, 0.8], 2.5, 0.6, 4.6, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.2, 0.45, 0.7, 0.88], 1.4, 11.0, 14.6, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.25, 0.55, 0.82], 1.4, 11.0, 14.6, 'rect')
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,2.6,0.35,4.6,True)
    s.band(s.fS(R0[0],R0[1],R0[2]),5.55,6.05)  # mezzanine cornice
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.box(R0[0]-0.25,R0[1]+0.25,R0[2]-0.25,R0[3]+0.25,17.8,18.55,'trim')
    s.band(s.fS(R0[0],R0[1],R0[2]),15.05,15.45)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),17.25,17.8)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),17.25,17.8)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.58, 0.4, 0.34, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=17.8, total=19.0,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
