#!/usr/bin/env python3
"""Card, Rupert, House (87000063) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): 2.5st front-gable Craftsman/Tudor half-timber, clapboard/shingle/stucco, massive square porch columns + balcony above.
Footprint: Overture 2026-12-16.0 GERS 4986d239-0f04-4904-8641-0f21bd6e10c5, 13.5 x 12.3 m in local u/v frame
(u at 0.1 deg from east), area 165.9 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-120.52557, 46.5995112), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87000063"; NAME = 'Card, Rupert, House'; GERS = "4986d239-0f04-4904-8641-0f21bd6e10c5"
ANGLE = 0.1; EAVE = 7.0; TOTAL = 9.8
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.52557, 46.5995112)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'4986d239-0f04-4904-8641-0f21bd6e10c5','version':2,
  'outline':[[-120.5254818,46.5994556],[-120.5254822,46.5995671],[-120.5256582,46.5995669],[-120.5256578,46.5994554],[-120.5254818,46.5994556]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -6.74, 6.74; V0, V1 = -6.16, 6.16   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='v',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,3.65,5.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,3.65,5.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,3.65,5.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,3.65,5.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,3.65,5.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,3.65,5.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,3.65,5.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,3.65,5.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,3.65,5.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,3.65,5.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,3.65,5.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,3.65,5.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,3.65,5.25,'rect')
    _pr=(U0+0.4,U1-0.4,V0-1.9,V0); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V0-1.65,0.42,2.85,r=0.13)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.8,2.98,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.0m/total 9.8m from stories+photo proportion; Overture height 5.646562576293945 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
