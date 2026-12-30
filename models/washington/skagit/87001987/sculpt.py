#!/usr/bin/env python3
"""Lincoln Theater and Commercial Block (87001987), Mt. Vernon, Skagit County, Washington — individual manual sculpt.
Evidence: S7: 2.5 Mediterranean theater +1 storefronts brick terra-cotta 3panel arch casements crenelated parapet storefront piers. Photo theater storefront curve. Merged block two masses.
Footprint: Overture 2026-12-16.0 GERS cebb2602-1fc3-4a72-9229-ddb936894291, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.3382332, 48.4176791]); local u axis -0.67 deg from east
(longest footprint edge), u [-32.8, 34.46], v [-6.47, 8.79]. Heights eave 5.2m total 12.6m from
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
 {'gersId':'cebb2602-1fc3-4a72-9229-ddb936894291','version':1,
  'outline':[[-122.3381872,48.4176574],[-122.3386161,48.4177579],[-122.3386777,48.4176467],[-122.3386585,48.4176239],[-122.3378169,48.4176173],[-122.3377664,48.4176923],[-122.338049,48.4177572],[-122.3380934,48.4176802],[-122.3381872,48.4176574]]},
]
footprints.use(FOOTPRINTS)
REF = '87001987'; GERS = 'cebb2602-1fc3-4a72-9229-ddb936894291'; NAME = 'Lincoln Theater and Commercial Block'
ANCHOR = (-122.3382332, 48.4176791)  # footprint vertex-mean lon/lat, sculpt origin
PHI = -0.67  # local u axis, degrees from east
FOOTPRINT = [(3.39, -2.4), (-28.29, 8.71), (-32.84, -3.58), (-31.43, -6.1), (30.75, -6.83), (34.48, 1.46), (13.61, 8.63), (10.33, 0.12)]
R0 = (-30.11, 31.77, -5.71, 8.03)  # block 0 uv rect rooted in footprint bbox [-32.8, 34.46] x [-6.47, 8.79]
R1 = (-28.76, -4.55, -3.72, 8.03)  # block 1 uv rect rooted in footprint bbox [-32.8, 34.46] x [-6.47, 8.79]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 5.2, ('flat',))
    s.block(*R1, 11.4, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.52, 0.64, 0.76, 0.88], 2.6, 0.5, 4.4, 'rect')
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.5], 2.4, 6.2, 10.4, 'arch')
    s.wins(s.fS(R1[0],R1[1],R1[2]), [0.18, 0.82], 1.6, 6.2, 10.4, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.3, 0.6, 0.85], 2.2, 0.5, 4.4, 'rect')
    s.wins(s.fN(R1[0],R1[1],R1[3]), [0.3, 0.65], 1.5, 6.0, 10.0, 'rect')
    s.box(R1[0]-0.25,R1[1]+0.25,R1[2]-0.25,R1[3]+0.25,11.4,12.25,'trim')  # crenelated parapet
    s.box(R1[0]+1.0,R1[1]-1.0,R1[2]-2.3,R1[2]+0.1,4.55,5.05,'accent')  # marquee
    s.door(s.fS(R1[0],R1[1],R1[2]),0.5,3.0,0.35,4.4,True)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.5)
    s.band(s.fS(R0[0],R0[1],R0[2]),4.75,5.2)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),4.65,5.2)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),4.65,5.2)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.58, 0.4, 0.34, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.78, 0.68, 1], texture='brick', eave=5.2, total=12.6,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
