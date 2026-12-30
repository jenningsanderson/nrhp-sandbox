#!/usr/bin/env python3
"""Washington State Library (15000501) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7 only; photos not digitized): Washington State Library Wilkeson sandstone veneer classical rhythmic windows recessed panels base portico columns planters.
Footprint: Overture 2026-12-16.0 GERS ea534170-3c1b-4250-9deb-24f3a85632b8, 63.4 x 20.2 m in local u/v frame
(u at -0.3 deg from east), area 1068.9 m2, rectangularity 0.83; sculpt
origin = footprint ring vertex-mean anchor (-122.9049112, 47.0344767), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "15000501"; NAME = 'Washington State Library'; GERS = "ea534170-3c1b-4250-9deb-24f3a85632b8"
ANGLE = -0.3; EAVE = 11.5; TOTAL = 12.3
WALL = [0.86, 0.82, 0.74, 1]; ROOF = [0.44, 0.42, 0.4, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.9049112, 47.0344767)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'ea534170-3c1b-4250-9deb-24f3a85632b8','version':6,
  'outline':[[-122.9050717,47.0344976],[-122.9052696,47.0344982],[-122.9052705,47.034363],[-122.9050565,47.0343623],[-122.9050565,47.0343726],[-122.9044352,47.0343706],[-122.9044344,47.0344944],[-122.904629,47.034495],[-122.9046287,47.0345439],[-122.9047226,47.0345442],[-122.904968,47.0345449],[-122.9050714,47.0345453],[-122.9050715,47.0345333],[-122.9050717,47.0345081],[-122.9050717,47.0344976]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -27.2, 36.17; V0, V1 = -12.69, 7.53   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.045,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.045,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,1.5,4.68,6.28,'rect')
    s.win(((U0,V0),(U1,V0)),0.045,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,1.5,8.52,10.12,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.7,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.125,1.5,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,1.5,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,1.5,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,1.5,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,1.5,4.68,6.28,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,1.5,4.68,6.28,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,1.5,4.68,6.28,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,1.5,4.68,6.28,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,1.5,8.52,10.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,1.5,8.52,10.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,1.5,8.52,10.12,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,1.5,8.52,10.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,1.5,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,1.5,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,1.5,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,1.5,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,1.5,4.68,6.28,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,1.5,4.68,6.28,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,1.5,4.68,6.28,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,1.5,4.68,6.28,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,1.5,8.52,10.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,1.5,8.52,10.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,1.5,8.52,10.12,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,1.5,4.68,6.28,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,1.5,8.52,10.12,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,1.5,8.52,10.12,'rect')
    s.box((U0+U1)/2-2.6,(U0+U1)/2+2.6,V0-2.2,V0,0,0.45,mat='trim')  # portico deck
    for _cu in ((U0+U1)/2-2.3,(U0+U1)/2-0.8,(U0+U1)/2+0.8,(U0+U1)/2+2.3): s.column(_cu,V0-1.95,0.45,6.4,r=0.17)
    s.roof_gable((U0+U1)/2-2.8,(U0+U1)/2+2.8,V0-2.2,V0,6.4,7.9,axis='v',over=0.25)  # pediment
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.83,4.01,mat='trim',off=0.04)  # story belt
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 11.5m/total 12.3m from stories+photo proportion; Overture height 6.011810302734375 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
