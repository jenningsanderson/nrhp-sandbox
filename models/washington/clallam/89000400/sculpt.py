#!/usr/bin/env python3
"""Masonic Temple (89000400), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: Neoclassical rusticated block 55ft 100x80 shallow hip round casements entablature portico Corinthian. Photo temple portico ashlar. Main sub-rect.
Footprint: Overture 2026-12-16.0 GERS 8d1711bb-c277-4439-bd81-a8db5ecaa3f0, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.4364843, 48.1134301]); local u axis -31.77 deg from east
(longest footprint edge), u [-25.53, 11.4], v [-12.73, 13.48]. Heights eave 11.6m total 16.8m from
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
 {'gersId':'8d1711bb-c277-4439-bd81-a8db5ecaa3f0','version':2,
  'outline':[[-123.4363055,48.1134991],[-123.436679,48.1136546],[-123.4368665,48.1134538],[-123.4364964,48.1132998],[-123.4364708,48.1133271],[-123.43642,48.113306],[-123.4362944,48.1134404],[-123.4363419,48.1134602],[-123.4363055,48.1134991]]},
]
footprints.use(FOOTPRINTS)
REF = '89000400'; GERS = '8d1711bb-c277-4439-bd81-a8db5ecaa3f0'; NAME = 'Masonic Temple'
ANCHOR = (-123.4364843, 48.1134301)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -31.77  # local u axis, degrees from east
FOOTPRINT = [(13.29, 7.62), (-14.47, 24.81), (-28.41, 2.62), (-0.9, -14.41), (1.0, -11.39), (4.78, -13.72), (14.11, 1.14), (10.58, 3.32)]
R0 = (-19.62, 10.66, -11.68, 12.43)  # block 0 uv rect rooted in footprint bbox [-25.53, 11.4] x [-12.73, 13.48]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 11.6, ('hip', 14.2, 4.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.18, 0.38, 0.62, 0.82], 1.5, 1.6, 5.4, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.18, 0.38, 0.62, 0.82], 1.45, 6.8, 10.2, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.4, 0.62, 0.84], 1.4, 1.6, 5.2, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.4, 0.62, 0.84], 1.4, 6.8, 10.2, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.25, 0.55, 0.82], 1.4, 6.8, 10.2, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.3, 0.65], 1.4, 6.8, 10.2, 'rect')
    s.porch(R0[0]-3.4,R0[0]+0.1,R0[2]+1.2,R0[3]-1.2,1.15,11.6,'W',[(R0[0]-3.0,R0[2]+2.0),(R0[0]-3.0,(R0[2]+R0[3])/2-3.2),(R0[0]-3.0,(R0[2]+R0[3])/2+3.2),(R0[0]-3.0,R0[3]-2.0)])  # portico Corinthian
    s.box(R0[0]-3.6,R0[0]+0.2,R0[2]+0.9,R0[3]-0.9,11.6,12.7,'trim')  # portico entablature
    s.door(s.fW(R0[0],R0[2],R0[3]),0.5,2.4,1.15,5.4,True)
    s.steps(s.fW(R0[0],R0[2],R0[3]),0.5,5.2,1.15,5)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,1.15)
    s.box(R0[0]-0.25,R0[1]+0.25,R0[2]-0.25,R0[3]+0.25,11.6,12.7,'trim')
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),11.05,11.6)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),11.05,11.6)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.72, 0.68, 0.6, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.88, 0.85, 0.78, 1], texture='ashlar', eave=11.6, total=16.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
