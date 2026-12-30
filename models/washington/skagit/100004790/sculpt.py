#!/usr/bin/env python3
"""Fraternal Order of Eagles Hall-Anacortes (100004790), Anacortes, Skagit County, Washington — individual manual sculpt.
Evidence: S7 text-only Photos not digitized: 60x100 2-story basement ragged brick flat parapet modillion cornice arch entry fan paired windows.
Footprint: Overture 2026-12-16.0 GERS 66418501-2750-4dc5-b0b4-d1855d8dae14, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-122.611306, 48.5164602]); local u axis 89.32 deg from east
(longest footprint edge), u [-20.16, 11.11], v [-13.12, 7.07]. Heights eave 9.0m total 10.4m from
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
 {'gersId':'66418501-2750-4dc5-b0b4-d1855d8dae14','version':2,
  'outline':[[-122.6113867,48.5165428],[-122.6113913,48.5162784],[-122.6111313,48.5162764],[-122.6111264,48.5165592],[-122.6114001,48.5165613],[-122.6114004,48.5165429],[-122.6113867,48.5165428]]},
]
footprints.use(FOOTPRINTS)
REF = '100004790'; GERS = '66418501-2750-4dc5-b0b4-d1855d8dae14'; NAME = 'Fraternal Order of Eagles Hall-Anacortes'
ANCHOR = (-122.611306, 48.5164602)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 89.32  # local u axis, degrees from east
FOOTPRINT = [(-5.95, 9.13), (-6.29, -20.09), (12.88, -20.31), (13.25, 10.95), (-6.94, 11.18), (-6.96, 9.15)]
R0 = (-18.91, 9.86, -12.31, 6.26)  # block 0 uv rect rooted in footprint bbox [-20.16, 11.11] x [-13.12, 7.07]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 9.0, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.34, 0.66, 0.84], 1.7, 1.4, 4.2, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.16, 0.34, 0.5, 0.66, 0.84], 1.6, 5.2, 8.2, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.2, 0.42, 0.64, 0.86], 1.6, 1.4, 4.2, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.2, 0.42, 0.64, 0.86], 1.6, 5.2, 8.2, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.25, 0.55, 0.82], 1.4, 5.2, 8.0, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.3, 0.65], 1.4, 5.2, 8.0, 'rect')
    s.door(s.fS(R0[0],R0[1],R0[2]),0.5,2.2,0.9,4.4,True)  # cast stone arch entry
    s.opening(s.fS(R0[0],R0[1],R0[2]),0.5,2.6,4.5,5.6,'accent','arch')  # fan transom
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,0.95)
    s.box(R0[0]-0.2,R0[1]+0.2,R0[2]-0.2,R0[3]+0.2,9.0,9.75,'trim')  # modillion cornice
    s.band(s.fS(R0[0],R0[1],R0[2]),4.65,5.0)
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),8.45,9.0)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),8.45,9.0)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.56, 0.36, 0.3, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.84, 0.8, 0.72, 1], texture='brick', eave=9.0, total=10.4,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
