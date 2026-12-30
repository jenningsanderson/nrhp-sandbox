#!/usr/bin/env python3
"""W. T. PRESTON (snagboat) (72001270), Anacortes, Skagit County, Washington — individual manual sculpt.
Evidence: S7: steel sternwheel snagboat 163.6x34.8 17ft wheel boom 57ft. Photo white decks crane stack. Vessel structure.
Footprint: Overture 2026-12-16.0 GERS 8524de9c-3fcc-436f-a5dc-22bfd2f6b1de, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.6091591, 48.5161373]); local u axis -87.22 deg from east
(longest footprint edge), u [-18.98, 31.25], v [-6.12, 5.11]. Heights eave 5.2m total 17.4m from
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
 {'gersId':'8524de9c-3fcc-436f-a5dc-22bfd2f6b1de','version':2,
  'outline':[[-122.6091354,48.51631],[-122.6092294,48.516306],[-122.6092494,48.516236],[-122.6092214,48.5158528],[-122.6090864,48.5158566],[-122.6090941,48.5161572],[-122.6090974,48.5162427],[-122.6091354,48.51631]]},
]
footprints.use(FOOTPRINTS)
REF = '72001270'; GERS = '8524de9c-3fcc-436f-a5dc-22bfd2f6b1de'; NAME = 'W. T. PRESTON (snagboat)'
ANCHOR = (-122.6091591, 48.5161373)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -87.22  # local u axis, degrees from east
FOOTPRINT = [(1.75, 19.09), (-5.19, 18.64), (-6.66, 10.91), (-4.6, -31.45), (5.36, -31.03), (4.79, 2.2), (4.55, 11.65)]
R0 = (-4.92, 27.23, -4.1, 3.76)  # block 0 uv rect rooted in footprint bbox [-18.98, 31.25] x [-6.12, 5.11]
R1 = (0.11, 20.2, -2.98, 2.64)  # block 1 uv rect rooted in footprint bbox [-18.98, 31.25] x [-6.12, 5.11]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 3.1, ('flat',))
    s.block(*R1, 5.6, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.15, 0.3, 0.45, 0.6, 0.75, 0.9], 0.95, 1.5, 2.85, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.15, 0.3, 0.45, 0.6, 0.75, 0.9], 0.95, 1.5, 2.85, 'rect')
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.2, 0.4, 0.6, 0.8], 0.95, 3.9, 5.35, 'rect')
    s.wins(s.fN(R1[0],R1[1],R1[3]), [0.2, 0.4, 0.6, 0.8], 0.95, 3.9, 5.35, 'rect')
    s.box(R0[0]-7.5,R0[0]+0.2,R0[2]+0.4,R0[3]-0.4,-0.7,0.55,'accent')  # hull bow block
    x,y=s.T(R0[1]+2.6,(R0[2]+R0[3])/2); s.B.g.cylinder('accent',[x,0.4,-y],3.4,1.1,segments=18)  # sternwheel disc
    s.box(R1[1]-1.2,R1[1]+0.4,(R1[2]+R1[3])/2-0.55,(R1[2]+R1[3])/2+0.55,5.6,9.6,'accent')  # stack
    s.box(R0[0]-5.5,R0[0]-5.0,(R0[2]+R0[3])/2-0.28,(R0[2]+R0[3])/2+0.28,0.5,13.5,'accent')  # boom mast
    # --- materials + refinement (stage 3 candidate judged) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),3.0,3.3)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.box(R1[0]+0.6,R1[0]+2.0,(R1[2]+R1[3])/2-0.7,(R1[2]+R1[3])/2+0.7,5.6,7.4,'wall')  # judge fix: pilothouse, silhouette
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.82, 0.8, 0.74, 1], roof=[0.36, 0.34, 0.32, 1],
                     accent=[0.3, 0.34, 0.38, 1], texture='clapboard', eave=5.2, total=17.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
