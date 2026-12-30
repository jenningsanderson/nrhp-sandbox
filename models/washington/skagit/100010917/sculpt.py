#!/usr/bin/env python3
"""Hoogdal School (100010917), Sedro Woolley, Skagit County, Washington — individual manual sculpt.
Evidence: NPS not digitized. Substitute DAHP: 1916 1-story Craftsman 1350sqft concrete weatherboard asphalt brick. Bell inferred.
Footprint: Overture 2026-12-16.0 GERS 85c7a44c-fbb3-47b6-b945-cd1199fc850f, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.258436, 48.5583092]); local u axis 86.46 deg from east
(longest footprint edge), u [-6.85, 7.26], v [-4.91, 8.5]. Heights eave 4.4m total 6.6m from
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
 {'gersId':'85c7a44c-fbb3-47b6-b945-cd1199fc850f','version':2,
  'outline':[[-122.2583813,48.5583727],[-122.2585452,48.5583794],[-122.2585569,48.5582521],[-122.2583752,48.5582447],[-122.2583698,48.5583028],[-122.2583877,48.5583035],[-122.2583813,48.5583727]]},
]
footprints.use(FOOTPRINTS)
REF = '100010917'; GERS = '85c7a44c-fbb3-47b6-b945-cd1199fc850f'; NAME = 'Hoogdal School'
ANCHOR = (-122.258436, 48.5583092)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 86.46  # local u axis, degrees from east
FOOTPRINT = [(4.03, 7.02), (-8.04, 7.76), (-8.91, -6.31), (4.48, -7.13), (4.88, -0.71), (3.56, -0.63)]
R0 = (-6.14, 6.55, -3.84, 7.43)  # block 0 uv rect rooted in footprint bbox [-6.85, 7.26] x [-4.91, 8.5]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 4.4, ('gable_u', 6.4))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.18, 0.38, 0.62, 0.82], 1.15, 1.3, 3.6, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.2, 0.45, 0.7, 0.88], 1.15, 1.3, 3.6, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.5], 1.1, 0.35, 2.9, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.35, 0.65], 1.0, 1.4, 3.5, 'rect')
    s.porch(R0[1]-3.2,R0[1]+0.5,(R0[2]+R0[3])/2-1.7,(R0[2]+R0[3])/2+1.7,0.55,3.4,'E',[(R0[1]+0.2,(R0[2]+R0[3])/2-1.4),(R0[1]+0.2,(R0[2]+R0[3])/2+1.4)])  # entry porch substitute
    s.box((R0[0]+R0[1])/2-0.75,(R0[0]+R0[1])/2+0.75,(R0[2]+R0[3])/2-0.75,(R0[2]+R0[3])/2+0.75,6.15,7.35,'wall')  # bell cupola inferred
    s.roof((R0[0]+R0[1])/2-0.85,(R0[0]+R0[1])/2+0.85,(R0[2]+R0[3])/2-0.85,(R0[2]+R0[3])/2+0.85,7.35,('pyramid',8.1))
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.55)
    s.chimney(R0[0]+2.4,(R0[2]+R0[3])/2,5.8,6.6,0.65)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),3.3,3.6)  # judge fix: eave/water-table band, bay rhythm
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.86, 0.83, 0.76, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.22, 0.26, 0.3, 1], texture='clapboard', eave=4.4, total=6.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
