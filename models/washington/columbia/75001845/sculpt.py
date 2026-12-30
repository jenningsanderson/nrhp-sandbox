#!/usr/bin/env python3
"""Columbia County Courthouse (75001845), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: 1886 2-story+basement brick/cement, abbreviated cruciform wings, 12ft stairs, portico/balcony, quoins/pilasters, pediment sunburst, 3 segmental-arch openings/elevation. Photo: white courthouse portico/stair hip cresting.
Footprint: Overture 2026-12-16.0 GERS c9a59524-9f39-4d18-8d32-cd9f4533b2cb, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9786553, 46.3211995]); local u axis 33.5 deg from east
(longest footprint edge), u [-12.53, 12.05], v [-12.41, 11.65]. Heights eave 9.2m total 11.8m from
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
 {'gersId':'c9a59524-9f39-4d18-8d32-cd9f4533b2cb','version':3,
  'outline':[[-117.9785916,46.3212914],[-117.9786344,46.3213356],[-117.9788432,46.3212394],[-117.9788053,46.3212002],[-117.9788373,46.3211854],[-117.9787498,46.321095],[-117.9787168,46.3211102],[-117.9786676,46.3210592],[-117.9784599,46.321155],[-117.9785077,46.3212044],[-117.9784829,46.3212159],[-117.9785669,46.3213027],[-117.9785916,46.3212914]]},
]
footprints.use(FOOTPRINTS)
REF = '75001845'; GERS = 'c9a59524-9f39-4d18-8d32-cd9f4533b2cb'; NAME = 'Columbia County Courthouse'
ANCHOR = (-117.9786553, 46.3211995)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 33.5  # local u axis, degrees from east
FOOTPRINT = [(4.9, 10.15), (1.61, 15.04), (-14.45, 4.41), (-11.53, 0.07), (-13.99, -1.56), (-7.27, -11.56), (-4.73, -9.87), (-0.95, -15.51), (15.02, -4.92), (11.35, 0.54), (13.25, 1.81), (6.79, 11.4)]
R0 = (-11.06, 10.58, -10.97, 10.21)  # block 0 uv rect rooted in footprint bbox [-12.53, 12.05] x [-12.41, 11.65]
R1 = (-12.53, 12.05, -4.71, 3.95)  # block 1 uv rect rooted in footprint bbox [-12.53, 12.05] x [-12.41, 11.65]
R2 = (-3.68, 3.2, -12.41, 11.65)  # block 2 uv rect rooted in footprint bbox [-12.53, 12.05] x [-12.41, 11.65]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 9.2, ('hip', 11.2, 3.2))
    s.block(*R1, 9.2, ('gable_u', 10.6))
    s.block(*R2, 9.2, ('gable_v', 10.6))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R2[0],R2[1],R2[2]), [0.32, 0.5, 0.68], 1.15, 5.2, 8.2, 'arch')
    s.wins(s.fS(R2[0],R2[1],R2[2]), [0.32, 0.68], 1.15, 1.4, 4.2, 'arch')
    s.wins(s.fN(R2[0],R2[1],R2[3]), [0.32, 0.5, 0.68], 1.15, 5.2, 8.2, 'arch')
    s.wins(s.fE(R1[1],R1[2],R1[3]), [0.35, 0.65], 1.1, 1.4, 4.2, 'arch')
    s.wins(s.fE(R1[1],R1[2],R1[3]), [0.35, 0.65], 1.1, 5.2, 8.2, 'arch')
    s.wins(s.fW(R1[0],R1[2],R1[3]), [0.35, 0.65], 1.1, 1.4, 4.2, 'arch')
    s.wins(s.fW(R1[0],R1[2],R1[3]), [0.35, 0.65], 1.1, 5.2, 8.2, 'arch')
    s.porch(R2[0]+0.4,R2[1]-0.4,R2[2]-2.2,R2[2]+0.1,1.1,5.0,'S',[(R2[0]+0.8,R2[2]-1.9),((R2[0]+R2[1])/2,R2[2]-1.9),(R2[1]-0.8,R2[2]-1.9)])  # portico/balcony
    s.door(s.fS(R2[0],R2[1],R2[2]),0.5,1.7,1.1,4.3,True)
    s.steps(s.fS(R2[0],R2[1],R2[2]-2.2),0.5,3.4,1.1,5)  # 12ft stair
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,1.1)
    s.band(s.fS(R0[0],R0[1],R0[2]),8.55,9.2)
    s.band(s.fN(R0[0],R0[1],R0[3]),8.55,9.2)
    s.box((R0[0]+R0[1])/2-2.2,(R0[0]+R0[1])/2+2.2,(R0[2]+R0[3])/2-1.6,(R0[2]+R0[3])/2+1.6,10.9,11.8,'roof')  # roof crest base
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),8.65,9.2)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),8.65,9.2)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.82, 0.78, 0.7, 1], roof=[0.34, 0.32, 0.3, 1],
                     accent=[0.18, 0.22, 0.27, 1], texture='ashlar', eave=9.2, total=11.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
