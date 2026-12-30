#!/usr/bin/env python3
"""Sequim Opera House (91000632), Sequim, Clallam County, Washington — individual manual sculpt.
Evidence: S7: 2 wood 60x110 hip pent clapboard paired upper storefront. Photo clapboard gable storefront. Footprint merged; core sub-rect layered roof.
Footprint: Overture 2026-12-16.0 GERS e9906eac-78c7-4053-9d43-ea7018b94f7f, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.1026705, 48.0800789]); local u axis 89.42 deg from east
(longest footprint edge), u [-19.37, 26.74], v [-13.55, 10.69]. Heights eave 7.2m total 9.8m from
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
 {'gersId':'e9906eac-78c7-4053-9d43-ea7018b94f7f','version':2,
  'outline':[[-123.10265,48.0800072],[-123.1024893,48.0800069],[-123.1024847,48.0803195],[-123.1026027,48.0803201],[-123.1026048,48.0801463],[-123.1027952,48.0801473],[-123.1027968,48.0800165],[-123.1028144,48.0800166],[-123.1028169,48.0799049],[-123.10265,48.0799035],[-123.10265,48.0800072]]},
]
footprints.use(FOOTPRINTS)
REF = '91000632'; GERS = 'e9906eac-78c7-4053-9d43-ea7018b94f7f'; NAME = 'Sequim Opera House'
ANCHOR = (-123.1026705, 48.0800789)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 89.42  # local u axis, degrees from east
FOOTPRINT = [(1.52, -7.92), (13.47, -7.96), (13.82, 26.6), (5.04, 26.66), (4.88, 7.45), (-9.28, 7.56), (-9.39, -6.9), (-10.7, -6.88), (-10.89, -19.23), (1.52, -19.39)]
R0 = (-5.54, 13.83, -12.58, 9.72)  # block 0 uv rect rooted in footprint bbox [-19.37, 26.74] x [-13.55, 10.69]
R1 = (-5.54, 13.83, -12.58, 9.72)  # block 1 uv rect rooted in footprint bbox [-19.37, 26.74] x [-13.55, 10.69]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 7.2, ('gable_v', 9.6))
    s.block(*R1, 7.2, ('hip', 8.6, 2.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.2, 0.4, 0.6, 0.8], 1.25, 4.1, 6.5, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 2.4, 0.6, 3.5, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.15, 4.1, 6.5, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.2, 0.45, 0.7, 0.88], 1.1, 4.1, 6.5, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.35, 0.65], 1.1, 1.2, 3.4, 'rect')
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.9,0.35,3.55,True)  # storefront entry
    s.box(R0[0]-0.35,R0[1]+0.35,R0[2]-0.35,R0[3]+0.35,6.75,7.05,'roof')  # pent skirt
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.45)
    s.band(s.fS(R0[0],R0[1],R0[2]),3.7,4.0)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),3.3,3.6)  # judge fix: eave/water-table band, bay rhythm
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.58, 0.48, 0.4, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.86, 0.82, 0.74, 1], texture='clapboard', eave=7.2, total=9.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
