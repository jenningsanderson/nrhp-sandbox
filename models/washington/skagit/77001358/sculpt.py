#!/usr/bin/env python3
"""Skagit City School (77001358), Mount Vernon, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 1 L steep gables piers crawl addition shiplap belfry 30ft hipped porch ribbon. Photo gable belfry porch.
Footprint: Overture 2026-12-16.0 GERS febf5d98-764c-48f8-9749-725a23164aff, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.3677126, 48.3700238]); local u axis 0.79 deg from east
(longest footprint edge), u [-8.87, 8.45], v [-10.63, 4.35]. Heights eave 4.2m total 9.2m from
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
 {'gersId':'febf5d98-764c-48f8-9749-725a23164aff','version':2,
  'outline':[[-122.3677755,48.3700254],[-122.3678324,48.370025],[-122.3678322,48.3700185],[-122.3678305,48.3699265],[-122.3675963,48.3699287],[-122.3676003,48.3700529],[-122.3676375,48.3700523],[-122.3676378,48.3700638],[-122.367686,48.3700634],[-122.3676858,48.3700519],[-122.3677191,48.3700509],[-122.3677181,48.3700259],[-122.3677755,48.3700254]]},
]
footprints.use(FOOTPRINTS)
REF = '77001358'; GERS = 'febf5d98-764c-48f8-9749-725a23164aff'; NAME = 'Skagit City School'
ANCHOR = (-122.3677126, 48.3700238)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 0.79  # local u axis, degrees from east
FOOTPRINT = [(-4.65, 0.18), (-8.86, 0.14), (-8.84, -0.58), (-8.72, -10.75), (8.6, -10.51), (8.31, 3.22), (5.56, 3.15), (5.53, 4.43), (1.97, 4.38), (1.98, 3.11), (-0.48, 3.0), (-0.4, 0.24)]
R0 = (-2.81, 8.1, -9.88, 3.6)  # block 0 uv rect rooted in footprint bbox [-8.87, 8.45] x [-10.63, 4.35]
R1 = (-8.52, 0.66, -6.89, 3.6)  # block 1 uv rect rooted in footprint bbox [-8.87, 8.45] x [-10.63, 4.35]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.2, ('gable_v', 7.2))
    s.block(*R1, 4.0, ('gable_u', 6.6))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.3, 0.55, 0.8], 1.15, 1.5, 3.6, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.25, 0.5, 0.75], 1.15, 1.5, 3.6, 'rect')
    s.wins(s.fW(R1[0],R1[2],R1[3]), [0.35, 0.65], 1.1, 1.5, 3.5, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.35, 0.65], 1.1, 1.5, 3.5, 'rect')
    s.box((R0[0]+R0[1])/2-0.85,(R0[0]+R0[1])/2+0.85,R0[2]+0.2,R0[2]+1.9,6.9,8.35,'wall')  # belfry
    s.roof((R0[0]+R0[1])/2-1.0,(R0[0]+R0[1])/2+1.0,R0[2]+0.05,R0[2]+2.05,8.35,('pyramid',9.2))  # bell hip approx
    s.porch((R0[0]+R0[1])/2-1.9,(R0[0]+R0[1])/2+1.9,R0[2]-1.8,R0[2]+0.1,1.05,3.5,'S',[((R0[0]+R0[1])/2-1.5,R0[2]-1.5),((R0[0]+R0[1])/2+1.5,R0[2]-1.5)])  # hipped porch
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.25,1.05,3.35,False)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,1.05)  # crawl base
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.84, 0.8, 0.72, 1], roof=[0.4, 0.36, 0.3, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=4.2, total=9.2,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
