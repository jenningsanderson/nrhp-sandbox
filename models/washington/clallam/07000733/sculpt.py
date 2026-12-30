#!/usr/bin/env python3
"""Michael's Cabin (07000733), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: log saddle shake gable shed porch peeled logs rear porch centered door. Photo log steep shake porch.
Footprint: Overture 2026-12-16.0 GERS c1f4bd6f-fcc5-41e4-95f1-35b3dd9981d4, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.5542518, 47.9531427]); local u axis -15.08 deg from east
(longest footprint edge), u [-4.34, 4.34], v [-3.37, 3.37]. Heights eave 3.0m total 5.3m from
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
 {'gersId':'c1f4bd6f-fcc5-41e4-95f1-35b3dd9981d4','version':1,
  'outline':[[-123.5541839,47.9531619],[-123.5542959,47.9531823],[-123.5543198,47.9531236],[-123.5542078,47.9531032],[-123.5541839,47.9531619]]},
]
footprints.use(FOOTPRINTS)
REF = '07000733'; GERS = 'c1f4bd6f-fcc5-41e4-95f1-35b3dd9981d4'; NAME = "Michael's Cabin"
ANCHOR = (-123.5542518, 47.9531427)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -15.08  # local u axis, degrees from east
FOOTPRINT = [(5.07, 2.12), (-3.28, 4.37), (-5.07, -2.12), (3.28, -4.37)]
R0 = (-3.82, 3.82, -1.89, 2.97)  # block 0 uv rect rooted in footprint bbox [-4.34, 4.34] x [-3.37, 3.37]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.0, ('gable_u', 5.1))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.22, 0.78], 0.85, 1.2, 2.5, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.5], 0.8, 1.2, 2.45, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 0.8, 1.2, 2.45, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.35, 0.68], 0.8, 1.2, 2.45, 'rect')
    s.porch(R0[0]+0.15,R0[1]-0.15,R0[2]-1.9,R0[2]+0.1,0.45,2.95,'S',[(R0[0]+0.6,R0[2]-1.6),((R0[0]+R0[1])/2,R0[2]-1.6),(R0[1]-0.6,R0[2]-1.6)])  # shed porch logs
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,0.95,0.45,2.55,False)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.45)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.5, 0.4, 0.3, 1], roof=[0.44, 0.38, 0.3, 1],
                     accent=[0.2, 0.24, 0.28, 1], texture='stone', eave=3.0, total=5.3,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
