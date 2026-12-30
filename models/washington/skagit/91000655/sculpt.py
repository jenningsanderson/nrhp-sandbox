#!/usr/bin/env python3
"""US Post Office--Sedro Woolley Main (91000655), Sedro Woolley, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 1 red brick raised basement Starved Classicism center entry 2 bays granite steps triple sash frieze coping. Photo low brick flat entry. Rear loading sub-rect.
Footprint: Overture 2026-12-16.0 GERS ade9a455-b4d1-43c0-823b-f822ff8e9b6f, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.2396154, 48.5042685]); local u axis -0.27 deg from east
(longest footprint edge), u [-8.51, 10.65], v [-11.6, 15.81]. Heights eave 5.6m total 6.3m from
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
 {'gersId':'ade9a455-b4d1-43c0-823b-f822ff8e9b6f','version':2,
  'outline':[[-122.2397071,48.5041639],[-122.2395531,48.5041643],[-122.2395535,48.5042491],[-122.2394712,48.5042493],[-122.239472,48.5044111],[-122.2397298,48.5044119],[-122.239729,48.5042493],[-122.2397075,48.5042494],[-122.2397071,48.5041639]]},
]
footprints.use(FOOTPRINTS)
REF = '91000655'; GERS = 'ade9a455-b4d1-43c0-823b-f822ff8e9b6f'; NAME = 'US Post Office--Sedro Woolley Main'
ANCHOR = (-122.2396154, 48.5042685)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -0.27  # local u axis, degrees from east
FOOTPRINT = [(-6.76, -11.57), (4.6, -11.52), (4.57, -2.15), (10.64, -2.13), (10.58, 15.76), (-8.44, 15.85), (-8.38, -2.13), (-6.79, -2.12)]
R0 = (-7.55, 9.69, -3.38, 15.26)  # block 0 uv rect rooted in footprint bbox [-8.51, 10.65] x [-11.6, 15.81]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.6, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.32, 0.68, 0.86], 1.6, 2.0, 5.0, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.62], 1.4, 2.0, 5.0, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.3, 0.62], 1.4, 2.0, 5.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.25, 0.55, 0.82], 1.3, 2.2, 4.8, 'rect')
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.9,1.15,4.5,True)  # centered entry
    s.steps(s.fS(R0[0],R0[1],R0[2]),0.5,3.6,1.15,4)  # granite steps
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,1.15)
    s.box(R0[0]-0.2,R0[1]+0.2,R0[2]-0.2,R0[3]+0.2,5.6,6.15,'trim')  # coping frieze
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),5.05,5.6)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),5.05,5.6)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.56, 0.36, 0.3, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=5.6, total=6.3,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
