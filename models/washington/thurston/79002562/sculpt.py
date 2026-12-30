#!/usr/bin/env python3
"""Bigelow, Daniel R., House (79002562) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Bigelow cruciform 2st steep gables all facades narrow clapboard 6/6 shutters 3 west porches balcony lancet arch Gothic Revival.
Footprint: Overture 2026-12-16.0 GERS cb97a3f5-0c41-4df3-97de-fca39c4f1944, 19.1 x 13.2 m in local u/v frame
(u at 0.0 deg from east), area 203.3 m2, rectangularity 0.8; sculpt
origin = footprint ring vertex-mean anchor (-122.8910286, 47.0498739), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "79002562"; NAME = 'Bigelow, Daniel R., House'; GERS = "cb97a3f5-0c41-4df3-97de-fca39c4f1944"
ANGLE = 0.0; EAVE = 6.6; TOTAL = 10.0
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.8910286, 47.0498739)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'cb97a3f5-0c41-4df3-97de-fca39c4f1944','version':2,
  'outline':[[-122.8910731,47.049909],[-122.8911405,47.0499089],[-122.8911406,47.0498545],[-122.891058,47.0498538],[-122.8910588,47.0498261],[-122.8909824,47.0498252],[-122.890982,47.0498363],[-122.8908885,47.0498353],[-122.8908898,47.0499449],[-122.8910722,47.0499449],[-122.8910731,47.049909]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -8.5, 10.63; V0, V1 = -5.38, 7.85   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='v',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'gothic')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'gothic')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.15,5.75,'gothic')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.15,5.75,'gothic')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.15,5.75,'gothic')
    s.win(((U0,V1),(U0,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V1),(U0,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'gothic')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'gothic')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'gothic')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'gothic')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.15,5.75,'gothic')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.15,5.75,'gothic')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.15,5.75,'gothic')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.15,5.75,'gothic')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'gothic')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'gothic')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'gothic')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'gothic')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,4.15,5.75,'gothic')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,4.15,5.75,'gothic')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,4.15,5.75,'gothic')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,4.15,5.75,'gothic')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.85,2.45,'gothic')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.85,2.45,'gothic')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.15,5.75,'gothic')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.15,5.75,'gothic')
    _pr=(U0-1.9,U0,V0+0.4,V1-0.4); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cv in [V0+0.7,(V0+V1)/2,V1-0.7]: s.column(U0-1.65,_cv,0.42,2.85,r=0.13)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.3,3.48,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.6m/total 10.0m from stories+photo proportion; Overture height 5.931001663208008 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
