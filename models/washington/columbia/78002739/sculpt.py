#!/usr/bin/env python3
"""Bank of Starbuck (78002739), Starbuck, Columbia County, Washington — individual manual sculpt.
Evidence: S7: 1-story red brick rectangular, flat roof parapet, cast-stone entablature/cornice, corner pilasters, arched Main St entry + broad semicircular arched window, grey cast-stone trim. Photo p1: corner bank, big arch window, arched door, arched side windows.
Footprint: Overture 2026-12-16.0 GERS 53723b24-3983-4b26-a91b-8ea8a2cbd251, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-118.127438, 46.5194564]); local u axis 1.49 deg from east
(longest footprint edge), u [-5.76, 5.76], v [-3.84, 3.83]. Heights eave 4.6m total 5.4m from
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
 {'gersId':'53723b24-3983-4b26-a91b-8ea8a2cbd251','version':2,
  'outline':[[-118.1275146,46.5194897],[-118.127512,46.5194204],[-118.1273615,46.519423],[-118.1273641,46.5194924],[-118.1275146,46.5194897]]},
]
footprints.use(FOOTPRINTS)
REF = '78002739'; GERS = '53723b24-3983-4b26-a91b-8ea8a2cbd251'; NAME = 'Bank of Starbuck'
ANCHOR = (-118.127438, 46.5194564)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 1.49  # local u axis, degrees from east
FOOTPRINT = [(-5.86, 3.68), (-5.66, -3.98), (5.86, -3.69), (5.66, 3.98)]
R0 = (-5.76, 5.76, -3.84, 3.83)  # block 0 uv rect rooted in footprint bbox [-5.76, 5.76] x [-3.84, 3.83]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.6, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.28], 3.4, 0.7, 3.6, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.68], 1.4, 0.2, 3.4, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.65], 1.1, 1.0, 3.4, 'arch')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.1, 1.0, 3.4, 'arch')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 1.2, 0.2, 3.2, 'arch')
    s.box(R0[0]-0.15,R0[1]+0.15,R0[2]-0.15,R0[3]+0.15,4.6,5.05,'trim')  # parapet/entablature cap
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    s.band(s.fS(R0[0],R0[1],R0[2]),3.85,4.25)
    s.band(s.fE(R0[1],R0[2],R0[3]),3.85,4.25)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),4.05,4.6)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),4.05,4.6)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.55, 0.32, 0.24, 1], roof=[0.35, 0.33, 0.3, 1],
                     accent=[0.16, 0.2, 0.24, 1], texture='brick', eave=4.6, total=5.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
