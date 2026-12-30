#!/usr/bin/env python3
"""Paris, Joseph, House (87001939), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: Craftsman airplane upper room ribbon 50x30 intersecting low gables cross porch tiered. Photo bungalow upper chimney.
Footprint: Overture 2026-12-16.0 GERS 7735a84c-5481-4e21-9cae-88463958466c, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.4363151, 48.115637]); local u axis 58.46 deg from east
(longest footprint edge), u [-7.34, 10.56], v [-7.67, 4.91]. Heights eave 3.7m total 7.6m from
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
 {'gersId':'7735a84c-5481-4e21-9cae-88463958466c','version':2,
  'outline':[[-123.4361528,48.1156821],[-123.4362707,48.1157301],[-123.4363345,48.1156602],[-123.4363614,48.1156712],[-123.4364042,48.1156243],[-123.4363498,48.1156022],[-123.4363689,48.1155812],[-123.4362785,48.1155444],[-123.4361528,48.1156821]]},
]
footprints.use(FOOTPRINTS)
REF = '87001939'; GERS = '7735a84c-5481-4e21-9cae-88463958466c'; NAME = 'Paris, Joseph, House'
ANCHOR = (-123.4363151, 48.115637)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 58.46  # local u axis, degrees from east
FOOTPRINT = [(12.06, 4.99), (3.3, 10.3), (-1.44, 2.57), (-3.44, 3.78), (-6.62, -1.4), (-2.58, -3.84), (-4.0, -6.16), (2.72, -10.23)]
R0 = (-6.62, 9.84, -6.92, 2.65)  # block 0 uv rect rooted in footprint bbox [-7.34, 10.56] x [-7.67, 4.91]
R1 = (-1.97, 5.55, -3.9, 4.66)  # block 1 uv rect rooted in footprint bbox [-7.34, 10.56] x [-7.67, 4.91]
R2 = (-0.9, 4.47, -3.39, 2.14)  # block 2 uv rect rooted in footprint bbox [-7.34, 10.56] x [-7.67, 4.91]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.7, ('gable_u', 5.9))
    s.block(*R1, 3.7, ('gable_v', 5.6))
    s.block(*R2, 5.7, ('gable_u', 7.4))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.38, 0.72, 0.9], 1.25, 0.95, 2.9, 'rect')
    s.wins(s.fS(R2[0],R2[1],R2[2]), [0.22, 0.5, 0.78], 0.95, 6.0, 7.0, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.62], 1.1, 0.95, 2.9, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.1, 0.95, 2.9, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.1, 1.1, 3.0, 'rect')
    s.porch((R0[0]+R0[1])/2-2.3,(R0[0]+R0[1])/2+2.3,R0[2]-1.9,R0[2]+0.1,0.55,3.35,'S',[((R0[0]+R0[1])/2-1.9,R0[2]-1.6),((R0[0]+R0[1])/2+1.9,R0[2]-1.6)])  # entry porch
    s.chimney(R0[1]-2.6,(R0[2]+R0[3])/2+1.2,4.8,7.6,1.05)  # brick chimney
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.84, 0.8, 0.72, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.52, 0.38, 0.3, 1], texture='clapboard', eave=3.7, total=7.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
