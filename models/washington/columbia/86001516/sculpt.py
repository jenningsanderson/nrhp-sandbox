#!/usr/bin/env python3
"""Bishop, A. H., House (86001516), Dayton, Columbia County, Washington — individual manual sculpt.
Evidence: S7: gables full returns, decorative shingle gable, shed dormer, shingled round turret, cutaway corner, partial porch spindle frieze/turned supports, 1/1 sash. Photo: turret cone left, steep gable, porch.
Footprint: Overture 2026-12-16.0 GERS a8df9cb3-344c-47bf-8f0d-aefdf67449d9, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-117.9765388, 46.3257661]); local u axis 20.24 deg from east
(longest footprint edge), u [-6.59, 4.08], v [-6.96, 3.82]. Heights eave 5.2m total 8.6m from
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
 {'gersId':'a8df9cb3-344c-47bf-8f0d-aefdf67449d9','version':2,
  'outline':[[-117.9765425,46.3257818],[-117.9766271,46.3257601],[-117.9765875,46.3256865],[-117.9764577,46.3257198],[-117.9764886,46.3257773],[-117.9765068,46.3258111],[-117.9765521,46.3257995],[-117.9765485,46.3257929],[-117.9765425,46.3257818]]},
]
footprints.use(FOOTPRINTS)
REF = '86001516'; GERS = 'a8df9cb3-344c-47bf-8f0d-aefdf67449d9'; NAME = 'Bishop, A. H., House'
ANCHOR = (-117.9765388, 46.3257661)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 20.24  # local u axis, degrees from east
FOOTPRINT = [(-0.28, 1.73), (-6.78, -0.67), (-3.74, -8.8), (6.24, -5.12), (3.86, 1.24), (2.46, 4.97), (-1.02, 3.69), (-0.74, 2.96)]
R0 = (-5.74, 4.08, -5.67, 3.82)  # block 0 uv rect rooted in footprint bbox [-6.59, 4.08] x [-6.96, 3.82]
R1 = (-5.74, -0.72, -6.96, -2.11)  # block 1 uv rect rooted in footprint bbox [-6.59, 4.08] x [-6.96, 3.82]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.2, ('gable_u', 8.2))
    s.block(*R1, 3.2, ('hip', 4.0, 1.2))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.25, 0.55, 0.85], 0.95, 3.4, 5.0, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.7], 1.1, 0.3, 2.6, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.65], 0.95, 1.0, 2.7, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.65], 0.95, 3.4, 5.0, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.6, 0.85], 0.95, 1.0, 2.7, 'rect')
    x,y=s.T(R0[0]+0.6,R0[2]+0.8); s.B.g.cylinder('wall',[x,0,-y],1.85,6.4,segments=16); s.B.g.cone('roof',[x,6.4,-y],2.15,2.2,segments=16)  # shingled round turret conical cap
    s.porch(R0[0]+1.2,R0[0]+6.2,R0[2]-1.9,R0[2]+0.1,0.45,3.1,'S',[(R0[0]+1.5,R0[2]-1.6),(R0[0]+3.8,R0[2]-1.6),(R0[0]+6.0,R0[2]-1.6)])  # partial front porch spindle frieze
    s.dormer((R0[0]+R0[1])/2+1.5,(R0[2]+R0[3])/2-1.6,(0,-1),1.6,5.0,6.8,1.6,'shed')  # shed dormer
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.5)
    s.chimney(R0[1]-2.0,(R0[2]+R0[3])/2,7.2,8.6,0.7)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.88, 0.85, 0.78, 1], roof=[0.32, 0.3, 0.28, 1],
                     accent=[0.18, 0.22, 0.26, 1], texture='clapboard', eave=5.2, total=8.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
