#!/usr/bin/env python3
"""Larrabee House (75001880) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Larrabee 2.5st stucco/brick/terra cotta truncated hip mansard-effect behind brick parapet Palladian dormers porte-cochere octagonal bay.
Footprint: Overture 2026-12-16.0 GERS 42b0525f-4e12-41c2-8e57-44ce30bf3609, 12.2 x 10.6 m in local u/v frame
(u at 89.1 deg from east), area 96.8 m2, rectangularity 0.75; sculpt
origin = footprint ring vertex-mean anchor (-122.5085952, 48.7117622), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "75001880"; NAME = 'Larrabee House'; GERS = "42b0525f-4e12-41c2-8e57-44ce30bf3609"
ANGLE = 89.1; EAVE = 7.4; TOTAL = 10.2
WALL = [0.8, 0.74, 0.64, 1]; ROOF = [0.4, 0.36, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "stucco"
ANCHOR = (-122.5085952, 48.7117622)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'42b0525f-4e12-41c2-8e57-44ce30bf3609','version':1,
  'outline':[[-122.5085937,48.7118169],[-122.5086667,48.7117914],[-122.5086681,48.7117345],[-122.5085957,48.7117069],[-122.5085243,48.7117345],[-122.5085229,48.7117892],[-122.5085937,48.7118169]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -6.12, 6.04; V0, V1 = -5.26, 5.3   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.9,TOTAL,inset=2.0,over=0.35)  # mansard/gambrel steep-hip approx
    s.band(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.95,EAVE-0.75,mat='trim',off=0.12)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,3.81,5.41,'rect')
    _pr=(U0+0.4,U1-0.4,V0-1.9,V0); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V0-1.65,0.42,2.85,r=0.13)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.96,3.14,mat='trim',off=0.04)  # story belt
    s.dormer(U0+(U1-U0)*0.25,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.75,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.4m/total 10.2m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
