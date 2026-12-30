#!/usr/bin/env python3
"""Backus--Marblemount Ranger Station House No. 1009 (88003462), Marblemount, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 19x40 3bay 1.5 shingle board-batten gables shake gable porticos. Photo steep cabin portico.
Footprint: Overture 2026-12-16.0 GERS 11046ae5-1b88-42ea-a49f-60e03a447954, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-121.4499613, 48.5401109]); local u axis -7.1 deg from east
(longest footprint edge), u [-7.97, 7.97], v [-3.07, 3.07]. Heights eave 3.6m total 6.0m from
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
 {'gersId':'11046ae5-1b88-42ea-a49f-60e03a447954','version':1,
  'outline':[[-121.4498489,48.5401295],[-121.4500634,48.5401473],[-121.4500738,48.5400922],[-121.4498593,48.5400745],[-121.4498489,48.5401295]]},
]
footprints.use(FOOTPRINTS)
REF = '88003462'; GERS = '11046ae5-1b88-42ea-a49f-60e03a447954'; NAME = 'Backus--Marblemount Ranger Station House No. 1009'
ANCHOR = (-121.4499613, 48.5401109)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -7.1  # local u axis, degrees from east
FOOTPRINT = [(8.29, 2.06), (-7.52, 4.03), (-8.29, -2.06), (7.52, -4.02)]
R0 = (-7.97, 7.97, -2.58, 2.58)  # block 0 uv rect rooted in footprint bbox [-7.97, 7.97] x [-3.07, 3.07]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.6, ('gable_u', 5.8))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.2, 0.45, 0.8], 0.95, 1.0, 2.7, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.25, 0.6, 0.85], 0.95, 1.0, 2.7, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.5], 0.9, 3.9, 5.0, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.4, 0.65], 0.9, 1.0, 2.6, 'rect')
    s.porch(R0[1]-3.4,R0[1]+0.4,R0[2]-1.7,R0[2]+0.1,0.65,3.0,'S',[(R0[1]-3.0,R0[2]-1.4),(R0[1]+0.0,R0[2]-1.4)])  # gable portico
    s.roof(R0[1]-3.4,R0[1]+0.4,R0[2]-1.7,R0[2]+0.1,3.0,('gable_v',3.9))
    s.door(s.fS(R0[0],R0[1],R0[2]),0.68,1.05,0.65,2.75,False)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.65)
    s.chimney((R0[0]+R0[1])/2+2,(R0[2]+R0[3])/2,5.2,6.0,0.65)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),3.2,3.5)  # judge fix: eave/water-table band, bay rhythm
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.82, 0.78, 0.68, 1], roof=[0.42, 0.36, 0.28, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=3.6, total=6.0,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
