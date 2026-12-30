#!/usr/bin/env python3
"""Burbank Homestead Waterwheel (73002277), Cashmere, Chelan County, Washington — individual manual sculpt.
Evidence: S7: wood wheel 26ft diameter moved museum grounds. Photo wheel flume. Footprint museum complex; wheel center. Structure.
Footprint: Overture 2026-12-16.0 GERS d0e0c808-65d5-462b-8b8d-49c48f91379f, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-120.4566164, 47.5203198]); local u axis 75.16 deg from east
(longest footprint edge), u [-30.45, 11.51], v [-8.77, 16.46]. Heights eave 8.5m total 8.5m from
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
 {'gersId':'d0e0c808-65d5-462b-8b8d-49c48f91379f','version':2,
  'outline':[[-120.4565095,47.5202847],[-120.4565574,47.520301],[-120.4565109,47.5203657],[-120.4565082,47.5203757],[-120.4565085,47.5203818],[-120.4565109,47.520389],[-120.4565182,47.5203999],[-120.4565296,47.5204096],[-120.4565373,47.5204133],[-120.4565511,47.5204155],[-120.4567771,47.5204282],[-120.45682,47.5203788],[-120.4567737,47.5203627],[-120.4568262,47.5202926],[-120.4566941,47.5202474],[-120.4567663,47.5200619],[-120.4566321,47.520038],[-120.4565647,47.520211],[-120.4565095,47.5202847]]},
]
footprints.use(FOOTPRINTS)
REF = '73002277'; GERS = 'd0e0c808-65d5-462b-8b8d-49c48f91379f'; NAME = 'Burbank Homestead Waterwheel'
ANCHOR = (-120.4566164, 47.5203198)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 75.16  # local u axis, degrees from east
FOOTPRINT = [(8.04, -3.88), (4.44, -2.08), (7.93, 5.07), (8.14, 6.18), (8.11, 6.85), (7.93, 7.65), (7.38, 8.85), (6.53, 9.92), (5.95, 10.33), (4.91, 10.58), (-12.08, 11.98), (-15.3, 6.52), (-11.82, 4.74), (-15.77, -3.01), (-5.84, -8.01), (-11.27, -28.51), (-1.18, -31.15), (3.89, -12.03)]
R0 = (-14.51, -4.43, 1.83, 5.86)  # block 0 uv rect rooted in footprint bbox [-30.45, 11.51] x [-8.77, 16.46]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 1.2, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    x,y=s.T((R0[0]+R0[1])/2,(R0[2]+R0[3])/2); s.B.g.cylinder('wall',[x,0.8,-y],4.05,0.85,segments=28)  # wheel disc
    s.box((R0[0]+R0[1])/2-4.3,(R0[0]+R0[1])/2+4.3,(R0[2]+R0[3])/2-0.25,(R0[2]+R0[3])/2+0.25,4.65,5.15,'trim')  # spoke
    s.box((R0[0]+R0[1])/2-0.25,(R0[0]+R0[1])/2+0.25,(R0[2]+R0[3])/2-0.45,(R0[2]+R0[3])/2+0.45,0.9,8.9,'trim')  # vertical spoke
    s.box(R0[0]-1.0,R0[1]+1.0,(R0[2]+R0[3])/2-1.4,(R0[2]+R0[3])/2+1.4,0,1.2,'wall')  # flume supports
    # --- materials + refinement (stage 3 candidate judged) ---
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box((R0[0]+R0[1])/2-4.3,(R0[0]+R0[1])/2+4.3,(R0[2]+R0[3])/2-0.3,(R0[2]+R0[3])/2+0.3,8.55,9.0,'trim')  # judge fix: rim chord, wheel buckets read at top
    s.box(R0[0]-1.2,R0[0]-0.7,(R0[2]+R0[3])/2-0.3,(R0[2]+R0[3])/2+0.3,3.2,5.6,'wall')  # bucket side
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.52, 0.42, 0.32, 1], roof=[0.4, 0.35, 0.28, 1],
                     accent=[0.3, 0.34, 0.38, 1], texture='clapboard', eave=8.5, total=8.5,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
