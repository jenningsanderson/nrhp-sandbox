#!/usr/bin/env python3
"""Wells House (73001865), Wenatchee, Chelan County, Washington — individual manual sculpt.
Evidence: S7: 2 rock rounded tower hip porch rock piers. Photo rock tower hip porch. Footprint merged L; core.
Footprint: Overture 2026-12-16.0 GERS 917b152d-40e3-4d0b-b190-eff1c7509eaf, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.3336087, 47.431323]); local u axis -0.02 deg from east
(longest footprint edge), u [-10.92, 12.57], v [-11.05, 9.0]. Heights eave 7.0m total 9.4m from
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
 {'gersId':'917b152d-40e3-4d0b-b190-eff1c7509eaf','version':2,
  'outline':[[-120.3335412,47.4314044],[-120.3336981,47.4314044],[-120.3336982,47.4312853],[-120.3337538,47.4312853],[-120.3337538,47.4312231],[-120.3334419,47.431223],[-120.3334418,47.4313792],[-120.3335412,47.4313792],[-120.3335412,47.4314044]]},
]
footprints.use(FOOTPRINTS)
REF = '73001865'; GERS = '917b152d-40e3-4d0b-b190-eff1c7509eaf'; NAME = 'Wells House'
ANCHOR = (-120.3336087, 47.431323)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -0.02  # local u axis, degrees from east
FOOTPRINT = [(5.09, 9.0), (-6.73, 9.0), (-6.74, -4.17), (-10.92, -4.17), (-10.92, -11.04), (12.56, -11.05), (12.57, 6.21), (5.09, 6.21)]
R0 = (-4.34, 9.28, -6.24, 5.79)  # block 0 uv rect rooted in footprint bbox [-10.92, 12.57] x [-11.05, 9.0]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 7.0, ('hip', 9.2, 2.8))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.42, 0.68, 0.88], 1.1, 0.9, 3.4, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.42, 0.68, 0.88], 1.05, 4.0, 6.2, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.05, 4.0, 6.2, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.05, 0.9, 3.4, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.05, 1.2, 3.6, 'rect')
    x,y=s.T(R0[0]-0.7,(R0[2]+R0[3])/2); s.B.g.cylinder('wall',[x,0,-y],2.25,7.6,segments=16); s.B.g.cone('roof',[x,7.6,-y],2.65,1.8,segments=16)  # rounded rock tower
    s.porch((R0[0]+R0[1])/2-2.6,R0[1]+0.2,R0[2]-2.0,R0[2]+0.1,0.6,3.7,'S',[((R0[0]+R0[1])/2-2.1,R0[2]-1.7),(R0[1]-0.3,R0[2]-1.7)])  # porch rock piers
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.3,0.6,3.3,False)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.65)
    s.chimney(R0[1]-1.8,(R0[2]+R0[3])/2,8.6,9.4,0.9)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.78, 0.7, 0.6, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.5, 0.4, 0.32, 1], texture='stone', eave=7.0, total=9.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
