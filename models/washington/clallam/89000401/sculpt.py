#!/usr/bin/env python3
"""US Quarantine Station Surgeon's Residence (89000401), Sequim, Clallam County, Washington — individual manual sculpt.
Evidence: S7: square 40 piers lattice massive hip veranda 4 sides dormers chimneys paired. Photo hip veranda dormer chimney. Merged core.
Footprint: Overture 2026-12-16.0 GERS da0b6fbe-150a-4e0f-9620-aa9fff36ee69, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.9208372, 48.0942107]); local u axis 13.4 deg from east
(longest footprint edge), u [-11.43, 16.72], v [-8.15, 9.37]. Heights eave 4.4m total 8.2m from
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
 {'gersId':'da0b6fbe-150a-4e0f-9620-aa9fff36ee69','version':2,
  'outline':[[-122.920649,48.094328],[-122.920935,48.094282],[-122.920902,48.094189],[-122.920983,48.094176],[-122.920961,48.094115],[-122.920593,48.094174],[-122.920649,48.094328]]},
]
footprints.use(FOOTPRINTS)
REF = '89000401'; GERS = 'da0b6fbe-150a-4e0f-9620-aa9fff36ee69'; NAME = "US Quarantine Station Surgeon's Residence"
ANCHOR = (-122.9208372, 48.0942107)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 13.4  # local u axis, degrees from east
FOOTPRINT = [(13.99, 12.97), (-7.27, 7.89), (-4.82, -2.4), (-10.84, -3.83), (-9.21, -10.57), (18.15, -4.05)]
R0 = (-7.49, 12.78, -5.7, 6.92)  # block 0 uv rect rooted in footprint bbox [-11.43, 16.72] x [-8.15, 9.37]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.4, ('hip', 7.8, 3.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.24, 0.5, 0.76], 1.15, 1.5, 3.8, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.24, 0.5, 0.76], 1.15, 1.5, 3.8, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.22, 0.5, 0.78], 1.1, 1.5, 3.8, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.22, 0.5, 0.78], 1.1, 1.5, 3.8, 'rect')
    s.porch(R0[0]-2.0,R0[1]+2.0,R0[2]-2.0,R0[2]+0.1,1.05,4.15,'S',[(R0[0]-1.6,R0[2]-1.7),((R0[0]+R0[1])/2,R0[2]-1.7),(R0[1]+1.6,R0[2]-1.7)])  # veranda
    s.porch(R0[1]-0.1,R0[1]+2.0,R0[2],R0[3],1.05,4.15,'E',[(R0[1]+1.7,R0[2]+0.6),(R0[1]+1.7,R0[3]-0.6)])
    s.porch(R0[0]-2.0,R0[0]+0.1,R0[2],R0[3],1.05,4.15,'W',[(R0[0]-1.7,R0[2]+0.6),(R0[0]-1.7,R0[3]-0.6)])
    s.dormer((R0[0]+R0[1])/2,(R0[2]+R0[3])/2-2.6,(0,-1),1.7,4.3,6.1,1.8,'hip')
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,1.05)
    s.chimney(R0[1]-1.2,(R0[2]+R0[3])/2,6.8,8.2,0.8)
    s.chimney(R0[0]+1.4,(R0[2]+R0[3])/2+1.5,6.8,8.2,0.8)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.84, 0.8, 0.72, 1], roof=[0.38, 0.36, 0.34, 1],
                     accent=[0.24, 0.3, 0.34, 1], texture='clapboard', eave=4.4, total=8.2,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
