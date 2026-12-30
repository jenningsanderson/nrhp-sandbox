#!/usr/bin/env python3
"""Clallam County Courthouse (87001459), Port Angeles, Clallam County, Washington — individual manual sculpt.
Evidence: S7: 90x65 2+basement attic red brick clock cupola pavilion Ionic sash. Photo brick clock tower. Footprint 6637 complex; historic core sub-rect.
Footprint: Overture 2026-12-16.0 GERS 11b21084-cbed-4ce7-a0b0-f3a26a1e01cb, ring embedded below (plan metres,
x=east/y=north about footprint vertex-mean anchor [-123.4325335, 48.1159548]); local u axis 59.1 deg from east
(longest footprint edge), u [-62.45, 45.96], v [-53.41, 56.69]. Heights eave 10.6m total 19.5m from
nomination stories/photo proportion/Overture height where compatible (see README gaps).
No generic generator: massing, roof, bays and features below are this building's specification;
pipeline/sculpt_lib.py supplies primitives only. Run with no arguments -> candidate.gltf."""
import sys
from pathlib import Path
_REPO = next(q for q in Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline', _REPO / 'pipeline/manual'):
    if str(_p) not in sys.path: sys.path.insert(0, str(_p))
from sculpt_lib import FaceSculptor, ModelSpec, write_model
REF = '87001459'; GERS = '11b21084-cbed-4ce7-a0b0-f3a26a1e01cb'; NAME = 'Clallam County Courthouse'
ANCHOR = (-123.4325335, 48.1159548)  # footprint vertex-mean lon/lat, sculpt origin
PHI = 59.1  # local u axis, degrees from east
FOOTPRINT = [(46.84, 9.6), (44.98, 10.7), (48.11, 15.91), (46.65, 16.77), (47.66, 18.46), (45.53, 19.72), (48.43, 24.58), (34.02, 33.08), (31.67, 29.15), (28.81, 30.84), (24.0, 22.82), (23.7, 23.0), (19.3, 15.65), (18.96, 15.85), (18.59, 15.24), (15.89, 16.83), (19.24, 22.43), (19.73, 22.15), (23.93, 29.17), (13.41, 35.38), (9.2, 28.36), (10.12, 27.82), (6.55, 21.86), (7.77, 21.14), (6.44, 18.92), (4.53, 20.05), (6.65, 23.58), (1.28, 26.75), (0.59, 25.58), (-6.98, 30.04), (-8.22, 27.96), (-11.71, 30.03), (-20.79, 14.86), (-17.57, 12.97), (-19.04, 10.51), (-11.41, 6.0), (-9.2, 9.69), (-9.12, 9.65), (-12.43, 4.11), (-5.76, 0.17), (-14.81, -14.95), (-31.43, -5.13), (-33.85, -3.71), (-40.79, -15.28), (-46.93, -11.66), (-39.7, 0.42), (-47.94, 5.29), (-59.0, 11.81), (-64.87, 1.99), (-66.5, -0.72), (-68.36, -3.84), (-75.58, -15.9), (-61.7, -24.09), (-56.28, -27.28), (-48.6, -14.45), (-42.46, -18.08), (-46.85, -25.42), (-44.43, -26.84), (-48.41, -33.5), (-36.24, -40.69), (-38.4, -44.31), (-29.06, -49.82), (-31.51, -53.92), (-19.43, -61.05), (-14.81, -53.34), (-6.33, -58.35), (-10.32, -65.02), (2.21, -72.42), (23.54, -36.78), (26.56, -38.57), (47.73, -3.21), (53.58, -6.66), (55.23, -3.89), (58.69, -5.94), (62.07, -0.29), (58.62, 1.74), (59.74, 3.62), (49.54, 9.65), (44.37, 1.01), (42.39, 2.17)]
R0 = (0.43, 26.45, -7.17, 19.26)  # block 0 uv rect rooted in footprint bbox [-62.45, 45.96] x [-53.41, 56.69]
R1 = (9.1, 17.77, -13.77, -7.17)  # block 1 uv rect rooted in footprint bbox [-62.45, 45.96] x [-53.41, 56.69]

def build():
    s = FaceSculptor(3, FOOTPRINT, phi=PHI)
    # --- massing + roof (stage 1: footprint lock) ---
    s.block(*R0, 10.6, ('flat',))
    s.block(*R1, 10.6, ('flat',))
    # --- identity: openings/bays + features (stage 2) ---
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.7, 0.86], 1.5, 2.0, 5.2, 'rect')
    s.wins(s.fS(R0[0],R0[1],R0[2]), [0.14, 0.3, 0.5, 0.7, 0.86], 1.5, 6.2, 9.6, 'rect')
    s.wins(s.fE(R0[1],R0[2],R0[3]), [0.25, 0.55, 0.82], 1.4, 6.2, 9.6, 'rect')
    s.wins(s.fW(R0[0],R0[2],R0[3]), [0.25, 0.55, 0.82], 1.4, 2.0, 5.2, 'rect')
    s.wins(s.fN(R0[0],R0[1],R0[3]), [0.2, 0.45, 0.7, 0.88], 1.4, 6.2, 9.6, 'rect')
    s.box((R0[0]+R0[1])/2-2.1,(R0[0]+R0[1])/2+2.1,(R0[2]+R0[3])/2-2.1,(R0[2]+R0[3])/2+2.1,10.6,16.4,'wall')  # clock tower
    s.opening(s.fS((R0[0]+R0[1])/2-2.1,(R0[0]+R0[1])/2+2.1,(R0[2]+R0[3])/2-2.1),0.5,1.9,13.2,15.2,'accent','disc')  # clock disc
    s.roof((R0[0]+R0[1])/2-2.5,(R0[0]+R0[1])/2+2.5,(R0[2]+R0[3])/2-2.5,(R0[2]+R0[3])/2+2.5,16.4,('pyramid',18.6))  # cupola
    s.door(s.fS(R1[0],R1[1],R1[2]),0.5,2.3,1.0,4.8,True)
    s.steps(s.fS(R1[0],R1[1],R1[2]),0.5,4.4,1.0,5)
    # --- materials + refinement (stage 3 candidate judged) ---
    s.foundation(*R0,1.15)
    s.box(R0[0]-0.25,R0[1]+0.25,R0[2]-0.25,R0[3]+0.25,10.6,11.35,'trim')
    # --- judge fix round (stage 5, largest discrepancy; see JUDGE.md) ---
    s.band(s.fS(R0[0],R0[1],R0[2]),10.05,10.6)  # judge fix: cornice band regularizes facade top
    s.band(s.fE(R0[1],R0[2],R0[3]),10.05,10.6)
    return s

if __name__ == "__main__":
    spec = ModelSpec(ref=REF, name=NAME, gers=GERS, wall=[0.56, 0.36, 0.3, 1], roof=[0.35, 0.33, 0.31, 1],
                     accent=[0.86, 0.82, 0.74, 1], texture='brick', eave=10.6, total=19.5,
                     height_note="eave/total from nomination stories + photo proportion; Overture height checked, rejected where incompatible (README)")
    here = Path(__file__).resolve().parent
    s = build()
    print(REF, write_model(spec, s.B.g, here, "candidate",
          extras={"anchorLonLat": list(ANCHOR), "overtureRelease": "2026-12-16.0",
                  "sculptOrigin": "footprint ring vertex-mean"}))
