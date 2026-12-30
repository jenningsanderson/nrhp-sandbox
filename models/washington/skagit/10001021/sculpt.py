#!/usr/bin/env python3
"""President Hotel (10001021), Mount Vernon, Skagit County, Washington — individual manual sculpt.
Evidence: S7 text-only: 5+basement 93x76 U above lightwell brick cream flat penthouses quoins cornice. Footprint fits dims.
Footprint: Overture 2026-12-16.0 GERS e0f7e5a2-d950-495f-a950-382965702e0c, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.3379558, 48.4185888]); local u axis -18.3 deg from east
(longest footprint edge), u [-13.85, 13.85], v [-11.79, 11.79]. Heights eave 16.4m total 17.6m from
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
 {'gersId':'e0f7e5a2-d950-495f-a950-382965702e0c','version':1,
  'outline':[[-122.3377277,48.4186508],[-122.3380823,48.4187292],[-122.3381839,48.4185269],[-122.3378294,48.4184485],[-122.3377277,48.4186508]]},
]
footprints.use(FOOTPRINTS)
REF = '10001021'; GERS = 'e0f7e5a2-d950-495f-a950-382965702e0c'; NAME = 'President Hotel'
ANCHOR = (-122.3379558, 48.4185888)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -18.3  # local u axis, degrees from east
FOOTPRINT = [(16.85, 6.85), (-9.34, 15.51), (-16.85, -6.85), (9.34, -15.51)]
R0 = (-13.85, 13.85, -11.79, 11.79)  # block 0 uv rect rooted in footprint bbox [-13.85, 13.85] x [-11.79, 11.79]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 16.4, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.35, 1.2, 4.0, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.3, 5.0, 7.6, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.3, 8.2, 10.8, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.3, 11.4, 14.0, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.78, 0.9], 1.3, 14.6, 16.0, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.16, 0.36, 0.56, 0.76, 0.9], 1.3, 5.0, 7.6, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.16, 0.36, 0.56, 0.76, 0.9], 1.3, 8.2, 10.8, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.16, 0.36, 0.56, 0.76, 0.9], 1.3, 11.4, 14.0, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.16, 0.36, 0.56, 0.76, 0.9], 1.3, 14.6, 16.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.2, 0.45, 0.7, 0.88], 1.3, 8.2, 10.8, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.25, 0.55, 0.82], 1.3, 8.2, 10.8, 'rect')
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,2.4,0.3,3.9,True)
    s.box((R0[0]+R0[1])/2-4.5,(R0[0]+R0[1])/2+1.5,(R0[2]+R0[3])/2-2.5,(R0[2]+R0[3])/2+2.5,16.4,17.6,'wall')  # penthouse
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.box(R0[0]-0.22,R0[1]+0.22,R0[2]-0.22,R0[3]+0.22,15.9,16.55,'trim')
    s.band(s.fS(R0[0],R0[1],R0[2]),4.35,4.75)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),15.85,16.4)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),15.85,16.4)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.82, 0.74, 0.62, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='brick', eave=16.4, total=17.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
