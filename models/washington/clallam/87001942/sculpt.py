#!/usr/bin/env python3
"""St. Andrew's Episcopal Church (87001942), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: Gothic wood steep gable pointed stained buttresses shingle L chapel choir narthex paired. Photo dark shingle pointed gable wing. Arch approx pointed.
Footprint: Overture 2026-12-16.0 GERS 27e72adc-ee37-459c-8fc3-f5630ad05086, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.4296932, 48.1158356]); local u axis 58.63 deg from east
(longest footprint edge), u [-9.21, 8.07], v [-11.17, 8.19]. Heights eave 4.6m total 9.2m from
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
 {'gersId':'27e72adc-ee37-459c-8fc3-f5630ad05086','version':2,
  'outline':[[-123.4298517,48.115803],[-123.4297803,48.1157742],[-123.4296284,48.1157129],[-123.4295084,48.1158453],[-123.4296603,48.1159066],[-123.4296761,48.1158892],[-123.4297475,48.1159181],[-123.4298517,48.115803]]},
]
footprints.use(FOOTPRINTS)
REF = '87001942'; GERS = '27e72adc-ee37-459c-8fc3-f5630ad05086'; NAME = "St. Andrew's Episcopal Church"
ANCHOR = (-123.4296932, 48.1158356)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 58.63  # local u axis, degrees from east
FOOTPRINT = [(-11.78, -3.61), (-6.47, -6.79), (4.82, -13.56), (13.74, 1.07), (2.45, 7.85), (1.27, 5.92), (-4.03, 9.12)]
R0 = (-8.17, 7.03, -5.36, 3.93)  # block 0 uv rect rooted in footprint bbox [-9.21, 8.07] x [-11.17, 8.19]
R1 = (0.29, 6.34, -10.4, -0.52)  # block 1 uv rect rooted in footprint bbox [-9.21, 8.07] x [-11.17, 8.19]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.6, ('gable_u', 8.8))
    s.block(*R1, 3.9, ('gable_v', 6.6))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.46, 0.62, 0.8], 1.05, 1.3, 4.3, 'arch')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.16, 0.36, 0.56, 0.76, 0.9], 1.05, 1.3, 4.3, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.5], 1.7, 1.2, 5.2, 'arch')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.32, 0.68], 0.95, 1.4, 4.0, 'arch')
    s.porch(R1[0]+0.3,R1[1]-0.3,R1[2]-1.8,R1[2]+0.1,0.65,3.5,'S',[(R1[0]+0.7,R1[2]-1.5),(R1[1]-0.7,R1[2]-1.5)])  # narthex porch
    s.door(s.fS(R1[0],R1[1],R1[2]),0.5,1.35,0.65,3.3,True)
    s.steps(s.fS(R1[0],R1[1],R1[2]-1.8),0.5,2.4,0.65,5)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.5)
    s.box((R0[0]+R0[1])/2-0.09,(R0[0]+R0[1])/2+0.09,(R0[2]+R0[3])/2-0.09,(R0[2]+R0[3])/2+0.09,8.8,9.2,'trim')  # cross
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),3.3,3.6)  # judge fix: eave/water-table band, bay rhythm
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.42, 0.34, 0.28, 1], roof=[0.34, 0.32, 0.3, 1],
                     accent=[0.86, 0.82, 0.74, 1], texture='clapboard', eave=4.6, total=9.2,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
