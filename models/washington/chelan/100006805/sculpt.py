#!/usr/bin/env python3
"""Burke-Hill Apartments (100006805), Wenatchee, Chelan County, Washington — individual manual sculpt.
Evidence: NPS not digitized. Substitute: 1930 6-story 80ft brick Art Deco carved sign 119 Okanogan. Overture h rejected.
Footprint: Overture 2026-12-16.0 GERS 1795f33c-7f72-4f6b-8f6b-6cc85fb6b312, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.3135504, 47.4211116]); local u axis 0.57 deg from east
(longest footprint edge), u [-18.28, 14.95], v [-13.89, 14.48]. Heights eave 24.4m total 25.6m from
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
 {'gersId':'1795f33c-7f72-4f6b-8f6b-6cc85fb6b312','version':2,
  'outline':[[-120.3134586,47.4212432],[-120.3137942,47.4212395],[-120.3137912,47.4209843],[-120.31335,47.4209873],[-120.313358,47.4211035],[-120.3134586,47.4212432]]},
]
footprints.use(FOOTPRINTS)
REF = '100006805'; GERS = '1795f33c-7f72-4f6b-8f6b-6cc85fb6b312'; NAME = 'Burke-Hill Apartments'
ANCHOR = (-120.3135504, 47.4211116)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 0.57  # local u axis, degrees from east
FOOTPRINT = [(6.91, 14.55), (-18.36, 14.14), (-18.14, -14.07), (15.09, -13.74), (14.49, -0.89)]
R0 = (-18.28, 14.95, -13.89, 14.48)  # block 0 uv rect rooted in footprint bbox [-18.28, 14.95] x [-13.89, 14.48]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 24.4, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.27, 0.42, 0.58, 0.73, 0.88], 1.45, 5.4, 8.8, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.27, 0.42, 0.58, 0.73, 0.88], 1.45, 9.6, 13.0, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.27, 0.42, 0.58, 0.73, 0.88], 1.45, 13.8, 17.2, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.27, 0.42, 0.58, 0.73, 0.88], 1.45, 18.0, 21.4, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.12, 0.27, 0.42, 0.58, 0.73, 0.88], 1.45, 21.9, 24.0, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.16, 0.36, 0.56, 0.76, 0.9], 1.4, 9.6, 13.0, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.16, 0.36, 0.56, 0.76, 0.9], 1.4, 13.8, 17.2, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.16, 0.36, 0.56, 0.76, 0.9], 1.4, 18.0, 21.4, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.2, 0.45, 0.7, 0.88], 1.4, 13.8, 17.2, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.25, 0.55, 0.82], 1.4, 13.8, 17.2, 'rect')
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,2.3,0.4,4.2,True)  # entry sign above substitute
    s.box((R0[0]+R0[1])/2-2.8,(R0[0]+R0[1])/2+2.8,R0[2]-0.28,R0[2]+0.05,4.45,5.15,'trim')  # carved sign panel
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.box(R0[0]-0.25,R0[1]+0.25,R0[2]-0.25,R0[3]+0.25,24.4,25.05,'trim')
    s.band(s.fS(R0[0],R0[1],R0[2]),4.95,5.35)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),23.85,24.4)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),23.85,24.4)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.58, 0.4, 0.34, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=24.4, total=25.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
