#!/usr/bin/env python3
"""Storm King Ranger Station (07000730), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: 30x26 1.5 3bay logs steep shake porch dormers stone fireplace. Photo log stone chimney steep.
Footprint: Overture 2026-12-16.0 GERS 47135019-60ad-463e-a190-8c6e737ce568, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.7885574, 48.0578777]); local u axis 55.37 deg from east
(longest footprint edge), u [-5.53, 5.53], v [-5.26, 5.26]. Heights eave 3.4m total 6.6m from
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
 {'gersId':'47135019-60ad-463e-a190-8c6e737ce568','version':1,
  'outline':[[-123.7885738,48.0579454],[-123.7886579,48.0578635],[-123.7885411,48.0578099],[-123.788457,48.0578918],[-123.7885738,48.0579454]]},
]
footprints.use(FOOTPRINTS)
REF = '07000730'; GERS = '47135019-60ad-463e-a190-8c6e737ce568'; NAME = 'Storm King Ranger Station'
ANCHOR = (-123.7885574, 48.0578777)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 55.37  # local u axis, degrees from east
FOOTPRINT = [(-1.22, 7.49), (-7.47, -1.56), (1.22, -7.49), (7.47, 1.56)]
R0 = (-4.98, 4.98, -3.79, 4.63)  # block 0 uv rect rooted in footprint bbox [-5.53, 5.53] x [-5.26, 5.26]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.4, ('gable_u', 6.3))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.5, 0.82], 1.0, 1.15, 2.75, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.25, 0.55, 0.82], 0.95, 1.15, 2.75, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.4, 0.65], 0.9, 1.2, 2.7, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 0.9, 3.7, 4.9, 'rect')
    s.porch(R0[0]+0.2,R0[1]-0.2,R0[2]-2.0,R0[2]+0.1,0.5,3.15,'S',[(R0[0]+0.7,R0[2]-1.7),((R0[0]+R0[1])/2,R0[2]-1.7),(R0[1]-0.7,R0[2]-1.7)])  # roof porch logs
    s.dormer(R0[0]+2.8,(R0[2]+R0[3])/2-1.9,(0,-1),1.6,3.3,5.1,1.7,'gable')
    s.dormer(R0[1]-2.8,(R0[2]+R0[3])/2-1.9,(0,-1),1.6,3.3,5.1,1.7,'gable')
    s.chimney(R0[0]+0.55,(R0[2]+R0[3])/2,3.2,6.6,1.25)  # stone end chimney
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.5)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.52, 0.42, 0.32, 1], roof=[0.44, 0.38, 0.3, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='stone', eave=3.4, total=6.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
