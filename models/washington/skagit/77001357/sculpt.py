#!/usr/bin/env python3
"""Anacortes Public Library (77001357), Anacortes, Skagit County, Washington — individual manual sculpt.
Evidence: S7: Greek cross 2-story basement buff brick flat skylight portico Ionic entablature high parapet pilaster wings. Photo classical Carnegie arched entry steps. Footprint 1121m2 Westminster Presbyterian merged; library core E sub-rect.
Footprint: Overture 2026-12-16.0 GERS c22802a2-3d67-4186-ac28-411a70fef855, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.6177335, 48.5153334]); local u axis -0.44 deg from east
(longest footprint edge), u [-30.66, 21.41], v [-14.06, 14.54]. Heights eave 7.6m total 8.6m from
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
 {'gersId':'c22802a2-3d67-4186-ac28-411a70fef855','version':3,
  'outline':[[-122.6177808,48.5154402],[-122.617781,48.5154165],[-122.6181346,48.5154183],[-122.6181482,48.5154182],[-122.6181492,48.5153362],[-122.618124,48.5153361],[-122.6181249,48.5152697],[-122.6181082,48.5152696],[-122.6181088,48.5152235],[-122.6177241,48.5152215],[-122.617724,48.5152329],[-122.6175657,48.5152321],[-122.6175661,48.5152055],[-122.6174985,48.5152051],[-122.6174978,48.5152567],[-122.6175235,48.5152568],[-122.6175227,48.5153246],[-122.6174566,48.5153243],[-122.6174563,48.5153495],[-122.617443,48.5153494],[-122.6174419,48.51544],[-122.6175562,48.5154406],[-122.6175559,48.5154641],[-122.6176724,48.5154647],[-122.6176727,48.5154396],[-122.6177808,48.5154402]]},
]
footprints.use(FOOTPRINTS)
REF = '77001357'; GERS = 'c22802a2-3d67-4186-ac28-411a70fef855'; NAME = 'Anacortes Public Library'
ANCHOR = (-122.6177335, 48.5153334)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -0.44  # local u axis, degrees from east
FOOTPRINT = [(-3.49, 11.8), (-3.5, 9.18), (-29.58, 9.38), (-30.58, 9.37), (-30.66, 0.31), (-28.8, 0.3), (-28.86, -7.04), (-27.63, -7.06), (-27.68, -12.15), (0.69, -12.37), (0.7, -11.11), (12.37, -11.2), (12.34, -14.14), (17.33, -14.19), (17.38, -8.48), (15.48, -8.47), (15.54, -0.98), (20.42, -1.01), (20.44, 1.78), (21.42, 1.77), (21.5, 11.78), (13.07, 11.85), (13.1, 14.44), (4.5, 14.51), (4.48, 11.74)]
R0 = (-3.58, 17.24, -8.91, 11.11)  # block 0 uv rect rooted in footprint bbox [-30.66, 21.41] x [-14.06, 14.54]
R1 = (1.62, 12.04, -13.49, 13.97)  # block 1 uv rect rooted in footprint bbox [-30.66, 21.41] x [-14.06, 14.54]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 7.6, ('flat',))
    s.block(*R1, 7.6, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 1.8, 2.2, 5.6, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.5, 2.6, 5.8, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.65], 1.4, 2.6, 5.8, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.3, 0.65], 1.4, 2.6, 5.8, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.4, 2.6, 5.8, 'rect')
    s.box(R1[0]-0.3,R1[1]+0.3,R1[2]-0.4,R1[2]+0.8,7.6,8.35,'trim')  # high parapet panel
    s.steps(s.fS(R1[0],R1[1],R1[2]),0.5,4.2,2.2,6)  # two tiers steps
    s.box(R1[0]+0.2,R1[0]+0.75,R1[2]-1.1,R1[2]-0.4,2.2,7.6,'trim'); s.box(R1[1]-0.75,R1[1]-0.2,R1[2]-1.1,R1[2]-0.4,2.2,7.6,'trim')  # Ionic portico columns
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,2.2)
    s.band(s.fS(R0[0],R0[1],R0[2]),6.9,7.6)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),7.05,7.6)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),7.05,7.6)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.8, 0.68, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.2, 0.24, 0.28, 1], texture='brick', eave=7.6, total=8.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
