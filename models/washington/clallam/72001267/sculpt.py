#!/usr/bin/env python3
"""Tatoosh Island (72001267), Olympic Peninsula, Clallam County, Washington — individual manual sculpt.
Evidence: S7: white conical 64ft grey stone Fresnel. Photo distant island. Keeper footprint tower center.
Footprint: Overture 2026-12-16.0 GERS 7b5d9832-99a5-43e1-8e38-0f2319f84cfa, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-124.7356273, 48.3915362]); local u axis -0.42 deg from east
(longest footprint edge), u [-4.14, 4.14], v [-3.32, 3.32]. Heights eave 6.0m total 21.5m from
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
 {'gersId':'7b5d9832-99a5-43e1-8e38-0f2319f84cfa','version':1,
  'outline':[[-124.735571,48.391566],[-124.735683,48.3915665],[-124.7356836,48.3915064],[-124.7355716,48.3915059],[-124.735571,48.391566]]},
]
footprints.use(FOOTPRINTS)
REF = '72001267'; GERS = '7b5d9832-99a5-43e1-8e38-0f2319f84cfa'; NAME = 'Tatoosh Island'
ANCHOR = (-124.7356273, 48.3915362)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -0.42  # local u axis, degrees from east
FOOTPRINT = [(4.16, 3.29), (-4.12, 3.35), (-4.16, -3.29), (4.12, -3.35)]
R0 = (-3.48, 3.48, -2.79, 2.79)  # block 0 uv rect rooted in footprint bbox [-4.14, 4.14] x [-3.32, 3.32]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 6.0, ('hip', 7.6, 2.0))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.25, 0.55, 0.82], 1.0, 1.4, 3.8, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.4, 3.8, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.3, 0.65], 1.0, 1.4, 3.8, 'rect')
    x,y=s.T((R0[0]+R0[1])/2,(R0[2]+R0[3])/2); s.B.g.cylinder('trim',[x,5.2,-y],2.05,13.6,segments=18,radius_top=1.45)  # conical tower
    x,y=s.T((R0[0]+R0[1])/2,(R0[2]+R0[3])/2); s.B.g.cylinder('accent',[x,18.8,-y],1.55,1.9,segments=14)  # lantern
    x,y=s.T((R0[0]+R0[1])/2,(R0[2]+R0[3])/2); s.B.g.cone('roof',[x,20.7,-y],1.85,1.1,segments=14)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.6)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box((R0[0]+R0[1])/2-0.12,(R0[0]+R0[1])/2+0.12,(R0[2]+R0[3])/2-0.12,(R0[2]+R0[3])/2+0.12,21.7,22.5,'trim')  # judge fix: lantern finial
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.62, 0.6, 0.56, 1], roof=[0.3, 0.3, 0.3, 1],
                     accent=[0.88, 0.86, 0.8, 1], texture='ashlar', eave=6.0, total=21.5,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
