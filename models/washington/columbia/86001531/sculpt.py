#!/usr/bin/env python3
"""Pietrzycki, Dr. Marcel, House (86001531), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: clipped gable modillions quoins hood molds wall dormer front bay balustrade partial porch. Photo steep clipped gable bay porch. Footprint 314m2 merged; core sub-rect.
Footprint: Overture 2026-12-16.0 GERS 198fdd5e-af59-43c4-8074-eb70d11acecd, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9765779, 46.3207354]); local u axis -57.29 deg from east
(longest footprint edge), u [-12.25, 12.61], v [-10.8, 12.89]. Heights eave 6.0m total 9.2m from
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
 {'gersId':'198fdd5e-af59-43c4-8074-eb70d11acecd','version':3,
  'outline':[[-117.9766137,46.3207923],[-117.9766519,46.3208337],[-117.9767244,46.3208018],[-117.976648,46.3207191],[-117.9767061,46.3206936],[-117.9766718,46.3206564],[-117.9766289,46.3206753],[-117.9765649,46.3206061],[-117.9765105,46.32063],[-117.9765376,46.3206595],[-117.9764864,46.320682],[-117.9765226,46.3207212],[-117.9765444,46.3207116],[-117.9765699,46.3207393],[-117.9765317,46.3207561],[-117.9765236,46.3207473],[-117.9764283,46.3207893],[-117.976501,46.3208681],[-117.9766047,46.3208224],[-117.9765875,46.3208038],[-117.9766137,46.3207923]]},
]
footprints.use(FOOTPRINTS)
REF = '86001531'; GERS = '198fdd5e-af59-43c4-8074-eb70d11acecd'; NAME = 'Pietrzycki, Dr. Marcel, House'
ANCHOR = (-117.9765779, 46.3207354)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -57.29  # local u axis, degrees from east
FOOTPRINT = [(-2.75, 6.28), (-5.69, 10.86), (-11.26, 7.33), (-5.39, -1.81), (-9.86, -4.63), (-7.22, -8.74), (-3.92, -6.65), (1.0, -14.3), (5.18, -11.66), (3.1, -8.39), (7.03, -5.91), (4.25, -1.57), (2.58, -2.64), (0.61, 0.43), (3.55, 2.28), (4.17, 1.31), (11.5, 5.95), (5.91, 14.66), (-2.06, 9.61), (-0.74, 7.56)]
R0 = (-6.78, 7.14, -5.59, 9.34)  # block 0 uv rect rooted in footprint bbox [-12.25, 12.61] x [-10.8, 12.89]
R1 = (-2.8, 3.16, -9.62, 1.04)  # block 1 uv rect rooted in footprint bbox [-12.25, 12.61] x [-10.8, 12.89]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.0, ('hip', 8.8, 2.4))
    s.block(*R1, 6.0, ('gable_v', 8.6))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 1.15, 3.9, 6.2, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.2, 0.8], 1.05, 0.9, 3.3, 'arch')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.2, 0.8], 1.0, 3.9, 5.9, 'arch')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.0, 3.2, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 3.9, 5.9, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.2, 3.4, 'rect')
    s.box(R0[0]-1.15,R0[0]+0.1,(R0[2]+R0[3])/2-1.8,(R0[2]+R0[3])/2+1.8,0,3.7,'wall')  # front bay
    s.wins(s.fW(R0[0]-1.15,(R0[2]+R0[3])/2-1.8,(R0[2]+R0[3])/2+1.8),[0.25,0.5,0.75],0.8,0.9,3.3,'arch')
    s.porch((R0[0]+R0[1])/2-2.4,R0[1]+0.2,R0[2]-1.9,R0[2]+0.1,0.55,3.5,'S',[((R0[0]+R0[1])/2-1.9,R0[2]-1.6),(R0[1]-0.3,R0[2]-1.6)])  # partial porch
    s.dormer((R0[0]+R0[1])/2,(R0[2]+R0[3])/2-2.0,(0,-1),1.5,5.8,7.6,1.5,'gable')  # wall dormer
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    s.chimney((R0[0]+R0[1])/2+2,(R0[2]+R0[3])/2,8.4,9.2,0.8)
    s.band(s.fS(R0[0],R0[1],R0[2]),5.55,6.0)  # modillions
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.72, 0.62, 0.52, 1], roof=[0.34, 0.32, 0.3, 1],
                     accent=[0.88, 0.84, 0.76, 1], texture='clapboard', eave=6.0, total=9.2,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
