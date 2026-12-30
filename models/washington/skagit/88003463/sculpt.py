#!/usr/bin/env python3
"""Backus--Marblemount Ranger Station House No. 1010 (88003463), Marblemount, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 28x34 shed porch 3bay 1.5 cedar shingle shake gable center entry porticos dormer. Photo dark cabin center door.
Footprint: Overture 2026-12-16.0 GERS ee5f21e3-2456-4629-bacf-4845bac70188, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-121.4492627, 48.5409453]); local u axis -36.37 deg from east
(longest footprint edge), u [-5.78, 5.22], v [-6.17, 4.14]. Heights eave 3.5m total 5.8m from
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
 {'gersId':'ee5f21e3-2456-4629-bacf-4845bac70188','version':1,
  'outline':[[-121.4493089,48.5409908],[-121.4493754,48.5409314],[-121.4492561,48.5408728],[-121.4491724,48.5409475],[-121.4492232,48.5409724],[-121.4492403,48.5409571],[-121.4493089,48.5409908]]},
]
footprints.use(FOOTPRINTS)
REF = '88003463'; GERS = 'ee5f21e3-2456-4629-bacf-4845bac70188'; NAME = 'Backus--Marblemount Ranger Station House No. 1010'
ANCHOR = (-121.4492627, 48.5409453)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -36.37  # local u axis, degrees from east
FOOTPRINT = [(-3.4, 5.03), (-8.31, -1.54), (0.49, -8.02), (6.66, 0.24), (2.91, 2.99), (1.65, 1.3)]
R0 = (-5.23, 4.67, -4.93, 3.32)  # block 0 uv rect rooted in footprint bbox [-5.78, 5.22] x [-6.17, 4.14]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.5, ('gable_u', 5.6))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.82], 1.25, 0.9, 2.7, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.25, 0.65], 1.0, 0.9, 2.7, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.4, 0.65], 0.9, 1.0, 2.6, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.5], 0.9, 3.8, 4.9, 'rect')
    s.porch((R0[0]+R0[1])/2-1.7,(R0[0]+R0[1])/2+1.7,R0[2]-1.8,R0[2]+0.1,0.7,3.05,'S',[((R0[0]+R0[1])/2-1.3,R0[2]-1.5),((R0[0]+R0[1])/2+1.3,R0[2]-1.5)])  # gable portico
    s.roof((R0[0]+R0[1])/2-1.7,(R0[0]+R0[1])/2+1.7,R0[2]-1.8,R0[2]+0.1,3.05,('gable_v',3.95))
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,1.1,0.7,2.8,False)
    s.steps(s.fS(R0[0],R0[1],R0[2]-1.8),0.5,2.4,0.7,4)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.7)
    s.chimney((R0[0]+R0[1])/2-2.2,(R0[2]+R0[3])/2,5.0,5.8,0.65)
    s.dormer((R0[0]+R0[1])/2,(R0[2]+R0[3])/2+1.8,(0,1),1.5,3.4,4.9,1.5,'shed')  # shed dormer N
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R0[0]+0.3,R0[1]-0.3,R0[2]-1.95,R0[2]-1.82,0.95,1.75,'trim')  # judge fix: porch rail/balustrade line
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.45, 0.38, 0.3, 1], roof=[0.4, 0.35, 0.28, 1],
                     accent=[0.85, 0.82, 0.74, 1], texture='clapboard', eave=3.5, total=5.8,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
