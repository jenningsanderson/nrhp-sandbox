#!/usr/bin/env python3
"""Semar Block (87001967), Anacortes, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 2 brick 50x70 flat parapet chimney pots ornamental entry sash stick doors belt rounded bay. Photo brick bay doors. Overture h rejected.
Footprint: Overture 2026-12-16.0 GERS 90097079-d2ca-4833-9e14-800a1f1c8af8, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.6103519, 48.5185189]); local u axis 89.6 deg from east
(longest footprint edge), u [-11.47, 5.81], v [-4.16, 4.0]. Heights eave 7.4m total 8.4m from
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
 {'gersId':'90097079-d2ca-4833-9e14-800a1f1c8af8','version':2,
  'outline':[[-122.6104073,48.5184155],[-122.6102967,48.5184149],[-122.6102954,48.5185326],[-122.6103158,48.5185327],[-122.6103154,48.5185713],[-122.6103894,48.5185716],[-122.6103896,48.5185564],[-122.6104057,48.5185565],[-122.6104073,48.5184155]]},
]
footprints.use(FOOTPRINTS)
REF = '87001967'; GERS = '90097079-d2ca-4833-9e14-800a1f1c8af8'; NAME = 'Semar Block'
ANCHOR = (-122.6103519, 48.5185189)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 89.6  # local u axis, degrees from east
FOOTPRINT = [(-4.08, -11.43), (4.07, -11.5), (4.17, 1.51), (2.66, 1.52), (2.69, 5.79), (-2.76, 5.82), (-2.78, 4.14), (-3.97, 4.15)]
R0 = (-8.36, 5.81, -4.0, 3.84)  # block 0 uv rect rooted in footprint bbox [-11.47, 5.81] x [-4.16, 4.0]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 7.4, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 1.7, 3.9, 6.7, 'arch')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.18, 0.82], 1.9, 0.7, 3.6, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.2, 0.45, 0.7, 0.9], 1.15, 4.1, 6.6, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.25, 0.75], 1.15, 0.8, 3.4, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.1, 4.1, 6.5, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.1, 1.0, 3.4, 'rect')
    x,y=s.T(R0[0]-0.55,(R0[2]+R0[3])/2); s.B.g.cylinder('wall',[x,3.75,-y],1.55,3.55,segments=14)  # rounded bay
    s.door(s.fW(R0[0],R0[2],R0[3]),0.5,1.7,0.25,3.5,True)
    s.box(R0[0]-0.2,R0[1]+0.2,R0[2]-0.2,R0[3]+0.2,7.4,8.05,'trim')  # parapet
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.5)
    s.band(s.fW(R0[0],R0[2],R0[3]),3.65,3.95)
    s.band(s.fS(R0[0],R0[1],R0[2]),3.65,3.95)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),6.85,7.4)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),6.85,7.4)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.56, 0.38, 0.32, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=7.4, total=8.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
