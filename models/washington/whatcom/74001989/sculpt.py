#!/usr/bin/env python3
"""Bacon, George H., House (74001989) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Bacon temple-form 2.5st clapboard gable ridge perpendicular street pedimented portico 4 box columns balcony.
Footprint: Overture 2026-12-16.0 GERS 6333b493-3ff3-42bb-befb-f614d033b209, 20.9 x 18.8 m in local u/v frame
(u at 66.0 deg from east), area 286.9 m2, rectangularity 0.73; sculpt
origin = footprint ring vertex-mean anchor (-122.4966718, 48.758954), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "74001989"; NAME = 'Bacon, George H., House'; GERS = "6333b493-3ff3-42bb-befb-f614d033b209"
ANGLE = 66.0; EAVE = 7.2; TOTAL = 10.2
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.4966718, 48.758954)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'6333b493-3ff3-42bb-befb-f614d033b209','version':2,
  'outline':[[-122.4967046,48.7588773],[-122.4966184,48.7588522],[-122.4965579,48.7589423],[-122.4966448,48.7589677],[-122.4965892,48.7590506],[-122.4967363,48.7590935],[-122.4968356,48.7589456],[-122.4966877,48.7589025],[-122.4967046,48.7588773]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -8.72, 12.23; V0, V1 = -8.16, 10.6   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='v',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,3.73,5.33,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.73,5.33,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,3.73,5.33,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.7,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,3.73,5.33,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,3.73,5.33,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,3.73,5.33,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,3.73,5.33,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,3.73,5.33,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,3.73,5.33,'rect')
    s.box(U1,U1+2.2,(V0+V1)/2-2.6,(V0+V1)/2+2.6,0,0.45,mat='trim')  # portico deck
    for _cv in ((V0+V1)/2-2.3,(V0+V1)/2-0.8,(V0+V1)/2+0.8,(V0+V1)/2+2.3): s.column(U1+1.95,_cv,0.45,6.4,r=0.17)
    s.roof_gable(U1,U1+2.2,(V0+V1)/2-2.8,(V0+V1)/2+2.8,6.4,7.9,axis='u',over=0.25)  # pediment
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.88,3.06,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.2m/total 10.2m from stories+photo proportion; Overture height 5.356164455413818 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
