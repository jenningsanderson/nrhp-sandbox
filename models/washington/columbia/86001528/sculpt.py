#!/usr/bin/env python3
"""Mill House (86001528), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: Italianate bracketed cornice central pediment hood molds double segmented 2nd. Photo hip Italianate pediment full porch paired arched side bay.
Footprint: Overture 2026-12-16.0 GERS ab6223fd-0b01-4502-b336-65b0efd9f2a4, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9833724, 46.3231495]); local u axis -56.34 deg from east
(longest footprint edge), u [-6.61, 5.9], v [-7.06, 7.82]. Heights eave 6.6m total 8.6m from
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
 {'gersId':'ab6223fd-0b01-4502-b336-65b0efd9f2a4','version':2,
  'outline':[[-117.983372,46.3232208],[-117.9834819,46.3231707],[-117.9834769,46.3231655],[-117.9834916,46.3231588],[-117.9834104,46.323074],[-117.9833813,46.3230873],[-117.9833778,46.3230836],[-117.9832764,46.3231299],[-117.9832799,46.3231335],[-117.9832487,46.3231478],[-117.9833175,46.3232198],[-117.9833548,46.3232028],[-117.983372,46.3232208]]},
]
footprints.use(FOOTPRINTS)
REF = '86001528'; GERS = 'ab6223fd-0b01-4502-b336-65b0efd9f2a4'; NAME = 'Mill House'
ANCHOR = (-117.9833724, 46.3231495)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -56.34  # local u axis, degrees from east
FOOTPRINT = [(0.03, 7.88), (-8.42, 2.34), (-8.03, 1.76), (-9.16, 1.02), (-2.92, -8.35), (-0.68, -6.88), (-0.41, -7.29), (7.38, -2.17), (7.11, -1.77), (9.51, -0.19), (4.22, 7.77), (1.36, 5.89)]
R0 = (-5.98, 5.27, -6.32, 7.08)  # block 0 uv rect rooted in footprint bbox [-6.61, 5.9] x [-7.06, 7.82]
R1 = (-1.86, 1.15, -7.06, 7.82)  # block 1 uv rect rooted in footprint bbox [-6.61, 5.9] x [-7.06, 7.82]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.6, ('hip', 8.4, 2.8))
    s.block(*R1, 6.6, ('gable_v', 8.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 1.5, 3.9, 6.1, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.1, 0.9, 3.4, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.05, 4.0, 6.1, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.65], 1.0, 1.0, 3.2, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.65], 1.0, 4.0, 6.0, 'arch')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 4.0, 6.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.porch(R0[0]+0.4,R0[1]-0.4,R0[2]-2.0,R0[2]+0.1,0.6,3.6,'S',[(R0[0]+0.9,R0[2]-1.7),((R0[0]+R0[1])/2-2.5,R0[2]-1.7),((R0[0]+R0[1])/2+2.5,R0[2]-1.7),(R0[1]-0.9,R0[2]-1.7)])  # full porch
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.25,0.6,3.2,False)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.65)
    s.band(s.fS(R0[0],R0[1],R0[2]),6.05,6.6)  # bracketed cornice
    s.chimney((R0[0]+R0[1])/2+2.5,(R0[2]+R0[3])/2,7.8,8.6,0.8)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.87, 0.84, 0.77, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.2, 0.24, 0.28, 1], texture='clapboard', eave=6.6, total=8.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
